import re
import json
import os
from datetime import datetime

CATEGORIAS = {
    "mercado":     ["mercado", "supermercado", "feira"],
    "transporte":  ["uber", "onibus", "gasolina", "99"],
    "alimentacao": ["almoco", "jantar", "cafe", "lanche", "ifood"],
    "moradia":     ["luz", "agua", "aluguel", "internet", "gas"],
    "saude":       ["farmacia", "remedio", "medico", "consulta"],
    "lazer":       ["netflix", "spotify", "cinema", "jogo"],
    "vestuario":   ["roupa", "sapato", "tenis", "camisa"],
}

ARQUIVO = "gastos.json"

def extrair_valor(mensagem):
    padrao = r"[\d]+[.,]?[\d]*"
    resultado = re.search(padrao, mensagem)
    if resultado:
        valor_texto = resultado.group().replace(",", ".")
        return float(valor_texto)
    return None

def detectar_categoria(mensagem):
    mensagem_lower = mensagem.lower()
    for categoria, palavras in CATEGORIAS.items():
        for palavra in palavras:
            if palavra in mensagem_lower:
                return categoria
    return "outros"

def carregar_gastos():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_gastos(gastos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(gastos, f, ensure_ascii=False, indent=2)

def registrar(mensagem):
    valor = extrair_valor(mensagem)

    if valor is None:
        print("Não encontrei um valor. Tente: 'gastei 20 reais no mercado'")
        return

    categoria = detectar_categoria(mensagem)

    novo_gasto = {
        "data":      datetime.now().strftime("%Y-%m-%d"),
        "hora":      datetime.now().strftime("%H:%M"),
        "valor":     valor,
        "categoria": categoria,
        "mensagem":  mensagem,
    }

    gastos = carregar_gastos()
    gastos.append(novo_gasto)
    salvar_gastos(gastos)

    print(f"✅ Registrado: R$ {valor:.2f} em '{categoria}'")

def relatorio():
    gastos = carregar_gastos()

    if not gastos:
        print("Nenhum gasto registrado ainda.")
        return

    total = 0
    por_categoria = {}

    for gasto in gastos:
        total += gasto["valor"]
        cat = gasto["categoria"]
        por_categoria[cat] = por_categoria.get(cat, 0) + gasto["valor"]

    print("\n📊 RELATÓRIO DE GASTOS")
    print("-" * 30)
    for cat, valor in por_categoria.items():
        print(f"  {cat:15s}: R$ {valor:.2f}")
    print("-" * 30)
    print(f"  {'TOTAL':15s}: R$ {total:.2f}\n")

print("💰 EconoAI - Registrador de Gastos")
print("Digite seu gasto ou 'relatorio' para ver o resumo. 'sair' para fechar.\n")

while True:
    entrada = input("Você: ").strip()
    if entrada.lower() == "sair":
        break
    elif entrada.lower() == "relatorio":
        relatorio()
    else:
        registrar(entrada)