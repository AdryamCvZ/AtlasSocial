# Atlas Social — Indicadores Sociais e Econômicos

O **Atlas Social** é um programa desenvolvido em Python que consulta dados do Banco Mundial para comparar indicadores sociais e econômicos de diferentes países. O usuário informa até 10 países, e o programa organiza os resultados em uma tabela e em gráficos de barras.

O programa consulta os indicadores separadamente. Caso algum deles não possa ser obtido, ele faz novas tentativas e, se a consulta continuar falhando, passa para o próximo indicador. Dessa forma, os resultados que estiverem disponíveis ainda podem ser apresentados, sem que uma falha isolada interrompa toda a execução.

## Informações da entrega

- **Título do projeto:** Atlas Social — Indicadores Sociais e Econômicos
- **Integrantes:**
  - `Adryam Magri Vital Freitas - 312312`
  - `Guilherme Lins de Albuquerque - 312346`
- **Vídeo de apresentação:** [Assistir ao vídeo de apresentação](https://drive.google.com/file/d/1VnbKj6k29ZB1UQgdFyPRRHGXqd9cY5wt/view?usp=sharing)
- **Repositório no GitHub:** https://github.com/AdryamCvZ/AtlasSocial

## Funcionalidades

- Permite consultar até **10 países por execução**.
- Aceita vários países em uma única entrada, separados por vírgula.
- Reconhece nomes com ou sem acentos e sem diferenciar maiúsculas de minúsculas.
- Informa quais nomes não foram encontrados e continua com os países válidos.
- Consulta seis indicadores no Banco Mundial.
- Busca o valor não nulo mais recente disponível para cada país e indicador.
- Exibe os resultados disponíveis em uma tabela no terminal.
- Gera gráficos de barras somente para os indicadores que conseguiram ser consultados.
- Organiza os gráficos automaticamente, com até três gráficos por linha.
- Converte a população absoluta para milhões de habitantes antes de exibir os resultados.
- Mantém os países selecionados na tabela mesmo quando algum deles não possui valor para determinado indicador.

## Indicadores consultados

| Indicador | Unidade / descrição |
| --- | --- |
| População | Milhões de habitantes |
| Expectativa de vida | Anos |
| Gasto em educação | Percentual do PIB |
| PIB per capita | Dólares americanos (US$) |
| Desemprego | Percentual da força de trabalho |
| Acesso à eletricidade | Percentual da população |

## Bibliotecas utilizadas

| Biblioteca | Para que é utilizada |
| --- | --- |
| `unicodedata` | Padroniza os nomes digitados, removendo os acentos. Faz parte da biblioteca padrão do Python. |
| `requests` | Envia as requisições HTTP para consultar a API do Banco Mundial e permite identificar falhas de conexão ou de resposta. |
| `time` | Faz pequenas pausas entre as tentativas de consulta. Faz parte da biblioteca padrão do Python. |
| `pandas` | Organiza os resultados em um `DataFrame`, com países nas linhas e indicadores nas colunas. |
| `matplotlib` | Cria e exibe os gráficos de barras. |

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

O programa valida os nomes, consulta os indicadores, mostra na tabela os dados que conseguiu obter e abre uma janela com os gráficos correspondentes.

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
4. **Consulta à API:** `buscar_indicador()` monta o endereço da API, envia a requisição, confere a resposta e organiza os valores encontrados por código de país. A função também realiza novas tentativas quando ocorre uma falha na requisição.
5. **Tratamento de falhas por indicador:** `montar_tabela()` consulta cada indicador separadamente. Se a consulta falhar mesmo após as tentativas, ou se a resposta vier em um formato que não possa ser utilizado, o indicador é ignorado e o programa continua com os demais.
6. **Tabela:** `montar_tabela()` reúne somente os indicadores que possuem pelo menos um valor disponível em um `DataFrame` e converte a população para milhões.
7. **Gráficos:** `mostrar_graficos()` cria um gráfico de barras para cada coluna disponível. A quantidade de linhas e colunas é calculada de acordo com o número de indicadores retornados, com no máximo três gráficos por linha.
8. **Execução principal:** `main()` chama as etapas na ordem correta: entrada, consulta, montagem da tabela e exibição dos gráficos. Se nenhum indicador puder ser consultado, informa o usuário e encerra sem tentar abrir gráficos vazios.

## Tratamento de erros e consultas indisponíveis

A API do Banco Mundial pode demorar para responder ou ficar temporariamente indisponível. Para evitar que uma falha isolada interrompa todo o programa, foram adicionadas algumas medidas:

- Cada indicador é consultado individualmente.
- Cada consulta pode ser tentada até **três vezes**.
- O tempo limite é de **10 segundos para estabelecer a conexão** e até **90 segundos para receber a resposta**.
- Entre as tentativas, o programa aguarda 3 segundos e depois 6 segundos.
- Se as três tentativas falharem, o indicador é ignorado e a consulta passa para o próximo.
- Respostas em formato inesperado ou inválido também são tratadas: o indicador correspondente é ignorado.
- Se a API não retornar nenhum valor aproveitável para um indicador, ele não é incluído na tabela nem nos gráficos.
- Se todos os indicadores falharem ou não tiverem dados, o programa informa que não conseguiu consultar os indicadores e não abre uma janela de gráficos vazia.

Assim, por exemplo, se a consulta de expectativa de vida falhar, mas população e PIB per capita forem obtidos, a tabela e os gráficos serão gerados com população e PIB per capita. Os demais indicadores continuam sendo consultados normalmente.

## Fluxo dos dados

```text
Países digitados pelo usuário
           ↓
Padronização e validação dos nomes
           ↓
Nomes convertidos em códigos de país
           ↓
Consulta individual de cada indicador
           ↓
Tentativas adicionais em caso de falha
           ↓
Indicadores sem resposta aproveitável são ignorados
           ↓
Valores disponíveis organizados pelo Pandas
           ↓
Tabela com os indicadores disponíveis
           ↓
Gráficos gerados de acordo com os indicadores obtidos
```

## Fonte dos dados e observações

Os dados são obtidos pela API pública do **Banco Mundial**:

- API: https://api.worldbank.org/v2/
- Portal de dados: https://data.worldbank.org/

O programa utiliza o parâmetro `mrnev=1` para solicitar o valor não nulo mais recente disponível para cada país e indicador. Por isso, **os valores exibidos para países diferentes podem corresponder a anos diferentes**. O ano de referência também pode variar entre os indicadores de um mesmo país.

Quando a API não possui um valor para determinado país, a tabela pode apresentar `NaN`, que representa um dado ausente. Isso é diferente de uma falha na consulta: se nenhum país tiver valor para um indicador, esse indicador é deixado de fora da tabela e dos gráficos.

A consulta depende de uma conexão ativa com a internet. As novas tentativas ajudam quando a API apresenta lentidão temporária, mas não garantem a obtenção dos dados quando o serviço está indisponível.

## Como adicionar um país ou indicador

- **Novo país:** adicione o nome em português e o respectivo código de três letras do Banco Mundial ao dicionário `CODIGOS_DOS_PAISES`, no início do arquivo.
- **Novo indicador:** adicione o código oficial e o nome de exibição ao dicionário `INDICADORES`. A grade de gráficos se ajusta automaticamente à quantidade de indicadores disponíveis, mantendo o limite de três gráficos por linha.
