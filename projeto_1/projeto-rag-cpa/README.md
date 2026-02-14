# Projeto RAG CPA

Sistema RAG (Retrieval-Augmented Generation) para consultar documentos sobre investimentos em linguagem natural.

## Requisitos

- Python 3.10+
- **OpenAI**: Chave de API (recomendado) **ou**
- **Ollama**: Instalação local com modelos `nomic-embed-text` e `llama3.2`

## Instalação

```bash
cd projeto-rag-cpa
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

## Configuração

1. Copie `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edite `.env` e adicione sua chave da OpenAI (opcional se usar Ollama):
   ```
   OPENAI_API_KEY=sk-...
   ```

   **Ollama** (sem API): Instale Ollama e execute `ollama pull nomic-embed-text` e `ollama pull llama3.2`

## Uso

### Primeira execução (indexar documentos)

```bash
python rag.py --rebuild
```

### Consultar documentos

Modo interativo:
```bash
python rag.py
```

Pergunta direta:
```bash
python rag.py Qual a diferença entre investimento e especulação?
```

### Reindexar (após adicionar/alterar PDFs)

```bash
python rag.py --rebuild
```

## Documentos

Os PDFs devem estar em `../docs` (projeto_1/docs).

## Fluxo de dados

Ver pasta `diagrama/` para o esquema do fluxo.
