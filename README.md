# Live 24 - FIAP

Repositório com projetos e exemplos de IA/LLM.

---

## Estrutura geral

```
live-24/
├── exemplos/              # Introdução ao LangChain
├── projeto_1/             # RAG CPA
├── projeto_2/             # Gerador JSON → Markdown
├── artigos/
└── README.md
```

---

## exemplos/

Introdução ao LangChain com 5 exemplos básicos: LLM, prompts, chains, tools e streaming.

**Pré-requisitos:** Python 3.10+, Ollama ou OpenAI

**Como rodar:**

```bash
cd exemplos
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python 01_basico_llm.py
python 02_prompt_template.py
python 03_chain_simples.py
python 04_tool_simples.py
python 05_streaming.py
```

| Arquivo | O que faz |
|---------|-----------|
| `01_basico_llm.py` | Chamada simples ao LLM |
| `02_prompt_template.py` | Prompts com variáveis |
| `03_chain_simples.py` | Chain: prompt + LLM + parser |
| `04_tool_simples.py` | Definição de ferramentas |
| `05_streaming.py` | Resposta em tempo real |

---

## projeto_1/projeto-rag-cpa

Sistema RAG para consultar documentos sobre investimentos em linguagem natural. Usa LangChain, ChromaDB e OpenAI ou Ollama.

**Pré-requisitos:** Python 3.10+, Ollama (nomic-embed-text, llama3.2) ou OpenAI

**Como rodar:**

```bash
cd projeto_1/projeto-rag-cpa
source venv/bin/activate

# Primeira vez: indexar documentos
python rag.py --rebuild

# Consultar
python rag.py "O que é a CPA-10?"
python rag.py                    # modo interativo
```

**Documentos:** PDFs em `projeto_1/projeto-rag-cpa/docs/`

---

## projeto_2/

Gerador de documentação Markdown a partir de JSON, com opção de correção ortográfica via LLM.

**Pré-requisitos:** Python 3.10+, Ollama ou OpenAI

**Como rodar:**

```bash
cd projeto_2
source venv/bin/activate

# Fluxo 1: JSON → Markdown (direto)
python gerador.py exemplos/documento_exemplo.json -o saida/documento.md

# Fluxo 2: JSON → Markdown → correção ortográfica
python gerador.py exemplos/documento_exemplo.json -o saida/documento.md --corrigir
```

**Diagrama:** `projeto_2/diagrama/fluxo-gerador.md`

---

## artigos/

Pasta para links e referências de artigos.

---

## Resumo rápido

| Projeto | Comando principal | O que faz |
|---------|-------------------|-----------|
| **exemplos** | `python 01_basico_llm.py` | Exemplos introdutórios LangChain |
| **projeto_1** | `python rag.py --rebuild` | RAG: consulta documentos em PDF |
| **projeto_2** | `python gerador.py exemplos/...json` | JSON → Markdown (com correção opcional) |
