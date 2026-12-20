# 📊 E-commerce Analytics Studio — Pandas EDA, CLI & Simulações What-If

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Análise%20de%20Dados-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Computação%20Numérica-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualização-blue)
![HTML5](https://img.shields.io/badge/HTML5-Studio%20Web-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Estilização-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Interatividade-F7DF1E?logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-Gráficos-FF6384?logo=chartdotjs&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-Excel%20PT--BR-green)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-orange)

> Projeto prático de engenharia e análise de dados de e-commerce, com foco em análise exploratória de dados (EDA), auditoria, tipagem rigorosa, indicadores de desempenho, simulações What-If e desenvolvimento de ferramentas interativas.

O projeto nasceu como um laboratório exploratório em Jupyter Notebook e evoluiu para uma aplicação CLI reutilizável e uma interface web interativa.

A proposta é transformar um exercício de análise de dados em uma solução estruturada de apoio à tomada de decisão, preservando a integridade da base oficial e garantindo a rastreabilidade das transformações realizadas.

---

# 📑 Sumário

- [Sobre o Projeto](#-sobre-o-projeto)
- [Objetivos](#-objetivos)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Arquitetura do Projeto](#-arquitetura-do-projeto)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Jornada do Laboratório](#-jornada-do-laboratório)
- [Regras de Negócio](#-regras-de-negócio)
- [Indicadores de Desempenho](#-indicadores-de-desempenho)
- [Simulações What-If](#-simulações-what-if)
- [Aplicação CLI](#-aplicação-cli)
- [Studio Web](#-studio-web)
- [Auditoria e Rastreabilidade](#-auditoria-e-rastreabilidade)
- [Instalação e Execução](#-instalação-e-execução)
- [Testes e Validação](#-testes-e-validação)
- [Principais Aprendizados](#-principais-aprendizados)
- [Roadmap](#-roadmap)
- [Competências Desenvolvidas](#-competências-desenvolvidas)
- [Considerações Finais](#-considerações-finais)
- [Licença](#-licença)

---

# 🎯 Sobre o Projeto

O E-commerce Analytics Studio é um projeto de análise e engenharia de dados aplicado ao contexto de comércio eletrônico.

A solução contempla desde a ingestão de dados brutos até a geração de indicadores operacionais, relatórios gerenciais e simulações de cenários hipotéticos.

O projeto foi estruturado para explorar não apenas as funcionalidades da biblioteca Pandas, mas também boas práticas de desenvolvimento de software e governança de dados.

## Principais funcionalidades

- Ingestão e auditoria de dados.
- Identificação e tratamento de duplicidades.
- Padronização de tipos de dados.
- Tratamento de valores ausentes.
- Conversão de preços em formatos brasileiros e americanos.
- Identificação de valores discrepantes (outliers).
- Cálculo de indicadores de desempenho (KPIs).
- Análise de produtos por quantidade e receita.
- Análise de status dos pedidos.
- Simulações de preço e quantidade.
- Comparação entre cenários.
- Exportação de arquivos CSV.
- Geração de gráficos e relatórios HTML.
- Manifesto de execução em JSON.
- Interface interativa via terminal.
- Aplicação web para apoio à tomada de decisão.

---

# 🚀 Objetivos

## Objetivo geral

Desenvolver uma solução reutilizável de análise de dados de e-commerce, integrando processamento, auditoria, visualização e simulação de cenários em diferentes interfaces.

## Objetivos específicos

- Aplicar técnicas de análise exploratória de dados (EDA).
- Utilizar Pandas e NumPy no processamento de informações.
- Implementar contratos de tipagem e validação de dados.
- Preservar a integridade dos dados originais.
- Identificar inconsistências e anomalias.
- Desenvolver indicadores comerciais e operacionais.
- Criar simulações sem alterar a base oficial.
- Automatizar tarefas por meio de uma CLI.
- Desenvolver uma interface web interativa.
- Garantir a compatibilidade de exportação com o Excel brasileiro.
- Implementar mecanismos de auditoria e rastreabilidade.

---

# 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Processamento e regras de negócio |
| Pandas | Manipulação e análise de dados |
| NumPy | Computação numérica |
| Jupyter Notebook | Laboratório exploratório |
| Matplotlib | Geração de gráficos |
| HTML5 | Estrutura da aplicação web |
| CSS3 | Estilização da interface |
| JavaScript | Interatividade e simulações |
| Chart.js | Visualização de dados |
| CSV | Persistência e intercâmbio de dados |
| JSON | Manifesto de execução |
| PowerShell | Execução da CLI |
| CMD | Execução alternativa da CLI |
| Git e GitHub | Versionamento e documentação |

---

# 🏗️ Arquitetura do Projeto

O projeto evoluiu de um ambiente exploratório para uma solução com diferentes interfaces de utilização.

A arquitetura foi organizada para separar as responsabilidades de ingestão, tratamento, auditoria, análise e apresentação dos dados.

## Visão conceitual da arquitetura

```mermaid
flowchart TD
    A["CSV - Dados Brutos"] --> B["Ingestão de Dados"]

    B --> C["Auditoria Inicial"]
    C --> D["Deduplicação"]
    D --> E["Tipagem e Normalização"]
    E --> F["Auditoria de Outliers"]

    F --> G["Base Oficial Auditada"]

    G --> H["Cálculo de KPIs"]
    G --> I["Simulações What-If"]

    I --> J["Cópias Isoladas"]
    J --> K["Comparação de Cenários"]

    H --> L["Relatórios e Gráficos"]
    K --> L

    L --> M["Exportação CSV"]
    L --> N["Relatório HTML"]
    L --> O["Manifesto JSON"]

    H --> P["CLI Interativa"]
    K --> P

    H --> Q["Studio Web"]
    K --> Q
```

## Evolução dos artefatos

| Camada | Artefato | Responsabilidade |
|---|---|---|
| Laboratório | `meu_projeto4.ipynb` | Exploração, tratamento, auditoria e análise dos dados |
| Processamento | Funções Python | Normalização, validação e cálculo de indicadores |
| CLI | `cli_ecommerce.py` | Automação e execução interativa |
| Dataset | `vendas_cenario_2.csv` | Base alternativa para validação |
| Studio Web | `index.html` | Visualização e simulação interativa |
| Exportação | CSV, PNG, HTML e JSON | Persistência, apresentação e rastreabilidade |

## Princípios de desenvolvimento

- Separação de responsabilidades.
- Preservação dos dados originais.
- Reutilização de código.
- Validação de dados.
- Tipagem consistente.
- Isolamento de simulações.
- Reprodutibilidade.
- Rastreabilidade.
- Evolução incremental.
- Simplicidade e facilidade de manutenção.

---

# 📂 Estrutura do Projeto

```text
.
├── README.md
├── meu_projeto4.ipynb
├── cli_ecommerce.py
├── vendas_cenario_2.csv
└── index.html
```

## Descrição dos arquivos

| Arquivo | Descrição |
|---|---|
| `README.md` | Documentação principal do projeto |
| `meu_projeto4.ipynb` | Laboratório completo de análise exploratória |
| `cli_ecommerce.py` | Interface de linha de comando |
| `vendas_cenario_2.csv` | Dataset secundário para testes |
| `index.html` | Studio web interativo |

## Arquivos gerados durante a execução

Dependendo do fluxo executado, o projeto poderá gerar:

- Bases tratadas em CSV.
- Resumos de indicadores.
- Resultados de simulações.
- Gráficos em PNG.
- Relatórios consolidados em HTML.
- Manifesto de execução em JSON.

```text
manifesto_execucao.json
```

---

# 🔬 Jornada do Laboratório

O laboratório foi organizado em seis fases evolutivas.

## Fase 1 — Ingestão, Deduplicação e Tipagem Anulável

A primeira fase é responsável pela preparação e auditoria inicial dos dados.

### Ingestão

Antes de qualquer transformação, o estado bruto da base é preservado para permitir a identificação de problemas e a comparação entre os dados originais e os dados tratados.

### Auditoria inicial

- Identificação de registros duplicados.
- Identificação de valores ausentes.
- Identificação de erros de cadastro.
- Verificação da estrutura do dataset.
- Validação da chave de negócio.

### Deduplicação

A remoção de duplicidades considera a chave de negócio:

```python
pedido_id
```

A base original permanece preservada.

### Tipagem de dados

Utilização de tipos compatíveis com valores ausentes no Pandas.

| Tipo | Finalidade |
|---|---|
| `Int64` | Números inteiros anuláveis |
| `Float64` | Números decimais anuláveis |
| `string` | Dados textuais |
| `datetime64` | Datas e horários |

Exemplo de conversão:

```python
df["quantidade"] = pd.to_numeric(
    df["quantidade"],
    errors="coerce"
).astype("Int64")
```

O objetivo é evitar coerções silenciosas e tornar explícitos os valores ausentes por meio de `<NA>`.

---

## Fase 2 — Parser de Preços Mistos

### Função: `parse_preco_br_e_us`

Esta fase é responsável pela padronização de valores monetários provenientes de diferentes convenções de formatação.

### Formatos considerados

| Valor de entrada | Valor numérico esperado |
|---|---:|
| `1.299,90` | 1299.90 |
| `1,299.90` | 1299.90 |
| `1299,90` | 1299.90 |
| `1299.90` | 1299.90 |
| `99,90` | 99.90 |
| `99.90` | 99.90 |

### Separação de responsabilidades

O tratamento dos preços segue dois processos distintos:

1. Parsing e normalização.
2. Arredondamento e apresentação.

O arredondamento não deve ocorrer prematuramente durante a limpeza dos dados.

Ele deve ser aplicado apenas quando necessário para:

- Apresentação de KPIs.
- Relatórios gerenciais.
- Exportação de resultados.

> Formatos monetários ambíguos devem ser tratados conforme uma convenção definida, evitando interpretações silenciosas.

---

## Fase 3 — Auditoria de Outliers e KPIs Operacionais

Nesta fase, o laboratório identifica inconsistências capazes de distorcer os resultados comerciais.

### Classificação dos registros

- Registros válidos.
- Registros sem preço.
- Registros com outliers.
- Registros pendentes.
- Registros entregues.
- Registros cancelados.

### Indicadores de receita

| Indicador | Descrição |
|---|---|
| Receita bruta tipada | Receita calculada após a normalização dos dados |
| Receita oficial | Receita da base auditada, sem o outlier identificado |
| Receita entregue | Receita associada aos pedidos entregues |
| Receita pendente | Receita associada aos pedidos pendentes |
| Inflação artificial | Distorção provocada pelo valor discrepante |

### Análise de produtos

O projeto realiza o cruzamento entre:

- `top5_quantidade`: produtos com maior giro.
- `top5_receita`: produtos com maior geração de receita.

Essa comparação permite identificar produtos que apresentam grande volume de vendas, mas que não necessariamente representam a maior participação financeira.

### Análise de status

Distribuição percentual dos pedidos por situação:

- Entregue.
- Pendente.
- Cancelado.

---

## Fase 4 — Simulações What-If

As simulações What-If permitem avaliar cenários hipotéticos sem modificar a base oficial auditada.

### Ajustes simulados

- Alteração de preços.
- Alteração de quantidades.
- Correção de erros de digitação.
- Comparação entre cenários.
- Avaliação do impacto na receita.

### Isolamento das simulações

```mermaid
flowchart LR
    A["Base Oficial Auditada"] --> B["Cópia do Dataset"]
    B --> C["Alterações Hipotéticas"]
    C --> D["Cenário Simulado"]

    A --> E["Receita Oficial"]
    D --> F["Receita Simulada"]

    E --> G["Comparação"]
    F --> G

    G --> H["Delta de Receita"]
```

### Cálculo do delta

$$
\Delta = Receita_{simulada} - Receita_{oficial}
$$

### Variação percentual

$$
\Delta \% =
\frac{Receita_{simulada} - Receita_{oficial}}
{Receita_{oficial}} \times 100
$$

Quando a receita oficial for zero, a variação percentual deverá receber tratamento específico.

### Interpretação executiva

Uma correção de erro de digitação não representa necessariamente uma queda real de demanda.

A análise deve distinguir:

- Crescimento comercial real.
- Redução comercial real.
- Inflação artificial da receita.
- Correção de inconsistências.
- Impacto de alterações hipotéticas.

---

## Fase 5 — Exportação PT-BR, Round-Trip e Manifesto

Esta fase é responsável pela persistência dos resultados e pela validação dos arquivos exportados.

### Compatibilidade com Excel PT-BR

Os arquivos CSV utilizam as seguintes configurações:

```python
df.to_csv(
    "resultado.csv",
    sep=";",
    decimal=",",
    encoding="utf-8-sig",
    index=False
)
```

### Configurações de exportação

| Parâmetro | Configuração |
|---|---|
| Separador | Ponto e vírgula |
| Separador decimal | Vírgula |
| Codificação | UTF-8 com BOM |
| Índice | Não exportado |
| Compatibilidade | Excel PT-BR |

### Validação Round-Trip

O processo de round-trip consiste em exportar e reimportar os dados para verificar a integridade das informações.

```mermaid
flowchart LR
    A["DataFrame"] --> B["Exportação CSV"]
    B --> C["Reimportação"]
    C --> D["Validação"]
    D --> E["Integridade Confirmada"]
```

### Verificações

- Dimensões do DataFrame.
- Quantidade de registros.
- Quantidade de colunas.
- Unicidade de `pedido_id`.
- Tipos de dados anuláveis.
- Preservação das colunas de cenários.
- Consistência dos valores.

### Artefatos de saída

- Arquivos CSV.
- Gráficos PNG.
- Relatório HTML consolidado.
- Manifesto JSON.

---

## Fase 6 — Evolução para CLI e Studio Web

A última fase transforma o laboratório exploratório em ferramentas de utilização prática.

### CLI

Refatoração do fluxo do notebook para um script Python reutilizável:

```text
cli_ecommerce.py
```

### Studio Web

Desenvolvimento de uma interface interativa para apresentação dos indicadores e simulações:

```text
index.html
```

O objetivo é facilitar a utilização da solução por pessoas que não possuem conhecimento de programação.

---

# ⚙️ Regras de Negócio

## Preservação da base oficial

A base auditada representa a referência oficial para as análises.

Nenhuma simulação deve sobrescrever diretamente os dados oficiais.

## Tratamento de valores ausentes

Valores ausentes devem ser identificados explicitamente.

A ausência de preço não deve ser confundida com um produto de preço zero.

### Classificação de preços

- `Sem preço`: ausência de informação válida.
- `Sim`: registro sinalizado conforme o critério de auditoria aplicado.

A sinalização textual evita ambiguidades relacionadas à avaliação booleana de valores `<NA>`.

## Tratamento de outliers

Valores discrepantes devem ser:

1. Identificados.
2. Sinalizados.
3. Investigados.
4. Separados da base oficial quando necessário.
5. Documentados para auditoria.

Um outlier não representa automaticamente um erro de cadastro.

Sua classificação depende da regra de negócio e da validação do contexto.

## Status dos pedidos

| Status | Tratamento |
|---|---|
| Entregue | Receita associada a pedidos concluídos |
| Pendente | Receita ainda sujeita a confirmação |
| Cancelado | Receita não realizada |

## Separação de responsabilidades

| Base | Finalidade |
|---|---|
| Base bruta | Preservação dos dados originais |
| Base tratada | Dados normalizados e tipados |
| Base oficial | Dados auditados para análise |
| Base simulada | Avaliação de cenários hipotéticos |

---

# 📈 Indicadores de Desempenho

## KPIs operacionais

### Receita

$$
Receita = Quantidade \times Preço
$$

### Receita total

$$
Receita_{total} = \sum_{i=1}^{n} Receita_i
$$

### Quantidade total

$$
Quantidade_{total} = \sum_{i=1}^{n} Quantidade_i
$$

### Ticket médio por pedido

$$
Ticket\ Médio =
\frac{Receita\ Total}{Quantidade\ de\ Pedidos}
$$

### Participação percentual por status

$$
Participação =
\frac{Pedidos\ do\ Status}{Total\ de\ Pedidos}
\times 100
$$

### Variação de receita

$$
Variação =
Receita_{simulada} - Receita_{oficial}
$$

## Resumo dos indicadores

| Indicador | Finalidade |
|---|---|
| Receita bruta | Visão inicial dos valores registrados |
| Receita oficial | Referência após auditoria |
| Receita entregue | Receita dos pedidos concluídos |
| Receita pendente | Receita sujeita a confirmação |
| Receita cancelada | Valor associado a pedidos cancelados |
| Quantidade | Volume comercial |
| Ticket médio | Receita média por pedido |
| Top 5 Quantidade | Produtos com maior giro |
| Top 5 Receita | Produtos com maior geração de receita |
| Delta | Impacto financeiro da simulação |
| Outlier | Identificação de valores discrepantes |

---

# 🧪 Simulações What-If

As simulações permitem responder a perguntas estratégicas sem comprometer os dados oficiais.

## Exemplos de perguntas de negócio

- Qual seria a receita se determinado produto tivesse outro preço?
- Qual seria o impacto de alterar a quantidade vendida?
- Quanto um erro de digitação inflou a receita?
- Qual seria o resultado após a correção de um outlier?
- Quais produtos possuem maior impacto financeiro?
- Qual é a diferença entre o cenário oficial e o cenário simulado?

## Exemplo de simulação

Considere um pedido com os seguintes valores:

| Campo | Valor original | Valor simulado |
|---|---:|---:|
| Pedido | 220 | 220 |
| Quantidade | 1 | 1 |
| Preço | R$ 32.999,00 | R$ 3.299,90 |
| Receita | R$ 32.999,00 | R$ 3.299,90 |

### Impacto da correção

| Indicador | Resultado |
|---|---:|
| Receita original | R$ 32.999,00 |
| Receita simulada | R$ 3.299,90 |
| Delta | -R$ 29.699,10 |

A diferença representa uma possível correção de valor, e não necessariamente uma redução real nas vendas.

> Exemplo ilustrativo de aplicação da regra de negócio.

---

# 💻 Aplicação CLI

**Arquivo:** `cli_ecommerce.py`

A interface de linha de comando permite executar o laboratório diretamente pelo terminal.

A CLI oferece dois modos de utilização:

- Menu interativo.
- Execução direta por subcomandos.

## Menu interativo

```text
========================================
       E-COMMERCE ANALYTICS STUDIO
========================================

[1] Executar laboratório
[2] Carregar novo CSV e simular
[0] Sair

========================================
```

### Opção 1 — Laboratório

- Ingestão dos dados.
- Auditoria inicial.
- Deduplicação.
- Tipagem.
- Tratamento de preços.
- Identificação de outliers.
- Cálculo de KPIs.
- Geração de relatórios.

### Opção 2 — Simulações

- Carregamento de outro dataset.
- Ajuste de preços.
- Ajuste de quantidades.
- Comparação de cenários.
- Exportação dos resultados.

### Opção 0 — Sair

Finaliza a aplicação.

---

# 🌐 Studio Web

**Arquivo:** `index.html`

A aplicação web foi desenvolvida para oferecer uma experiência visual e interativa de análise de dados.

## Funcionalidades

- Dashboard de indicadores.
- Gráficos interativos.
- Visualização de resultados.
- Simulações What-If.
- Comparação de cenários.
- Recomendações por área.
- Exportação de resultados.

## Tecnologias

- HTML5.
- CSS3.
- JavaScript.
- Chart.js.

## Áreas de análise

### Comercial

- Desempenho dos produtos.
- Volume de vendas.
- Produtos de maior giro.

### Financeiro

- Receita oficial.
- Receita simulada.
- Impacto financeiro.
- Distorções causadas por inconsistências.

### Operacional

- Distribuição de pedidos.
- Pedidos pendentes.
- Pedidos entregues.
- Pedidos cancelados.

### Governança de Dados

- Qualidade dos dados.
- Duplicidades.
- Valores ausentes.
- Outliers.
- Rastreabilidade.

## Capturas de tela

Seção reservada para futuras imagens demonstrativas.

- Dashboard principal.
- Gráficos de receita.
- Análise de produtos.
- Distribuição de status.
- Simulações What-If.
- Comparação de cenários.
- Exportação de resultados.

---

# 🔍 Auditoria e Rastreabilidade

Um dos principais diferenciais do projeto é a preocupação com a integridade e a rastreabilidade das informações.

## Fluxo de auditoria

```mermaid
flowchart TD
    A["Dados Originais"] --> B["Auditoria Inicial"]
    B --> C["Identificação de Problemas"]
    C --> D["Tratamento"]
    D --> E["Base Oficial"]

    E --> F["Simulações Isoladas"]
    F --> G["Comparação de Resultados"]

    E --> H["Manifesto de Execução"]
    G --> H

    H --> I["Rastreabilidade"]
```

## Manifesto de execução

**Arquivo:** `manifesto_execucao.json`

O manifesto representa a trilha de auditoria da execução do laboratório.

Uma estrutura conceitual para esse arquivo pode contemplar:

```json
{
    "projeto": "E-commerce Analytics Studio",
    "arquivo_origem": "vendas_cenario_2.csv",
    "auditoria": {
        "duplicatas_identificadas": 1,
        "outliers_identificados": 1
    },
    "simulacoes": {
        "precos_alterados": 1,
        "quantidades_alteradas": 1
    },
    "exportacao": {
        "separador": ";",
        "decimal": ",",
        "encoding": "utf-8-sig"
    }
}
```

*Exemplo ilustrativo da estrutura do manifesto.*

## Benefícios da auditoria

- Preservação da base original.
- Identificação das transformações.
- Rastreabilidade das simulações.
- Reprodutibilidade dos resultados.
- Redução de inconsistências.
- Transparência nas análises.
- Apoio à validação dos dados no ERP.

---

# 📦 Instalação e Execução

## Pré-requisitos

- Python 3.
- Pandas.
- NumPy.
- Matplotlib.
- Jupyter Notebook ou JupyterLab.
- Navegador web moderno.
- Git (opcional).

## 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

## 2. Acessar o diretório

```bash
cd nome-do-repositorio
```

## 3. Criar um ambiente virtual

```powershell
python -m venv .venv
```

## 4. Ativar o ambiente virtual

### PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### CMD

```cmd
.venv\Scripts\activate.bat
```

## 5. Instalar as dependências

```powershell
pip install pandas numpy matplotlib jupyterlab
```

## 6. Executar o laboratório Jupyter

```powershell
jupyter lab
```

Abrir o arquivo:

```text
meu_projeto4.ipynb
```

---

# ▶️ Comandos da CLI

## Menu interativo

```bash
python cli_ecommerce.py
```

## Executar o laboratório diretamente

```bash
python cli_ecommerce.py lab
```

## Executar uma simulação

```bash
python cli_ecommerce.py simular --arquivo vendas_cenario_2.csv --preco 220:3299.90 --qtd 211:2
```

### Explicação dos parâmetros

| Parâmetro | Descrição |
|---|---|
| `simular` | Executa uma simulação |
| `--arquivo` | Define o dataset de entrada |
| `--preco` | Define a alteração de preço |
| `--qtd` | Define a alteração de quantidade |
| `220:3299.90` | Altera o preço do pedido 220 |
| `211:2` | Altera a quantidade do pedido 211 |

## Consultar a ajuda

```bash
python cli_ecommerce.py --help
```

```bash
python cli_ecommerce.py simular --help
```

## Executar o Studio Web

Abra diretamente o arquivo:

```text
index.html
```

Não é necessário configurar um servidor backend para abrir a interface.

Caso o Chart.js seja carregado por CDN, será necessária conexão com a internet para os gráficos. Para funcionamento totalmente offline, a biblioteca deverá estar disponível localmente.

---

# 🧪 Testes e Validação

Os cenários abaixo são recomendados para validar o comportamento da solução.

## Cenário 1 — Dados duplicados

**Objetivo:** validar a deduplicação pela chave de negócio.

### Resultado esperado

- Identificação dos registros duplicados.
- Preservação da base original.
- Unicidade de `pedido_id` na base tratada.

---

## Cenário 2 — Preços mistos

**Objetivo:** validar o parser de preços.

| Entrada | Resultado esperado |
|---|---:|
| `1.299,90` | 1299.90 |
| `1,299.90` | 1299.90 |
| `99,90` | 99.90 |
| `99.90` | 99.90 |

---

## Cenário 3 — Valores ausentes

**Objetivo:** validar a tipagem anulável.

### Resultado esperado

- Identificação dos valores ausentes.
- Preservação de `<NA>` quando aplicável.
- Sinalização de registros sem preço.
- Ausência de coerções silenciosas indevidas.

---

## Cenário 4 — Outlier

**Objetivo:** identificar valores discrepantes.

### Resultado esperado

- Sinalização do registro.
- Avaliação do impacto na receita.
- Separação da base oficial conforme a regra de auditoria.
- Preservação do dado bruto.

---

## Cenário 5 — Simulação isolada

**Objetivo:** validar a independência entre os cenários.

### Resultado esperado

- Alterações realizadas somente na cópia.
- Base oficial preservada.
- Cálculo do delta.
- Comparação dos resultados.

---

## Cenário 6 — Exportação PT-BR

**Objetivo:** validar a compatibilidade com Excel.

### Resultado esperado

- Separador `;`.
- Separador decimal `,`.
- Codificação UTF-8 com BOM.
- Preservação de acentos.

---

## Cenário 7 — Round-Trip

**Objetivo:** validar a integridade após exportação e reimportação.

### Resultado esperado

- Mesma quantidade de registros.
- Mesma quantidade de colunas esperadas.
- Unicidade da chave de negócio.
- Tipos restaurados conforme o contrato de dados.
- Preservação dos valores dos cenários.

---

## Cenário 8 — Comparação entre interfaces

**Objetivo:** verificar a consistência entre notebook, CLI e Studio Web.

### Resultado esperado

- Mesmas regras de negócio.
- Mesmos critérios de cálculo.
- Mesmos resultados para entradas equivalentes.
- Formatação consistente dos indicadores.

---

# 🧠 Principais Aprendizados

## 1. A base oficial é sagrada

As simulações nunca devem sobrescrever o dataset auditado antes da confirmação das alterações no sistema de origem.

## 2. Nulos exigem contrato

A utilização explícita de tipos anuláveis protege a validação do esquema e reduz o risco de resultados enganosos.

## 3. A ordem de tratamento importa

A normalização de separadores e tipos deve ocorrer antes do cálculo de receita.

## 4. Arredondamento não é limpeza

O arredondamento deve ser aplicado na apresentação dos resultados, evitando perda prematura de precisão.

## 5. Outliers exigem investigação

Valores discrepantes podem representar erros de cadastro ou situações comerciais legítimas.

## 6. Simulações precisam ser isoladas

A análise de cenários hipotéticos não deve comprometer os dados oficiais.

## 7. Reprodutibilidade vence improviso

CLI, manifesto JSON e testes de round-trip transformam um experimento em uma ferramenta compartilhável.

## 8. Engenharia de dados vai além dos cálculos

A qualidade de uma análise depende também da ingestão, validação, transformação, persistência e rastreabilidade das informações.

---

# 🗺️ Roadmap

## Etapa 1 — Laboratório de Dados

- [x] Ingestão de dados.
- [x] Auditoria inicial.
- [x] Identificação de duplicidades.
- [x] Deduplicação.
- [x] Tipagem anulável.
- [x] Tratamento de valores ausentes.
- [x] Normalização de preços.

## Etapa 2 — Análise de Dados

- [x] Cálculo de KPIs.
- [x] Identificação de outliers.
- [x] Análise de receita.
- [x] Análise de quantidade.
- [x] Ranking de produtos.
- [x] Distribuição por status.
- [x] Geração de gráficos.

## Etapa 3 — Simulações

- [x] Simulações What-If.
- [x] Ajustes de preço.
- [x] Ajustes de quantidade.
- [x] Isolamento de cenários.
- [x] Comparação de resultados.
- [x] Cálculo de delta.

## Etapa 4 — Engenharia de Ferramentas

- [x] CLI interativa.
- [x] Subcomandos.
- [x] Studio Web.
- [x] Gráficos interativos.
- [x] Exportação CSV PT-BR.
- [x] Validação Round-Trip.
- [x] Manifesto JSON.
- [x] Relatório HTML.

## Etapa 5 — Evolução Futura

- [ ] Implementar testes automatizados com Pytest.
- [ ] Criar arquivo `requirements.txt`.
- [ ] Separar funções em módulos Python.
- [ ] Implementar análise temporal de vendas.
- [ ] Implementar comparação mês a mês.
- [ ] Implementar análise por safra.
- [ ] Implementar análise de sazonalidade.
- [ ] Implementar indicadores de margem.
- [ ] Integrar banco de dados relacional.
- [ ] Desenvolver integração com Power BI.
- [ ] Adicionar capturas de tela ao README.
- [ ] Documentar as funções e contratos de dados.
- [ ] Implementar integração contínua com GitHub Actions.

---

# 🎓 Competências Desenvolvidas

## Análise de Dados

- Análise exploratória de dados (EDA).
- Manipulação de DataFrames.
- Tratamento de valores ausentes.
- Deduplicação.
- Normalização de dados.
- Tipagem anulável.
- Identificação de outliers.
- Agregações e agrupamentos.
- Análise de indicadores.
- Visualização de dados.

## Engenharia de Dados

- Ingestão de dados.
- Transformação e limpeza.
- Validação de esquemas.
- Contratos de dados.
- Governança de dados.
- Auditoria.
- Rastreabilidade.
- Exportação e reimportação.
- Validação Round-Trip.

## Engenharia de Software

- Programação Python.
- Modularização.
- Separação de responsabilidades.
- Reutilização de funções.
- Desenvolvimento de CLI.
- Tratamento de exceções.
- Validação de entradas.
- Desenvolvimento incremental.
- Versionamento de código.

## Desenvolvimento Web

- HTML5.
- CSS3.
- JavaScript.
- Chart.js.
- Interfaces interativas.
- Visualização de indicadores.
- Simulação de cenários.
- Exportação de dados.

## Inteligência de Negócios

- Análise comercial.
- Indicadores de desempenho.
- Análise de receita.
- Análise de produtos.
- Avaliação de cenários.
- Apoio à tomada de decisão.
- Interpretação executiva de resultados.

---

# 📌 Considerações Finais

O E-commerce Analytics Studio demonstra a evolução de um laboratório de análise exploratória para uma solução estruturada de processamento, auditoria e visualização de dados.

O projeto evidencia que a análise de dados não se limita à geração de gráficos e indicadores.

É necessário garantir a qualidade das informações, preservar os dados originais, documentar as transformações e estabelecer regras de negócio consistentes.

A integração entre Pandas, CLI e interface web permite que o mesmo contexto de análise seja utilizado tanto por profissionais técnicos quanto por usuários voltados à gestão e à tomada de decisão.

O projeto foi concebido para evoluir gradualmente, mantendo a simplicidade, a rastreabilidade e a separação de responsabilidades.

---

# 🤝 Contribuições

Sugestões e melhorias são bem-vindas.

1. Faça um Fork do projeto.
2. Crie uma branch para sua melhoria.
3. Realize as alterações.
4. Faça um commit.
5. Envie um Pull Request.

---

# 📄 Licença

A licença do projeto será definida em uma próxima atualização.

---

<div align="center">

## 📊 E-commerce Analytics Studio

**Python • Pandas • NumPy • EDA • Data Analytics • Business Intelligence**

**CLI • What-If • Auditoria • Governança de Dados**

Projeto desenvolvido para aprendizagem, experimentação e evolução profissional.

**Pra cima e avante! 🚀**

</div>
