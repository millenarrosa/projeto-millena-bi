# Projeto de Data Warehouse e Business Intelligence

Este projeto consiste na construção de um Data Warehouse (DW) utilizando modelagem Star Schema, alimentado por dados de faturas de cartão de crédito. O pipeline de Extração, Transformação e Carga (ETL) foi desenvolvido em Python, e os dados processados são armazenados em um banco de dados PostgreSQL para análise posterior.

## Pré-requisitos

Para executar este projeto, você precisará ter instalado em sua máquina:
- **Python** (versão 3.8 ou superior)
- **PostgreSQL** (com alguma interface de gerenciamento, como pgAdmin, DBeaver ou psql)
- **Bibliotecas Python:** Listadas no arquivo `requirements.txt`.

## Passo a Passo de Execução

Siga rigorosamente os passos abaixo para recriar o ambiente e processar os dados:

### 1. Criar o Banco de Dados
Acesse o seu PostgreSQL (usando pgAdmin, DBeaver, DBeaver, etc.) e crie um banco de dados vazio chamado `banco_dw`.

### 2. Criar a Estrutura (Star Schema)
Com o banco de dados `banco_dw` criado e selecionado, execute o script DDL para criar as tabelas dimensão e fato.
- **Script:** `sql/schema.sql`

### 3. Posicionar os Dados de Origem
Certifique-se de que os 12 arquivos de fatura CSV (um para cada mês) estão localizados dentro do diretório `data/` na raiz do projeto.

### 4. Configurar Credenciais do Banco
Abra o arquivo `etl.py` com o seu editor de código ou IDE preferida e localize o bloco de credenciais no início do arquivo.
Altere o usuário e a senha para corresponderem ao seu ambiente local do PostgreSQL:
```python
DB_USER = "seu_usuario"
DB_PASS = "sua_senha"
# DB_HOST, DB_PORT e DB_NAME já estão configurados por padrão.
```

### 5. Instalar as Dependências
Abra o terminal na pasta raiz do projeto e instale as bibliotecas necessárias para o funcionamento do pipeline executando:
```bash
pip install -r requirements.txt
```

### 6. Executar o Pipeline ETL
Ainda no terminal, inicie o processo de extração, transformação e carga dos dados executando o script principal:
```bash
python etl.py
```
*Aguarde a finalização do script. Quando concluído, os dados transformados estarão persistidos no PostgreSQL.*

### 7. Consultas de Validação e Análise
Com os dados carregados com sucesso, você poderá executar as consultas analíticas para responder às perguntas de negócio estabelecidas. Para isso, rode as queries no PostgreSQL:
- **Script:** `sql/queries.sql`
