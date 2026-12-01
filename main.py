# Tema 9 - Restaurante e pedidos
# Aluno: Rômulo Galdino Santos de França

# IMPORTAR AS BIBLIOTECAS
import pandas as pd
import matplotlib.pyplot as plt


# CORES DO GRÁFICO
azul_bebe = "#A9D8FA"
azul_destaque = "#659FC9"
verde_claro = "#B3D5CD"
verde_destaque = "#79B3A6"
areia = "#EFC995"
fundo = "#F5FAFE"
azul_marinho = "#17374D"

# UNIFICANDO AS FOTES E FUNDOS DOS GRÁFICOS
estilo_graficos = {
    "figure.facecolor": fundo,
    "axes.facecolor": fundo,
    "axes.edgecolor": "#ADC4D4",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.titlelocation": "left",
    "axes.titleweight": "bold",
    "axes.titlesize": 17,
    "axes.titlepad": 14,
    "axes.labelcolor": azul_marinho,
    "axes.labelpad": 10,
    "font.family": "DejaVu Sans",
    "text.color": azul_marinho,
    "xtick.labelcolor": azul_marinho,
    "xtick.major.size": 0,
    "xtick.major.pad": 8,
}


#CARREGA OS DADOS DA PLANILHA EXISTENTE
def carregar_dados(nome_arquivo):
    dados = pd.read_excel(nome_arquivo, engine="openpyxl")
    return dados


# COPIA DOS DADOS 
def preparar_dados(df):
    dados = df.copy()

    # CRIAR COLUNA
    dados["valor_total"] = dados["quantidade"] * dados["preco_unitario"]
    return dados

# APRESENTAR INDICADORES.
def exibir_indicadores(df):
    # SOMAR 
    faturamento_total = df["valor_total"].sum()

    # REUNIR E ORDENAR
    faturamento_por_prato = (
        df.groupby("prato")["valor_total"]
        .sum()
        .sort_values(ascending=False)
    )

    # REUNIR E ORDENAR
    quantidade_por_categoria = (
        df.groupby("categoria")["quantidade"]
        .sum()
        .sort_values(ascending=False)
    )
    
    # REUNIR QUANTIDADES DE PEDIDOS E ORDENAR 
    pedidos_por_pagamento = (
        df.groupby("forma_pagamento")["pedido"]
        .count()
        .sort_values(ascending=False)
    )

    # CALCULAR A MÉDIA DO TICKET
    ticket_medio = (
        df.groupby("pedido")["valor_total"]
        .sum()
        .mean()
    )

    print("\nIndicadores do restaurante:")
    print(f"Faturamento total: R$ {faturamento_total:.2f}")
    print(
        f"Prato com maior faturamento: {faturamento_por_prato.index[0]} "
        f"- R$ {faturamento_por_prato.values[0]:.2f}"
    )
    print(
        f"Categoria mais vendida: {quantidade_por_categoria.index[0]} "
        f"- {quantidade_por_categoria.values[0]} unidades"
    )
    print(
        f"Forma de pagamento mais usada: {pedidos_por_pagamento.index[0]} "
        f"- {pedidos_por_pagamento.values[0]} pedidos"
    )
    print(f"Ticket médio dos pedidos: R$ {ticket_medio:.2f}")


# APENAS PIX
def filtrar_pedidos(df):
    pedidos_pix = df[df["forma_pagamento"] == "Pix"]

    print("\nPedidos pagos via Pix:")
    print(pedidos_pix)


# CRIACAO DE GRÁFICO DE BARRAS PARA O FATURAMENTO POR CATEGORIA
def gerar_grafico_faturamento_categoria(df):
    faturamento_por_categoria = df.groupby("categoria")["valor_total"].sum()

    # DESTACAR PRIMEIRO LUGAR
    maior_valor = faturamento_por_categoria.max()
    cores_barras = [
        azul_destaque if valor == maior_valor else azul_bebe
        for valor in faturamento_por_categoria.values
    ]

    # CRIAR A FIGURA E O EIXO, DEFINIR AS CARACTERÍSTICAS DAS BARRAS
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(
        faturamento_por_categoria.index,
        faturamento_por_categoria.values,
        color=cores_barras,
        width=0.62
    )

    # MANIPULAR O EIXO X E Y, DEFINIR TÍTULO E RÓTULOS
    ax.set_title("Faturamento por categoria")
    ax.set_xlabel("Categoria")
    ax.set_ylabel("Faturamento em R$")
    ax.set_yticks([])
    ax.grid(False)

    # MANIPULAR OS RÓTULOS DAS BARRAS PARA MOSTRAR O VALOR FORMATADO EM REAIS
    for posicao, valor in enumerate(faturamento_por_categoria.values):
        reais, centavos = f"{valor:,.2f}".split(".")
        rotulo = f"R$ {reais.replace(',', '.')},{centavos}"
        ax.text(posicao, valor, rotulo, ha="center", va="bottom", fontweight="bold")
    ax.margins(y=0.16)

    # SALVAR O GRÁFICO EM PNG
    plt.tight_layout(pad=1.5)
    fig.savefig("faturamento_categoria.png", dpi=300, bbox_inches="tight")


# GRAFICO DE BARRAS PARA A QUANTIDADE VENDIDA POR PRATO
def gerar_grafico_quantidade_prato(df):
    quantidade_por_prato = df.groupby("prato")["quantidade"].sum()

    #  DESTACAR PRIMEIRO LUGAR
    maior_quantidade = quantidade_por_prato.max()
    cores_barras = [
        verde_destaque if quantidade == maior_quantidade else verde_claro
        for quantidade in quantidade_por_prato.values
    ]

    # CRIAR BARRAS, E DEFINIR AS CARACTERÍSTICAS
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(
        quantidade_por_prato.index,
        quantidade_por_prato.values,
        color=cores_barras,
        width=0.62
    )

    # MANIPULAR O EIXO X E Y, DEFINIR TÍTULO E RÓTULOS
    ax.set_title("Quantidade vendida por prato")
    ax.set_xlabel("Prato")
    ax.set_ylabel("Quantidade vendida")
    ax.tick_params(axis="x", rotation=45)
    ax.set_yticks([])
    ax.grid(False)

    # CONFIGURAR OS RÓTULOS DAS BARRAS PARA MOSTRAR A QUANTIDADE VENDIDA
    for posicao, quantidade in enumerate(quantidade_por_prato.values):
        ax.text(posicao, quantidade, f"{quantidade}", ha="center", va="bottom", fontweight="bold")
    ax.margins(y=0.16)

    plt.tight_layout(pad=1.5)


# GRAFICO DE PIZZA PARA AS FORMAS DE PAGAMENTO
def gerar_grafico_formas_pagamento(df):
    pedidos_por_pagamento = df.groupby("forma_pagamento")["pedido"].count()

    # CONFIGURAR OS RÓTULOS PARA MOSTRAR A FORMA DE PAGAMENTO E A QUANTIDADE DE PEDIDOS
    rotulos_pagamento = []
    for forma_pagamento, quantidade in pedidos_por_pagamento.items():
        rotulos_pagamento.append(f"{forma_pagamento}\n{quantidade} pedidos")

    fig, ax = plt.subplots(figsize=(8, 6))

    # CARACTERÍSTICAS DO GRÁFICO
    ax.pie(
        pedidos_por_pagamento.values,
        labels=rotulos_pagamento,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.79,
        labeldistance=1.12,
        colors=[azul_bebe, areia, verde_claro, azul_destaque],
        textprops={"fontsize": 11},
        wedgeprops={"width": 0.42, "edgecolor": fundo, "linewidth": 3}
    )
    ax.set_title("Formas de pagamento")

    # MOSTRAR O TOTAL DE PEDIDOS
    total_pedidos = pedidos_por_pagamento.sum()
    ax.text(0, 0.05, f"{total_pedidos}", ha="center", va="center", fontsize=28, fontweight="bold")
    ax.text(0, -0.15, "pedidos", ha="center", va="center", fontsize=11)

    # MANTER O GRÁFICO CIRCULAR E AJUSTAR O LAYOUT
    ax.axis("equal")

    plt.tight_layout(pad=1.5)


# CHAMADA DA FUNÇÃO CARREGAR DADOS
dados_restaurante = carregar_dados("romuloGaldinoSantosDeFranca.xlsx")

#VISUALIZAR AS CINCO PRIMEIRAS LINHAS
print("Primeiras cinco linhas da planilha:")
print(dados_restaurante.head())

# QUABTIDADE DE REGISTROS E COLUNAS
print(f"\nQuantidade de registros: {dados_restaurante.shape[0]}")
print(f"Quantidade de colunas: {dados_restaurante.shape[1]}")

# CHAMADA DAS FUNÇÕES PREPARAR OS DADOS, EXIBIR INDICADORES E FILTRAR PEDIDOS
dados_restaurante = preparar_dados(dados_restaurante)
exibir_indicadores(dados_restaurante)
filtrar_pedidos(dados_restaurante)

# APLICAR O ESTILO DE GRÁFICOS E GERAR OS GRÁFICOS
with plt.rc_context(estilo_graficos):
    gerar_grafico_faturamento_categoria(dados_restaurante)
    gerar_grafico_quantidade_prato(dados_restaurante)
    gerar_grafico_formas_pagamento(dados_restaurante)
    plt.show()
