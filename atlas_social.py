# Atlas Social - Indicadores Sociais e Econômicos dos Países
# Consulta dados do Banco Mundial e compara até 10 países em uma tabela e em gráficos.
# Requisitos: pip install requests pandas matplotlib

# ---------------------------------------------------------------
# Bibliotecas
# ---------------------------------------------------------------
import unicodedata  # remove os acentos dos nomes digitados
import requests     # consulta a API do Banco Mundial
import time         # espera entre as tentativas de consulta
import pandas as pd # organiza os dados em uma tabela
import matplotlib.pyplot as plt  # cria os gráficos

LIMITE_DE_PAISES = 10

# Nome do país em português -> código usado pelo Banco Mundial.
# Para adicionar outro país, basta colocar uma linha aqui.
CODIGOS_DOS_PAISES = {
    "Afeganistão": "AFG",
    "África do Sul": "ZAF",
    "Alemanha": "DEU",
    "Angola": "AGO",
    "Arábia Saudita": "SAU",
    "Argélia": "DZA",
    "Argentina": "ARG",
    "Austrália": "AUS",
    "Áustria": "AUT",
    "Bangladesh": "BGD",
    "Bélgica": "BEL",
    "Bolívia": "BOL",
    "Brasil": "BRA",
    "Cabo Verde": "CPV",
    "Canadá": "CAN",
    "Chile": "CHL",
    "China": "CHN",
    "Colômbia": "COL",
    "Coreia do Sul": "KOR",
    "Costa Rica": "CRI",
    "Cuba": "CUB",
    "Dinamarca": "DNK",
    "Egito": "EGY",
    "Emirados Árabes Unidos": "ARE",
    "Equador": "ECU",
    "Espanha": "ESP",
    "Estados Unidos": "USA",
    "EUA": "USA",
    "Etiópia": "ETH",
    "Filipinas": "PHL",
    "Finlândia": "FIN",
    "França": "FRA",
    "Grécia": "GRC",
    "Guiné-Bissau": "GNB",
    "Haiti": "HTI",
    "Holanda": "NLD",
    "Países Baixos": "NLD",
    "Índia": "IND",
    "Indonésia": "IDN",
    "Irã": "IRN",
    "Iraque": "IRQ",
    "Irlanda": "IRL",
    "Israel": "ISR",
    "Itália": "ITA",
    "Japão": "JPN",
    "Marrocos": "MAR",
    "México": "MEX",
    "Moçambique": "MOZ",
    "Nigéria": "NGA",
    "Noruega": "NOR",
    "Nova Zelândia": "NZL",
    "Paquistão": "PAK",
    "Paraguai": "PRY",
    "Peru": "PER",
    "Polônia": "POL",
    "Portugal": "PRT",
    "Quênia": "KEN",
    "Reino Unido": "GBR",
    "República Tcheca": "CZE",
    "Rússia": "RUS",
    "São Tomé e Príncipe": "STP",
    "Suécia": "SWE",
    "Suíça": "CHE",
    "Tailândia": "THA",
    "Timor-Leste": "TLS",
    "Turquia": "TUR",
    "Ucrânia": "UKR",
    "Uruguai": "URY",
    "Venezuela": "VEN",
    "Vietnã": "VNM"
}

# Código do indicador -> nome que aparece na tabela e nos gráficos.
INDICADORES = {
    "SP.POP.TOTL": "População (milhões)",
    "SP.DYN.LE00.IN": "Expectativa de vida (anos)",
    "SE.XPD.TOTL.GD.ZS": "Gasto em educação (% do PIB)",
    "NY.GDP.PCAP.CD": "PIB per capita (US$)",
    "SL.UEM.TOTL.ZS": "Desemprego (% da força de trabalho)",
    "EG.ELC.ACCS.ZS": "Acesso à eletricidade (% da população)"
}

# ---------------------------------------------------------------
# Entrada e preparação dos países
# ---------------------------------------------------------------
def simplificar_texto(texto):
    """Deixa o texto em minúsculas e sem acentos. Ex.: 'Japão' -> 'japao'."""
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(letra for letra in texto
                    if unicodedata.category(letra) != "Mn")
    return texto.lower().strip()


# Assim, o usuário pode escrever "japao" ou "Japão" e encontrar o mesmo país.
PAISES_SIMPLIFICADOS = {
    simplificar_texto(nome): (nome, codigo)
    for nome, codigo in CODIGOS_DOS_PAISES.items()
}


def pedir_paises_ao_usuario():
    """Recebe os países e devolve um dicionário no formato {código: nome}."""
    while True:
        texto = input(f"Digite até {LIMITE_DE_PAISES} países separados por vírgula "
                      "(ex.: brasil, japao, mexico): ")
        escolhidos, nao_encontrados = {}, []

        # Separa a entrada e confere cada país na lista cadastrada.
        for nome_digitado in texto.split(","):
            nome = nome_digitado.strip()
            if not nome:
                continue
            pais = PAISES_SIMPLIFICADOS.get(simplificar_texto(nome))
            if pais:
                escolhidos[pais[1]] = pais[0]
            else:
                nao_encontrados.append(nome)

        if nao_encontrados:
            print("Países não encontrados (serão ignorados):",
                  ", ".join(nao_encontrados))
        if not escolhidos:
            print("Nenhum país válido foi digitado. Tente novamente.\n")
        elif len(escolhidos) > LIMITE_DE_PAISES:
            print(f"Você digitou {len(escolhidos)} países. O máximo é "
                  f"{LIMITE_DE_PAISES}. Tente novamente.\n")
        else:
            return escolhidos

# ---------------------------------------------------------------
# Consulta à API do Banco Mundial
# ---------------------------------------------------------------
def buscar_indicador(codigo_indicador, codigos_paises):
    """Busca o valor mais recente disponível de um indicador para cada país."""
    endereco = ("https://api.worldbank.org/v2/country/"
                f"{';'.join(codigos_paises)}/indicator/{codigo_indicador}")
    parametros = {"format": "json", "mrnev": 1, "per_page": 100}

    # A API pode demorar para responder. Por isso, tentamos até 3 vezes.
    for tentativa in range(1, 4):
        try:
            # 10 segundos para conectar e até 90 segundos para receber os dados.
            resposta = requests.get(endereco, params=parametros,
                                    timeout=(10, 90))
            resposta.raise_for_status()

            dados = resposta.json()

            # Confere se a API devolveu a estrutura JSON esperada.
            if not isinstance(dados, list) or len(dados) < 2:
                raise ValueError("A API retornou uma resposta em formato inesperado.")

            registros = dados[1] or []  # a posição 1 contém os dados dos países
            if not isinstance(registros, list):
                raise ValueError("A lista de registros retornada pela API é inválida.")

            # Organiza a resposta no formato: código do país -> valor encontrado.
            return {
                registro["countryiso3code"]: registro.get("value")
                for registro in registros
                if registro.get("countryiso3code")
            }

        except requests.RequestException:
            # Se ainda houver tentativas, espera um pouco antes de consultar de novo.
            if tentativa < 3:
                espera = tentativa * 3
                print(f"A consulta falhou. Nova tentativa em {espera}s "
                      f"({tentativa + 1}/3)...")
                time.sleep(espera)
            else:
                # Depois da última tentativa, o montar_tabela() pula este indicador.
                raise

# ---------------------------------------------------------------
# Tabela com os indicadores
# ---------------------------------------------------------------
def montar_tabela(paises_escolhidos):
    colunas = {}

    # Cada indicador é consultado separadamente.
    # Se um deles falhar, o programa avisa e continua com o próximo.
    for codigo, nome in INDICADORES.items():
        print(f"\nBuscando: {nome}...")

        try:
            valores = buscar_indicador(codigo, paises_escolhidos.keys())
        except requests.RequestException as erro:
            print(f"Não foi possível consultar '{nome}'. Indicador ignorado.")
            print(f"Detalhes: {erro}\n")
            continue
        except (ValueError, KeyError, TypeError) as erro:
            # Também ignora respostas que chegaram, mas vieram em formato inválido.
            print(f"A resposta de '{nome}' não pôde ser utilizada. Indicador ignorado.")
            print(f"Detalhes: {erro}\n")
            continue

        # Se nenhum país tiver valor, não adianta criar uma coluna vazia.
        if not any(valor is not None for valor in valores.values()):
            print(f"Não há dados disponíveis para '{nome}'. Indicador ignorado.\n")
            continue

        colunas[nome] = valores
        print(f"Indicador carregado: {nome}")

    # Se todos os indicadores falharem, devolve uma tabela vazia.
    if not colunas:
        return pd.DataFrame(index=paises_escolhidos.keys())

    # Mantém todos os países escolhidos; onde não houver valor, aparece NaN.
    tabela = pd.DataFrame(colunas, index=paises_escolhidos.keys())
    tabela.rename(index=paises_escolhidos, inplace=True)

    # Só divide se a consulta de população tiver sido concluída.
    if "População (milhões)" in tabela.columns:
        tabela["População (milhões)"] /= 1_000_000

    return tabela

# ---------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------
def mostrar_graficos(tabela):
    quantidade = len(tabela.columns)
    colunas = min(3, quantidade)  # no máximo 3 gráficos por linha
    linhas = (quantidade + colunas - 1) // colunas

    # A quantidade de gráficos se ajusta aos indicadores que foram consultados.
    figura, graficos = plt.subplots(linhas, colunas,
                                    figsize=(6 * colunas, 4.5 * linhas),
                                    squeeze=False)

    for grafico, indicador in zip(graficos.flat, tabela.columns):
        grafico.bar(tabela.index, tabela[indicador], color="steelblue")
        grafico.set_title(indicador)
        grafico.tick_params(axis="x", rotation=50)

    # Esconde os espaços que sobrarem quando houver menos de 3 ou 6 indicadores.
    for grafico in graficos.flat[quantidade:]:
        grafico.set_visible(False)

    figura.suptitle("Atlas Social - Indicadores Sociais e Econômicos (Banco Mundial)",
                    fontsize=16)
    plt.tight_layout()
    plt.show()

# ---------------------------------------------------------------
# Início do programa
# ---------------------------------------------------------------
def main():
    paises_escolhidos = pedir_paises_ao_usuario()

    # Cada indicador é tratado separadamente. Se todos falharem,
    # não há tabela nem gráficos para mostrar.
    tabela = montar_tabela(paises_escolhidos)
    if tabela.empty or len(tabela.columns) == 0:
        print("\nNenhum indicador pôde ser consultado no Banco Mundial.")
        print("Confira sua conexão com a internet e tente novamente.")
        return

    # Ajusta a exibição para o terminal mostrar todas as colunas.
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)
    print("\nIndicadores disponíveis:\n")
    print(tabela.round(2))

    # Mostra somente os gráficos dos indicadores que foram consultados.
    mostrar_graficos(tabela)


if __name__ == "__main__":
    main()
