# Atividade Avaliativa - Pandas e Matplotlib
# Tema 9 - Restaurante e pedidos
# Aluno: Rômulo Galdino Santos de França
#
# Neste trabalho utilizo Python para analisar os pedidos
# de um restaurante a partir de uma planilha Excel.
# Utilizo o Pandas para ler, calcular, filtrar e agrupar
# os dados, e o Matplotlib para apresentar os resultados
# através de gráficos.
# O objetivo é identificar o faturamento do restaurante,
# os pratos mais vendidos, as formas de pagamento mais
# utilizadas e o ticket médio dos pedidos.

# Aqui importo o Pandas para trabalhar com os dados da planilha
# e o Matplotlib para criar os gráficos.
import pandas as pd
import matplotlib.pyplot as plt


# Uso azul-bebê como cor principal e repito os tons de azul,
# verde e areia para combinar os três gráficos.
azul_bebe = "#A9D8FA"
azul_destaque = "#659FC9"
verde_claro = "#B3D5CD"
verde_destaque = "#79B3A6"
areia = "#EFC995"
fundo = "#F5FAFE"
azul_marinho = "#17374D"

# Defino o mesmo fundo, a mesma fonte e o mesmo estilo de eixos
# para toda a apresentação.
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


# Nesta função faço a leitura do arquivo Excel com o openpyxl
# e retorno os dados para utilizar no restante do programa.
def carregar_dados(nome_arquivo):
    dados = pd.read_excel(nome_arquivo, engine="openpyxl")
    return dados


# Nesta função crio uma cópia dos dados para manter a planilha
# original sem alterações durante os cálculos.
def preparar_dados(df):
    dados = df.copy()

    # Crio a coluna valor_total multiplicando a quantidade
    # pelo preço unitário de cada prato.
    dados["valor_total"] = dados["quantidade"] * dados["preco_unitario"]
    return dados


# Nesta função calculo e apresento os cinco indicadores
# solicitados para analisar os pedidos do restaurante.
def exibir_indicadores(df):
    # Uso o sum() para somar o valor de todos os registros
    # e encontrar o faturamento total do restaurante.
    faturamento_total = df["valor_total"].sum()

    # Uso o groupby() para reunir os registros do mesmo prato,
    # o sum() para somar os valores e o sort_values() para ordenar.
    faturamento_por_prato = (
        df.groupby("prato")["valor_total"]
        .sum()
        .sort_values(ascending=False)
    )

    # Agrupo as categorias e somo as quantidades vendidas.
    # Depois ordeno para identificar a categoria mais vendida.
    quantidade_por_categoria = (
        df.groupby("categoria")["quantidade"]
        .sum()
        .sort_values(ascending=False)
    )

    # Agrupo as formas de pagamento e uso o count() na coluna pedido
    # para contar quantos pedidos utilizaram cada forma de pagamento.
    pedidos_por_pagamento = (
        df.groupby("forma_pagamento")["pedido"]
        .count()
        .sort_values(ascending=False)
    )

    # Agrupo primeiro pelo código do pedido e somo os valores.
    # Depois uso o mean() para calcular o ticket médio dos pedidos.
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


# Nesta função aplico o filtro solicitado para selecionar
# apenas os pedidos que foram pagos via Pix.
def filtrar_pedidos(df):
    pedidos_pix = df[df["forma_pagamento"] == "Pix"]

    print("\nPedidos pagos via Pix:")
    print(pedidos_pix)


# Nesta função agrupo as categorias e somo o valor total de cada uma.
# Escolhi o gráfico de barras porque ele facilita a comparação
# do faturamento entre as categorias.
def gerar_grafico_faturamento_categoria(df):
    faturamento_por_categoria = df.groupby("categoria")["valor_total"].sum()

    # Uso um azul mais forte na categoria com maior faturamento.
    maior_valor = faturamento_por_categoria.max()
    cores_barras = [
        azul_destaque if valor == maior_valor else azul_bebe
        for valor in faturamento_por_categoria.values
    ]

    # Crio a figura e uso o index para os nomes das categorias
    # e values para os valores que formam as barras.
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(
        faturamento_por_categoria.index,
        faturamento_por_categoria.values,
        color=cores_barras,
        width=0.62
    )

    # Defino o título e os nomes dos eixos. Tiro os números da lateral
    # e a grade porque os valores já aparecem nas barras.
    ax.set_title("Faturamento por categoria")
    ax.set_xlabel("Categoria")
    ax.set_ylabel("Faturamento em R$")
    ax.set_yticks([])
    ax.grid(False)

    # Escrevo o valor em reais acima de cada barra e deixo
    # espaço no topo para o rótulo da barra mais alta.
    for posicao, valor in enumerate(faturamento_por_categoria.values):
        reais, centavos = f"{valor:,.2f}".split(".")
        rotulo = f"R$ {reais.replace(',', '.')},{centavos}"
        ax.text(posicao, valor, rotulo, ha="center", va="bottom", fontweight="bold")
    ax.margins(y=0.16)

    # Ajusto os espaços e salvo o gráfico em PNG antes de exibir,
    # conforme solicitado na atividade.
    plt.tight_layout(pad=1.5)
    fig.savefig("faturamento_categoria.png", dpi=300, bbox_inches="tight")


# Nesta função agrupo os pratos e somo a quantidade vendida de cada um.
# Escolhi o gráfico de barras porque ele facilita a comparação
# das quantidades vendidas entre os diferentes pratos.
def gerar_grafico_quantidade_prato(df):
    quantidade_por_prato = df.groupby("prato")["quantidade"].sum()

    # Destaco com o mesmo tom os pratos empatados em primeiro lugar.
    maior_quantidade = quantidade_por_prato.max()
    cores_barras = [
        verde_destaque if quantidade == maior_quantidade else verde_claro
        for quantidade in quantidade_por_prato.values
    ]

    # Crio as barras usando os nomes dos pratos e suas quantidades.
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(
        quantidade_por_prato.index,
        quantidade_por_prato.values,
        color=cores_barras,
        width=0.62
    )

    # Giro os nomes dos pratos para evitar que fiquem sobrepostos.
    ax.set_title("Quantidade vendida por prato")
    ax.set_xlabel("Prato")
    ax.set_ylabel("Quantidade vendida")
    ax.tick_params(axis="x", rotation=45)
    ax.set_yticks([])
    ax.grid(False)

    # Escrevo a quantidade vendida acima de cada barra e deixo
    # espaço no topo para os rótulos.
    for posicao, quantidade in enumerate(quantidade_por_prato.values):
        ax.text(posicao, quantidade, f"{quantidade}", ha="center", va="bottom", fontweight="bold")
    ax.margins(y=0.16)

    plt.tight_layout(pad=1.5)


# Nesta função agrupo as formas de pagamento e conto os pedidos.
# Uso a pizza em formato de rosca para mostrar os percentuais
# de cada forma de pagamento e o total de pedidos no centro.
def gerar_grafico_formas_pagamento(df):
    pedidos_por_pagamento = df.groupby("forma_pagamento")["pedido"].count()

    # Coloco a quantidade de pedidos junto ao nome de cada forma
    # de pagamento e mostro o percentual dentro de cada fatia.
    rotulos_pagamento = []
    for forma_pagamento, quantidade in pedidos_por_pagamento.items():
        rotulos_pagamento.append(f"{forma_pagamento}\n{quantidade} pedidos")

    fig, ax = plt.subplots(figsize=(8, 6))
    # Repito as cores das barras na rosca e separo as fatias
    # com a cor do fundo.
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

    # Somo as contagens e mostro o total no espaço central.
    total_pedidos = pedidos_por_pagamento.sum()
    ax.text(0, 0.05, f"{total_pedidos}", ha="center", va="center", fontsize=28, fontweight="bold")
    ax.text(0, -0.15, "pedidos", ha="center", va="center", fontsize=11)

    # Uso axis("equal") para manter a rosca circular.
    ax.axis("equal")

    plt.tight_layout(pad=1.5)


# Aqui inicio o fluxo principal carregando a planilha existente.
dados_restaurante = carregar_dados("romuloGaldinoSantosDeFranca.xlsx")

# Uso o head() para visualizar as cinco primeiras linhas
# e conferir se os dados foram carregados corretamente.
print("Primeiras cinco linhas da planilha:")
print(dados_restaurante.head())

# Uso shape[0] para mostrar a quantidade de registros
# e shape[1] para mostrar a quantidade de colunas.
print(f"\nQuantidade de registros: {dados_restaurante.shape[0]}")
print(f"Quantidade de colunas: {dados_restaurante.shape[1]}")

# Preparo os dados, apresento os indicadores, aplico o filtro
# de pagamentos via Pix e gero os três gráficos solicitados.
dados_restaurante = preparar_dados(dados_restaurante)
exibir_indicadores(dados_restaurante)
filtrar_pedidos(dados_restaurante)

# Aplico o mesmo estilo aos três gráficos e abro todos juntos.
with plt.rc_context(estilo_graficos):
    gerar_grafico_faturamento_categoria(dados_restaurante)
    gerar_grafico_quantidade_prato(dados_restaurante)
    gerar_grafico_formas_pagamento(dados_restaurante)
    plt.show()

# Com essa análise, pude observar que o faturamento total foi de R$ 1.818,10
# e que o Filé à parmegiana teve o maior faturamento, com R$ 471,90.
# Analisando os resultados, identifiquei que Pratos principais foi a categoria
# mais vendida, com 33 unidades, e Pix foi a forma mais usada, com 18 pedidos.
