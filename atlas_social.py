# Panorama Global - Indicadores Sociais e Econômicos dos Países
# Consulta dados do Banco Mundial e compara até 10 países em uma tabela e em gráficos.
# Requisitos: pip install requests pandas matplotlib

# ---------------------------------------------------------------
# Bibliotecas
# ---------------------------------------------------------------
import unicodedata  # remove os acentos dos nomes digitados
import requests     # consulta a API do Banco Mundial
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

    resposta = requests.get(endereco, params=parametros, timeout=30)
    resposta.raise_for_status()  # interrompe a consulta se a API retornar erro HTTP
    registros = resposta.json()[1] or []  # a posição 1 contém os dados dos países

    # Organiza a resposta no formato: código do país -> valor encontrado.
    return {r["countryiso3code"]: r["value"] for r in registros}

# ---------------------------------------------------------------
# Tabela com os indicadores
# ---------------------------------------------------------------
def montar_tabela(paises_escolhidos):
    colunas = {}
    for codigo, nome in INDICADORES.items():
        print(f"Buscando: {nome}...")
        colunas[nome] = buscar_indicador(codigo, paises_escolhidos.keys())

    # Mantém todos os países escolhidos, mesmo quando algum indicador não tiver valor.
    tabela = pd.DataFrame(colunas, index=paises_escolhidos.keys())
    tabela.rename(index=paises_escolhidos, inplace=True)
    tabela["População (milhões)"] /= 1_000_000  # transforma a população em milhões
    return tabela

# ---------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------
def mostrar_graficos(tabela):
    figura, graficos = plt.subplots(2, 3, figsize=(18, 9))
    for grafico, indicador in zip(graficos.flat, tabela.columns):
        grafico.bar(tabela.index, tabela[indicador], color="steelblue")
        grafico.set_title(indicador)
        grafico.tick_params(axis="x", rotation=50)
    figura.suptitle("Indicadores Sociais e Econômicos dos Países (Banco Mundial)",
                    fontsize=16)
    plt.tight_layout()
    plt.show()

# ---------------------------------------------------------------
# Início do programa
# ---------------------------------------------------------------
def main():
    paises_escolhidos = pedir_paises_ao_usuario()
    tabela = montar_tabela(paises_escolhidos)

    # Ajusta a exibição para o terminal mostrar todas as colunas.
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)
    print("\n", tabela.round(2))
    mostrar_graficos(tabela)


if __name__ == "__main__":
    main()
