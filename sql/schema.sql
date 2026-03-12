CREATE TABLE DIM_TITULAR (
    id_titular SERIAL PRIMARY KEY,
    nome_titular VARCHAR(255) NOT NULL,
    final_cartao VARCHAR(4)
);

CREATE TABLE DIM_DATA (
    id_data SERIAL PRIMARY KEY,
    data DATE NOT NULL,
    dia INTEGER,
    mes INTEGER,
    trimestre INTEGER,
    ano INTEGER,
    dia_semana INTEGER
);

CREATE TABLE DIM_CATEGORIA (
    id_categoria SERIAL PRIMARY KEY,
    nome_categoria VARCHAR(255) NOT NULL
);

CREATE TABLE DIM_ESTABELECIMENTO (
    id_estabelec SERIAL PRIMARY KEY,
    nome_estabelec VARCHAR(255) NOT NULL
);

CREATE TABLE FATO_TRANSACAO (
    id_transacao SERIAL PRIMARY KEY,
    id_titular INTEGER REFERENCES DIM_TITULAR(id_titular),
    id_data INTEGER REFERENCES DIM_DATA(id_data),
    id_categoria INTEGER REFERENCES DIM_CATEGORIA(id_categoria),
    id_estabelec INTEGER REFERENCES DIM_ESTABELECIMENTO(id_estabelec),
    valor_brl NUMERIC(15, 2),
    valor_usd NUMERIC(15, 2),
    cotacao NUMERIC(15, 4),
    parcela_texto VARCHAR(50),
    num_parcela INTEGER,
    total_parcelas INTEGER
);
