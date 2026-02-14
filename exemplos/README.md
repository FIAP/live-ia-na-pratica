# Exemplos de Introdução ao LangChain

Exemplos simples para conhecer os conceitos básicos do LangChain.

**Local:** `/Users/thiagoadriano/fiap/live-24/exemplos`

**Estrutura:**
```
/Users/thiagoadriano/fiap/live-24/
├── exemplos/                 ← você está aqui
│   ├── 01_basico_llm.py
│   ├── 02_prompt_template.py
│   ├── 03_chain_simples.py
│   ├── 04_tool_simples.py
│   ├── 05_streaming.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
└── projeto_1/
    └── projeto-rag-cpa/       ← venv alternativo (se preferir)
```

---

## Passo 1: Pré-requisitos

- **Python 3.10+**
- **Ollama** instalado e rodando (modelos: `llama3.2`)
  - Ou **chave da OpenAI** configurada no `.env`

---

## Passo 2: Criar e ativar o venv (dentro de exemplos)

```bash
cd /Users/thiagoadriano/fiap/live-24/exemplos
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**
```bash
cd C:\Users\...\live-24\exemplos
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

---

## Passo 3: Configurar API (opcional)

Para usar OpenAI em vez de Ollama:

```bash
cp .env.example .env
# Edite .env e adicione: OPENAI_API_KEY=sk-...
```

---

## Passo 4: Executar os exemplos

Com o venv ativado e dentro de `exemplos/`:

```bash
cd /Users/thiagoadriano/fiap/live-24/exemplos
source venv/bin/activate

python 01_basico_llm.py
python 02_prompt_template.py
python 03_chain_simples.py
python 04_tool_simples.py
python 05_streaming.py
```

---

## Resumo dos exemplos

| # | Arquivo | Conceito |
|---|---------|----------|
| 1 | `01_basico_llm.py` | Chamada simples ao modelo com `invoke()` |
| 2 | `02_prompt_template.py` | `ChatPromptTemplate` com variáveis |
| 3 | `03_chain_simples.py` | Chain: prompt → LLM → `StrOutputParser` |
| 4 | `04_tool_simples.py` | Definição de ferramentas com `@tool` (sem LLM) |
| 5 | `05_streaming.py` | Resposta em tempo real com `stream()` |

---

## Modelos utilizados

- **OpenAI:** `gpt-4o-mini` (se `OPENAI_API_KEY` estiver definida)
- **Ollama:** `llama3.2` (fallback automático)
