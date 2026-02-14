# Fluxo de Dados - Sistema RAG CPA

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           FASE 1: INDEXAÇÃO (--rebuild)                       │
└─────────────────────────────────────────────────────────────────────────────┘

   projeto_1/docs/*.pdf
          │
          ▼
   ┌──────────────┐
   │ PyPDFLoader  │  Carrega páginas dos PDFs
   └──────┬───────┘
          │
          ▼
   ┌──────────────────────────┐
   │ RecursiveCharacterSplitter│  Divide em chunks (1000 chars, overlap 200)
   └──────┬───────────────────┘
          │
          ▼
   ┌──────────────────┐
   │ OpenAI Embeddings │  Gera vetores text-embedding-3-small
   └──────┬───────────┘
          │
          ▼
   ┌──────────────────┐
   │    ChromaDB       │  Armazena vetores em chroma_db/
   └──────────────────┘


┌─────────────────────────────────────────────────────────────────────────────┐
│                      FASE 2: CONSULTA (pergunta)                             │
└─────────────────────────────────────────────────────────────────────────────┘

   Pergunta do usuário
          │
          ▼
   ┌──────────────────┐
   │ OpenAI Embeddings │  Vetoriza a pergunta
   └──────┬───────────┘
          │
          ▼
   ┌──────────────────┐
   │    ChromaDB       │  Busca chunks similares (k=4)
   └──────┬───────────┘
          │
          ▼
   ┌──────────────────────────────────────────┐
   │ Contexto (chunks relevantes) + Pergunta   │
   └──────┬──────────────────────────────────┘
          │
          ▼
   ┌──────────────────┐
   │   GPT-4o-mini    │  Gera resposta com base apenas no contexto
   └──────┬───────────┘
          │
          ▼
   Resposta ao usuário
```
