# Café Grão Cerrado — Análise de Vendas com Python

Projeto prático de **Lógica de Programação com Python** que organiza e analisa os dados de vendas do Café Grão Cerrado a partir de arquivos CSV e JSON. O objetivo é transformar os registros comerciais em informações que apoiem a gestão da cafeteria.

## 1. Contexto da empresa

O **Café Grão Cerrado** é uma cafeteria com unidade na **Loja Centro**, que comercializa bebidas, salgados, doces e produtos embalados.

O projeto considera os registros de vendas de **abril de 2026**. A partir desses dados e das metas definidas pela gerência, o programa reúne indicadores para avaliar o desempenho comercial do período.

## 2. Arquivos do projeto

O repositório contém os seguintes arquivos:

| Arquivo | Descrição |
|---|---|
| `analise.py` | Programa em Python responsável por carregar os dados, realizar os cálculos e apresentar o resumo da análise. |
| `cafe.csv` | Base de dados com 14 registros de vendas. Contém data, produto, categoria, quantidade, preço unitário, vendedor e forma de pagamento. |
| `cafe.json` | Arquivo de configuração com o nome da empresa, período analisado, meta de faturamento, orçamento previsto para despesas, categorias e unidade. |
| `README.md` | Documento com a apresentação do projeto e as orientações para sua execução. |

### Estrutura do arquivo CSV

O arquivo `cafe.csv` utiliza ponto e vírgula (`;`) como delimitador e contém as seguintes colunas:

- `data`: data do registro da venda;
- `produto`: produto comercializado;
- `categoria`: categoria à qual o produto pertence;
- `quantidade`: número de unidades vendidas;
- `preco_unitario`: preço de uma unidade do produto;
- `vendedor`: identificação do vendedor;
- `forma_pagamento`: meio de pagamento utilizado.

### Informações do arquivo JSON

O arquivo `cafe.json` reúne os parâmetros utilizados como referência para a análise:

| Informação | Valor |
|---|---:|
| Empresa | Café Grão Cerrado |
| Período | Abril de 2026 |
| Meta de faturamento | R$ 5.500,00 |
| Orçamento previsto para despesas | R$ 3.800,00 |
| Unidade | Loja Centro |

As categorias cadastradas são **Bebidas, Salgados, Doces e Produtos Embalados**.

## 3. Funcionamento do programa

O programa utiliza os módulos `csv` e `json`, disponíveis na biblioteca padrão do Python, para ler os arquivos e reunir as informações. O processo de análise contempla as seguintes etapas:

1. Leitura das configurações da empresa no arquivo `cafe.json`.
2. Leitura dos registros do arquivo `cafe.csv`, considerando o ponto e vírgula (`;`) como separador.
3. Cálculo do valor de cada registro, multiplicando a quantidade vendida pelo preço unitário.
4. Cálculo do faturamento total do período.
5. Identificação da quantidade total de unidades vendidas e do número de registros.
6. Identificação do produto com maior quantidade vendida.
7. Comparação do faturamento apurado com a meta definida no arquivo JSON.
8. Apresentação dos resultados em mensagens organizadas e claras para apoiar a administração.

## 4. Conferência dos dados fornecidos

Com base nos registros presentes em `cafe.csv` e nos parâmetros de `cafe.json`, os dados do projeto apresentam os seguintes resultados:

| Indicador | Resultado |
|---|---:|
| Registros de venda | 14 |
| Unidades vendidas | 538 |
| Faturamento total | R$ 6.023,50 |
| Meta de faturamento | R$ 5.500,00 |
| Diferença em relação à meta | R$ 523,50 acima da meta |
| Produto com maior quantidade vendida | Pão de Queijo — 130 unidades |

Esses valores servem como referência para conferir os resultados calculados pelo programa.

## 5. Como executar

**Requisito:** ter o Python instalado no computador. O projeto utiliza os módulos `csv` e `json` da biblioteca padrão, portanto não é necessário instalar bibliotecas externas.

1. Baixe ou clone este repositório do GitHub.
2. Certifique-se de que `analise.py`, `cafe.csv` e `cafe.json` estejam na mesma pasta.
3. Abra o terminal nessa pasta.
4. Execute o comando:

```bash
python analise.py
```

O programa fará a leitura dos arquivos e apresentará o resumo da análise no terminal.

## 6. Observação sobre os dados

O arquivo JSON contém um orçamento previsto para despesas, mas o CSV disponibilizado registra somente vendas. Por isso, os dados permitem analisar o faturamento, mas não calcular despesas efetivamente realizadas ou lucro. O orçamento está registrado como parâmetro de planejamento da empresa.

---

**Trabalho prático — Lógica de Programação com Python**  
**Conteúdos:** arquivos CSV e JSON, leitura de dados e análise com Python.
