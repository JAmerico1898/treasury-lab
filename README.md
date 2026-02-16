# 🏛️ Laboratório de Operações de Tesouraria

**MBA em Bancos e Instituições Financeiras — FGV**

Aplicativo interativo em Streamlit para ensino de operações de tesouraria em instituições financeiras. Quatro módulos progressivos cobrem desde operações fundamentais de captação e aplicação até gestão de carteiras com imunização e stress test.

---

## Visão Geral

O Laboratório de Tesouraria é uma plataforma educacional que combina simuladores interativos, visualizações em tempo real e exercícios guiados para desenvolver competências práticas em gestão de tesouraria bancária.

**Público-alvo:** alunos de MBA com experiência em instituições financeiras (média e alta gerência).

**Filosofia pedagógica:** intuição gerencial primeiro, formalização depois. Cada módulo abre com uma pergunta gerencial e fecha com um exercício integrador que simula decisões reais.

### Estrutura

```
Módulo 1 → Módulo 2 → Módulo 3 → Módulo 4
Operações    Curva de    Precificação   Gestão de
Fundamentais  Juros       de Ativos     Carregamento
```

Cada módulo pode ser executado de forma independente (`streamlit run module_0X_....py`) ou acessado via hub central (`streamlit run tesouraria_lab.py`).

---

## Módulos

### Módulo 1 — Operações Fundamentais de Tesouraria

Captação, aplicação, gestão de caixa e fluxo de recursos.

- Simulador CDI/SELIC com capitalização contínua e discreta
- Operações compromissadas e reservas bancárias
- Fluxo de caixa da tesouraria com visualização interativa
- Impacto regulatório (compulsório, limites operacionais)
- Exercício integrador: gestão do caixa por um dia

### Módulo 2 — Estrutura a Termo da Taxa de Juros (ETTJ)

Construção, interpolação e cenários da curva de juros brasileira.

- Interpolação flat-forward com convenção DU/252
- Bootstrap da curva spot a partir de DI futuro
- Curvas forward implícitas e expectativas de mercado
- Decomposição: expectativa + prêmio de risco + convexidade
- Simulador de cenários (paralelo, empinamento, achatamento, butterfly)
- Exercício integrador: análise completa da ETTJ

### Módulo 3 — Precificação de Ativos de Renda Fixa

Precificadores completos para títulos públicos, bancários e corporativos.

- **Títulos públicos:** LTN, NTN-F, LFT, NTN-B com truncamento ANBIMA (6 casas)
- **Títulos bancários:** CDB pós/pré, LCI/LCA (equivalência fiscal), LF/DPGE
- **Crédito privado:** debêntures CDI+ e IPCA+, CRI/CRA, notas promissórias
- Dashboard comparativo e decomposição de spread (waterfall)
- Exercício integrador: relative value e alocação de carteira

### Módulo 4 — Gestão de Carregamento de Ativos

Estratégias de investimento, risco de taxa, duration/convexidade e imunização.

- **Estratégias:** bullet, barbell, ladder, riding the yield curve
- **Risco de taxa:** DV01, Key Rate Duration, VaR paramétrico, stress test
- **Duration e convexidade:** visualizador interativo (curva real × tangente × parábola), comparação bullet vs. barbell
- **Imunização:** construtor passo a passo, verificação gráfica, duration drift e rebalanceamento
- Exercício integrador: "Gestor por um Dia" (R$ 100M, limites de risco, funding)

---

## Instalação

### Requisitos

- Python 3.10+
- Bibliotecas listadas em `requirements.txt`

### Setup

```bash
# Clonar ou copiar os arquivos para uma pasta
cd Laboratório_Tesouraria

# Instalar dependências
pip install -r requirements.txt

# Executar o hub central
streamlit run tesouraria_lab.py
```

### requirements.txt

```
streamlit>=1.30
plotly>=5.18
pandas>=2.0
numpy>=1.24
bizdays>=1.0
requests>=2.31
```

A biblioteca `bizdays` é usada para o calendário de dias úteis ANBIMA. Se não estiver disponível, o app utiliza um calendário fallback embutido.

---

## Estrutura de Arquivos

```
Laboratório_Tesouraria/
├── tesouraria_lab.py                  # Hub central (409 linhas)
├── module_01_operacoes_tesouraria.py  # Módulo 1 (1.516 linhas)
├── module_02_ettj_brasil.py           # Módulo 2 (1.751 linhas)
├── module_03_pricing.py               # Módulo 3 (1.649 linhas)
├── module_04_carrying.py              # Módulo 4 (1.570 linhas)
├── requirements.txt
├── README.md
├── .streamlit/
│   └── secrets.toml                   # Chaves Pushover (opcional)
└── data/                              # CSVs opcionais
    ├── curvas_di.csv                  # Curva DI (data, prazo_du, taxa)
    ├── titulos_publicos.csv           # Menu de títulos públicos
    ├── cdb_mercado.csv                # CDBs de mercado
    ├── debentures_mercado.csv         # Debêntures
    ├── vna_ntnb.csv                   # VNA da NTN-B
    ├── vna_lft.csv                    # VNA da LFT
    ├── titulos_disponiveis.csv        # Títulos para o Módulo 4
    └── parametros_risco.csv           # Volatilidades para VaR
```

### Dados

Todos os módulos funcionam com dados pré-carregados (embutidos no código). Os CSVs na pasta `data/` são opcionais e permitem usar dados reais. Cada função de carga documenta o formato esperado nos comentários do código-fonte.

---

## Configuração do Pushover (opcional)

A caixa de sugestões envia notificações push via [Pushover](https://pushover.net). Para ativar:

1. Crie uma conta no Pushover e um Application Token
2. Crie o arquivo `.streamlit/secrets.toml`:

```toml
PUSHOVER_APP_TOKEN = "seu_token_aqui"
PUSHOVER_USER_KEY = "sua_chave_aqui"
```

Sem essa configuração, as mensagens são exibidas na interface mas não geram notificação push.

---

## Execução Independente

Cada módulo pode rodar isoladamente para aulas focadas:

```bash
streamlit run module_01_operacoes_tesouraria.py  # Só o Módulo 1
streamlit run module_02_ettj_brasil.py           # Só o Módulo 2
streamlit run module_03_pricing.py               # Só o Módulo 3
streamlit run module_04_carrying.py              # Só o Módulo 4
```

Neste modo, cada módulo exibe sua própria sidebar de navegação interna e chama `st.set_page_config` diretamente. Quando chamado pelo hub, apenas a função `render()` é invocada (sem `set_page_config`, que já foi executado pelo hub).

---

## Paleta de Cores

| Cor | Hex | Uso |
|---|---|---|
| Primária | `#1B3A5C` | Títulos, cabeçalhos |
| Secundária | `#2E75B6` | Curva spot, referências |
| Accent | `#C55A11` | Alertas, destaques |
| Fundo claro | `#EAF3F8` | Caixas explicativas |
| Positivo | `#2E8B57` | Ganhos, dentro do limite |
| Negativo | `#CC3333` | Perdas, fora do limite |
| Bancário | `#0E7C7B` | Títulos de IFs |
| Inflação | `#8B5CF6` | NTN-B, IPCA |

Estratégias do Módulo 4: Bullet (`#2E75B6`), Barbell (`#C55A11`), Ladder (`#0E7C7B`), Riding (`#8B5CF6`).

---

## Convenções Técnicas

- **Dias úteis:** convenção DU/252 (padrão ANBIMA)
- **Truncamento:** `math.floor(x * 1e6) / 1e6` — 6 casas decimais sem arredondamento, sem notação científica
- **Cupom NTN-F:** semestral, taxa anual equivalente de 10% → cupom semestral de 4,8809%
- **Cupom NTN-B:** semestral, taxa anual equivalente de 6% → cupom semestral de 2,9563%
- **Tabela IR:** 22,5% (até 180d), 20% (181-360d), 17,5% (361-720d), 15% (acima de 720d)
- **Formatação:** separador de milhar com ponto, decimal com vírgula (padrão BR)

---

## Créditos

**Prof. José Américo** — FGV

Desenvolvido para fins educacionais no âmbito do MBA em Bancos e Instituições Financeiras.

---

## Licença

Uso exclusivamente educacional. Todos os direitos reservados.
