# Projeto 2 - Gerador JSON → Markdown

Gera documentação em Markdown a partir de um arquivo JSON, com opção de correção ortográfica.

**Local:** `/Users/thiagoadriano/fiap/live-24/projeto_2`

## Estrutura

```
projeto_2/
├── gerador.py           # Script principal
├── exemplos/
│   └── documento_exemplo.json
├── saida/               # Documentos gerados
├── diagrama/
│   └── fluxo-gerador.md
├── requirements.txt
└── .env
```

## Instalação

```bash
cd /Users/thiagoadriano/fiap/live-24/projeto_2
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Uso

### Fluxo 1: Conversão direta (JSON → MD)

```bash
python gerador.py exemplos/documento_exemplo.json -o saida/documento.md
```

### Fluxo 2: Com correção ortográfica

```bash
python gerador.py exemplos/documento_exemplo.json -o saida/documento.md --corrigir
```

## Formato do JSON

```json
{
  "titulo": "Título",
  "autor": "Autor",
  "data": "2024-02-14",
  "versao": "1.0",
  "resumo": "Texto opcional",
  "secoes": [
    {"titulo": "Seção 1", "conteudo": "Texto..."},
    {"titulo": "Seção 2", "conteudo": "Texto..."}
  ]
}
```

## Modelos

- **OpenAI:** `gpt-4o-mini` (se `OPENAI_API_KEY` no .env)
- **Ollama:** `llama3.2` (fallback para correção ortográfica)
