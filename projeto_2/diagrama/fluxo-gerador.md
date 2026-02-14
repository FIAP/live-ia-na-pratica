# Fluxo do Gerador JSON → Markdown

## Fluxo 1: Direto

```
   documento.json
          │
          ▼
   ┌──────────────────┐
   │  carregar_json()  │  Valida e carrega
   └──────┬───────────┘
          │
          ▼
   ┌──────────────────────┐
   │ json_para_markdown()  │  Converte estrutura
   └──────┬───────────────┘
          │
          ▼
   documento.md (saída)
```

## Fluxo 2: Com correção ortográfica

```
   documento.json
          │
          ▼
   ┌──────────────────┐
   │  carregar_json()  │
   └──────┬───────────┘
          │
          ▼
   ┌──────────────────────┐
   │ json_para_markdown()  │
   └──────┬───────────────┘
          │
          ▼
   ┌─────────────────────┐
   │ corrigir_ortografia()│  LLM (OpenAI/Ollama)
   └──────┬──────────────┘
          │
          ▼
   documento.md (saída corrigida)
```

## Estrutura JSON esperada

```json
{
  "titulo": "Título do documento",
  "autor": "Nome",
  "data": "YYYY-MM-DD",
  "versao": "1.0",
  "resumo": "Texto opcional",
  "secoes": [
    {
      "titulo": "Título da seção",
      "conteudo": "Texto da seção"
    }
  ]
}
```
