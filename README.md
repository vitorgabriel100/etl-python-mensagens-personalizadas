# ETL com Python - Mensagens Personalizadas

Este projeto foi desenvolvido como parte de um desafio prático de Ciência de Dados com Python, com foco no entendimento do fluxo **ETL**: **Extract, Transform and Load**.

O objetivo é simular um processo de extração, transformação e carregamento de dados utilizando um arquivo CSV com informações fictícias de clientes.

## Objetivo do Projeto

Criar um pipeline ETL simples e funcional, capaz de:

- Extrair dados de usuários a partir de um arquivo CSV;
- Transformar esses dados, gerando mensagens personalizadas para cada cliente;
- Carregar o resultado final em um novo arquivo CSV.

## Contexto do Desafio

O desafio original da Santander Dev Week utilizava uma API para buscar usuários, gerar mensagens personalizadas e atualizar os dados na própria API.

Como a API pública pode ficar indisponível, este projeto utiliza uma alternativa local com arquivo CSV completo. Dessa forma, o foco principal continua sendo o aprendizado do fluxo ETL.

## Tecnologias Utilizadas

- Python
- Pandas
- CSV
- Git e GitHub

## Estrutura do Projeto

```text
etl-python-mensagens-personalizadas/
│
├── data/
│   └── usuarios.csv
│
├── output/
│   └── mensagens_geradas.csv
│
├── src/
│   └── etl.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Etapas do ETL

## 1. Extract

A etapa de extração realiza a leitura dos dados presentes no arquivo `data/usuarios.csv`.

Os dados utilizados são fictícios e representam clientes de uma instituição financeira, contendo informações como:

- ID;
- Nome;
- Conta;
- Cartão;
- Saldo;
- Limite do cartão.

## 2. Transform

Na etapa de transformação, os dados são tratados e enriquecidos.

O sistema realiza:

- Padronização do nome dos clientes;
- Conversão dos campos numéricos;
- Geração de uma mensagem personalizada;
- Inclusão da data e hora do processamento.

## 3. Load

Na etapa de carregamento, os dados transformados são salvos em um novo arquivo CSV dentro da pasta `output`.

O arquivo final gerado é:

```text
output/mensagens_geradas.csv
```

## Exemplo de Entrada

```csv
id;nome;conta;cartao;saldo;limite_cartao
1;Ana Souza;0001-01;**** **** **** 1234;1250.75;3000
```

## Exemplo de Saída

```csv
id;nome;conta;cartao;saldo;limite_cartao;mensagem;data_processamento
1;Ana Souza;0001-01;**** **** **** 1234;1250.75;3000;Olá, Ana! Continue acompanhando sua conta e utilizando nossos serviços para melhorar ainda mais sua organização financeira.;2026-05-19 10:00:00
```

## Como Executar o Projeto

Clone o repositório:

```bash
git clone https://github.com/vitorgabriel100/etl-python-mensagens-personalizadas.git
```

Acesse a pasta do projeto:

```bash
cd etl-python-mensagens-personalizadas
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o projeto:

```bash
python src/etl.py
```

Após a execução, será criado ou atualizado o arquivo:

```text
output/mensagens_geradas.csv
```

## Resultado Esperado

Ao executar o projeto, o terminal deve exibir:

```text
Iniciando processo ETL...
Extração concluída.
Transformação concluída.
Arquivo gerado com sucesso em: output/mensagens_geradas.csv
Carregamento concluído.
Processo ETL finalizado com sucesso!
```

## Referências

- Notebook original do desafio: https://github.com/falvojr/santander-dev-week-2023/blob/master/SantanderDevWeek2023.ipynb
- API original do desafio: https://github.com/digitalinnovationone/santander-dev-week-2023-api

## Aprendizados

Com este projeto, foi possível praticar:

- Leitura de arquivos CSV com Python;
- Manipulação de dados com Pandas;
- Separação do fluxo em funções de extração, transformação e carregamento;
- Geração de dados enriquecidos;
- Escrita de arquivos CSV;
- Organização de um projeto para portfólio no GitHub.

## Autor

Desenvolvido por Vitor Gabriel.

GitHub: https://github.com/vitorgabriel100  
LinkedIn: https://www.linkedin.com/in/vitor-penhorato/
