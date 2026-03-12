import os
import glob
import pandas as pd
from sqlalchemy import create_engine

# INSERIR CREDENCIAIS DO BANCO DE DADOS AQUI
DB_USER = "seu_usuario"
DB_PASS = "sua_senha"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "banco_dw"

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

arquivos_csv = glob.glob("data/*.csv")
lista_df = []

for arquivo in arquivos_csv:
    df_temp = pd.read_csv(arquivo, sep=";", encoding="utf-8")
    lista_df.append(df_temp)

df = pd.concat(lista_df, ignore_index=True)

df["Categoria"] = df["Categoria"].replace(["", "-"], "Não categorizado").fillna("Não categorizado")
df["Descrição"] = df["Descrição"].replace(["", "-"], "Não categorizado").fillna("Não categorizado")

def limpar_moeda(valor):
    if pd.isna(valor) or str(valor).strip() == "-" or str(valor).strip() == "":
        return 0.0
    valor_str = str(valor).replace(".", "").replace(",", ".")
    try:
        return float(valor_str)
    except:
        return 0.0

df["Valor (em US$)"] = df["Valor (em US$)"].apply(limpar_moeda)
df["Cotação"] = df["Cotação"].apply(limpar_moeda)
df["Valor (em R$)"] = df["Valor (em R$)"].apply(limpar_moeda)

df["Data de Compra"] = pd.to_datetime(df["Data de Compra"], format="%d/%m/%Y", errors="coerce")
df["dia"] = df["Data de Compra"].dt.day
df["mes"] = df["Data de Compra"].dt.month
df["trimestre"] = df["Data de Compra"].dt.quarter
df["ano"] = df["Data de Compra"].dt.year
df["dia_semana"] = df["Data de Compra"].dt.dayofweek

def extrair_num_parcela(valor):
    valor_str = str(valor).strip()
    if valor_str.lower() == "única" or valor_str == "nan":
        return 1
    if "/" in valor_str:
        return int(valor_str.split("/")[0])
    return 1

def extrair_total_parcelas(valor):
    valor_str = str(valor).strip()
    if valor_str.lower() == "única" or valor_str == "nan":
        return 1
    if "/" in valor_str:
        return int(valor_str.split("/")[1])
    return 1

df["num_parcela"] = df["Parcela"].apply(extrair_num_parcela)
df["total_parcelas"] = df["Parcela"].apply(extrair_total_parcelas)
df["parcela_texto"] = df["Parcela"].fillna("Única")

dim_titular = df[["Nome no Cartão", "Final do Cartão"]].dropna().drop_duplicates().rename(columns={
    "Nome no Cartão": "nome_titular",
    "Final do Cartão": "final_cartao"
})
dim_titular["final_cartao"] = dim_titular["final_cartao"].astype(str)
dim_titular.to_sql("dim_titular", engine, if_exists="append", index=False)
db_titular = pd.read_sql("SELECT id_titular, nome_titular, final_cartao FROM dim_titular", engine)

dim_data = df[["Data de Compra", "dia", "mes", "trimestre", "ano", "dia_semana"]].dropna(subset=["Data de Compra"]).drop_duplicates().rename(columns={
    "Data de Compra": "data"
})
dim_data.to_sql("dim_data", engine, if_exists="append", index=False)
db_data = pd.read_sql("SELECT id_data, data FROM dim_data", engine)

dim_categoria = df[["Categoria"]].dropna().drop_duplicates().rename(columns={
    "Categoria": "nome_categoria"
})
dim_categoria.to_sql("dim_categoria", engine, if_exists="append", index=False)
db_categoria = pd.read_sql("SELECT id_categoria, nome_categoria FROM dim_categoria", engine)

dim_estab = df[["Descrição"]].dropna().drop_duplicates().rename(columns={
    "Descrição": "nome_estabelec"
})
dim_estab.to_sql("dim_estabelecimento", engine, if_exists="append", index=False)
db_estab = pd.read_sql("SELECT id_estabelec, nome_estabelec FROM dim_estabelecimento", engine)

df["final_cartao_str"] = df["Final do Cartão"].astype(str)
db_titular["final_cartao"] = db_titular["final_cartao"].astype(str)

df_fato = df.merge(db_titular, left_on=["Nome no Cartão", "final_cartao_str"], right_on=["nome_titular", "final_cartao"], how="left")
df_fato = df_fato.merge(db_data, left_on="Data de Compra", right_on="data", how="left")
df_fato = df_fato.merge(db_categoria, left_on="Categoria", right_on="nome_categoria", how="left")
df_fato = df_fato.merge(db_estab, left_on="Descrição", right_on="nome_estabelec", how="left")

fato_final = df_fato[[
    "id_titular", "id_data", "id_categoria", "id_estabelec",
    "Valor (em R$)", "Valor (em US$)", "Cotação",
    "parcela_texto", "num_parcela", "total_parcelas"
]].rename(columns={
    "Valor (em R$)": "valor_brl",
    "Valor (em US$)": "valor_usd",
    "Cotação": "cotacao"
})

fato_final.to_sql("fato_transacao", engine, if_exists="append", index=False)
