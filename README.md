# Atlas Social — Indicadores Sociais e Econômicos

O **Atlas Social** é um programa desenvolvido em Python que consulta dados do Banco Mundial para comparar indicadores sociais e econômicos de diferentes países. O usuário informa até 10 países, e o programa organiza os resultados em uma tabela e em seis gráficos de barras.

## Informações da entrega

- **Título do projeto:** Atlas Social — Indicadores Sociais e Econômicos
- **Integrantes:**
  - `Adryam Magri Vital Freitas - 312312`
  - `Guilherme Lins de Albuquerque - 312346`
- **Vídeo de apresentação:** `[Vídeo Apresentação]` (Em desenvolvimento)

## Funcionalidades

- Permite consultar até **10 países por execução**.
- Aceita vários países em uma única entrada, separados por vírgula.
- Reconhece nomes com ou sem acentos e sem diferenciar maiúsculas de minúsculas.
- Informa quais nomes não foram encontrados e continua com os países válidos.
- Consulta seis indicadores no Banco Mundial.
- Busca o valor não nulo mais recente disponível para cada país e indicador.
- Exibe os resultados em uma tabela no terminal.
- Gera seis gráficos de barras, organizados em duas linhas e três colunas.
- Converte a população absoluta para milhões de habitantes antes de exibir os resultados.

## Indicadores consultados


| Indicador              | Unidade / descrição            |
| ---------------------- | -------------------------------- |
| População            | Milhões de habitantes           |
| Expectativa de vida    | Anos                             |
| Gasto em educação    | Percentual do PIB                |
| PIB per capita         | Dólares americanos (US$)        |
| Desemprego             | Percentual da força de trabalho |
| Acesso à eletricidade | Percentual da população        |

## Bibliotecas utilizadas


| Biblioteca    | Para que é utilizada                                                                          |
| ------------- | ---------------------------------------------------------------------------------------------- |
| `unicodedata` | Padroniza os nomes digitados, removendo os acentos. Faz parte da biblioteca padrão do Python. |
| `requests`    | Envia as requisições HTTP para consultar a API do Banco Mundial.                             |
| `pandas`      | Organiza os resultados em um`DataFrame`, com países nas linhas e indicadores nas colunas.     |
| `matplotlib`  | Cria e exibe os gráficos de barras.                                                           |

## Requisitos

- Python 3 instalado.
- Conexão com a internet, pois os dados são consultados on-line.

## Como instalar e executar

1. Baixe ou clone este repositório:

   ```bash
   git clone https://github.com/AdryamCvZ/AtlasSocial
   ```
2. Entre na pasta do projeto:

   ```bash
   cd AtlasSocial
   ```
3. Instale as bibliotecas necessárias:

   ```bash
   python -m pip install requests pandas matplotlib
   ```
4. Execute o programa:

   ```bash
   python atlas_social.py
   ```
5. Quando o terminal solicitar, digite os países separados por vírgula. Exemplo:

   ```text
   brasil, japao, alemanha, mexico
   ```

O programa valida os nomes, consulta os indicadores, mostra a tabela e abre a janela com os gráficos.

## Estrutura do projeto

```text
AtlasSocial/
├── atlas_social.py        # Código principal do projeto
└── README.md              # Documentação e instruções de execução
```

## Como o código está organizado

O código foi dividido em partes para deixar cada etapa mais fácil de localizar e entender:

1. **Configurações:** define o limite de países, os códigos reconhecidos e os indicadores consultados.
2. **Preparação dos nomes:** a função `simplificar_texto()` remove acentos e padroniza a escrita. Um dicionário auxiliar permite localizar os países mesmo quando são digitados sem acentos.
3. **Entrada e validação:** `pedir_paises_ao_usuario()` recebe os países, ignora entradas vazias, avisa sobre nomes desconhecidos e verifica o limite de 10 países.
4. **Consulta à API:** `buscar_indicador()` monta o endereço da API, envia a requisição e organiza os valores encontrados por código de país.
5. **Tabela:** `montar_tabela()` percorre os seis indicadores, reúne as respostas em um `DataFrame` e converte a população para milhões.
6. **Gráficos:** `mostrar_graficos()` cria um gráfico de barras para cada coluna da tabela.
7. **Execução principal:** `main()` chama as etapas na ordem correta: entrada, consulta, tabela e gráficos.

## Fluxo dos dados

```text
Países digitados pelo usuário
           ↓
Padronização e validação dos nomes
           ↓
Nomes convertidos em códigos de país
           ↓
Consultas à API do Banco Mundial
           ↓
Valores organizados pelo Pandas
           ↓
Tabela com os indicadores
           ↓
Seis gráficos de barras
```

## Fonte dos dados e observações

Os dados são obtidos pela API pública do **Banco Mundial**:

- API: https://api.worldbank.org/v2/
- Portal de dados: https://data.worldbank.org/

O programa utiliza o parâmetro `mrnev=1` para solicitar o valor não nulo mais recente disponível para cada país e indicador. Por isso, **os valores exibidos para países diferentes podem corresponder a anos diferentes**. O ano de referência também pode variar entre os indicadores de um mesmo país.

Quando a API não possui um valor para determinado indicador, a tabela pode apresentar `NaN`, que representa um dado ausente. A consulta depende de uma conexão ativa com a internet.

## Como adicionar um país ou indicador

- **Novo país:** adicione o nome em português e o respectivo código de três letras do Banco Mundial ao dicionário `CODIGOS_DOS_PAISES`, no início do arquivo.
- **Novo indicador:** adicione o código oficial e o nome de exibição ao dicionário `INDICADORES`. A grade de gráficos é configurada para seis indicadores (2 linhas por 3 colunas); se o total mudar, ajuste também o tamanho da grade em `mostrar_graficos()`.
