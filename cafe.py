# importação dos arquivos .csv e .json

import csv
import json

# ler arquivo .json

with open("cafe.json", "r", encoding="utf-8") as arquivo:
    config = json.load(arquivo)

#criação de uma lista

vendas = []

# ler arquivo .csv
with open("cafe.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        quantidade = int(linha["quantidade"])
        preco = float(linha["preco_unitario"])

        total = quantidade * preco

        vendas.append([
            linha["produto"],
            quantidade,
            total
        ])

# Calcular faturamento e unidades

faturamento = 0
unidades = 0

for venda in vendas:
    faturamento += venda[2]
    unidades += venda[1]

# Calcular quantidades por produtos

quantidades = {}

for venda in vendas:
    produto = venda[0]
    quantidade = venda[1]

    if produto in quantidades:
        quantidades[produto] += quantidade
    else:
        quantidades[produto] = quantidade

# Encontrar produto mais vendido

produto_mais_vendido = ""
maior_quantidade = 0

for produto in quantidades:
    if quantidades[produto] > maior_quantidade:
        maior_quantidade = quantidades[produto]
        produto_mais_vendido = produto

# Definir meta

meta = config["meta_faturamento"]

# Relatório

print("RELATORIO DE VENDAS")
print("Empresa:", config["empresa"])
print("Periodo:", config["periodo"])

print("Numero de vendas:", len(vendas))
print("Unidades vendidas:", unidades)
print("Faturamento total: R$", round(faturamento, 2))

print("Produto mais vendido:", produto_mais_vendido)
print("Quantidade:", maior_quantidade)

print("Meta: R$", meta)

if faturamento >= meta:
    print("A meta foi atingida!")
else:
    print("A meta nao foi atingida.")
    print("Faltaram R$", round(meta - faturamento, 2))
print(cafe.csv)