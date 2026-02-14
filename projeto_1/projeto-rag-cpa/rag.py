#!/usr/bin/env python3
"""
Sistema RAG (Retrieval-Augmented Generation) - Projeto RAG CPA
Consultar documentos sobre investimentos em linguagem natural.
"""

import os
import argparse
import re
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
try:
    from langchain_ollama import OllamaEmbeddings, ChatOllama
except ImportError:
    from langchain_community.embeddings import OllamaEmbeddings
    from langchain_community.chat_models import ChatOllama
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document

# Carregar variáveis de ambiente
load_dotenv()

# Configurações
DOCS_PATH = Path(__file__).parent / "docs"
CHROMA_PATH = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "investimentos-cpa"

SYSTEM_PROMPT = """Você é um assistente especializado em Investimentos.
Responda apenas com base no contexto fornecido.
Se não souber, diga que não tem essa informação."""

# Normalização de termos para melhorar retrieval (pergunta pode vir diferente do texto)
TERMOS_NORMALIZADOS = [
    (r"\bCPA\s*10\b", "CPA-10"),
    (r"\bCPA10\b", "CPA-10"),
]


def _normalizar_consulta(pergunta: str) -> str:
    """Expande variações de termos na pergunta para melhorar a busca vetorial."""
    resultado = pergunta
    for padrao, substituicao in TERMOS_NORMALIZADOS:
        resultado = re.sub(padrao, substituicao, resultado, flags=re.IGNORECASE)
    return resultado


def carregar_documentos() -> list[Document]:
    """Carrega todos os documentos PDF da pasta docs."""
    documentos = []
    
    if not DOCS_PATH.exists():
        raise FileNotFoundError(f"Pasta de documentos não encontrada: {DOCS_PATH}")
    
    for arquivo in DOCS_PATH.rglob("*.pdf"):
        loader = PyPDFLoader(str(arquivo))
        docs = loader.load()
        for doc in docs:
            doc.metadata["source"] = str(arquivo.name)
        documentos.extend(docs)
    
    if not documentos:
        raise ValueError(f"Nenhum PDF encontrado em {DOCS_PATH}")
    
    print(f"Carregados {len(documentos)} páginas de {len(set(d.metadata.get('source', '') for d in documentos))} documento(s)")
    return documentos


def _get_embeddings():
    """Retorna embeddings OpenAI ou Ollama conforme configuração."""
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        return OpenAIEmbeddings(model="text-embedding-3-small")
    return OllamaEmbeddings(model="nomic-embed-text")


def _get_llm():
    """Retorna LLM OpenAI ou Ollama conforme configuração."""
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    return ChatOllama(model="llama3.2", temperature=0)


def criar_indice(documentos: list[Document], rebuild: bool = False) -> Chroma:
    """Cria ou carrega o índice vetorial no ChromaDB."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_documents(documentos)
    
    embeddings = _get_embeddings()
    
    if rebuild and CHROMA_PATH.exists():
        import shutil
        shutil.rmtree(CHROMA_PATH)
        print("Índice anterior removido.")
    
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_PATH),
        collection_name=COLLECTION_NAME,
    )
    
    print(f"Índice criado com {len(chunks)} chunks.")
    return vectorstore


def carregar_vectorstore() -> Chroma:
    """Carrega o vectorstore existente."""
    if not CHROMA_PATH.exists():
        raise FileNotFoundError(
            f"Índice não encontrado. Execute com --rebuild primeiro: {CHROMA_PATH}"
        )
    
    embeddings = _get_embeddings()
    return Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME,
    )


def _tokenizer_pt(text: str) -> list[str]:
    """Tokenizador que trata CPA-10 e CPA 10 como termos equivalentes."""
    return re.findall(r"\w+", text.lower())


def criar_chain(vectorstore: Chroma):
    """Cria a cadeia RAG com retrieval híbrido (vetorial + BM25) e geração."""
    vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 6})

    dados = vectorstore.get(include=["documents", "metadatas"])
    docs_chroma = [
        Document(page_content=doc, metadata=meta or {})
        for doc, meta in zip(dados["documents"], dados["metadatas"] or [{}] * len(dados["documents"]))
    ]
    bm25_retriever = BM25Retriever.from_documents(
        docs_chroma,
        preprocess_func=_tokenizer_pt,
        k=4,
    )
    retriever = EnsembleRetriever(
        retrievers=[vector_retriever, bm25_retriever],
        weights=[0.5, 0.5],
    )

    llm = _get_llm()

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", """Contexto:
{context}

Pergunta: {question}

Responda com base apenas no contexto acima:"""),
    ])

    def format_docs(docs):
        return "\n\n".join(d.page_content for d in docs)

    def buscar_contexto(pergunta: str):
        pergunta_normalizada = _normalizar_consulta(pergunta)
        docs = retriever.invoke(pergunta_normalizada)
        return format_docs(docs)
    
    chain = (
        {"context": buscar_contexto, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain


def main():
    parser = argparse.ArgumentParser(description="RAG - Sistema de consulta a documentos")
    parser.add_argument("--rebuild", action="store_true", help="Reindexar documentos no banco vetorial")
    parser.add_argument("pergunta", nargs="*", help="Pergunta em linguagem natural")
    args = parser.parse_args()
    
    rebuild = args.rebuild
    pergunta = " ".join(args.pergunta) if args.pergunta else None
    
    if rebuild:
        documentos = carregar_documentos()
        vectorstore = criar_indice(documentos, rebuild=True)
    else:
        vectorstore = carregar_vectorstore()
    
    if pergunta:
        chain = criar_chain(vectorstore)
        print("\nResposta:")
        print(chain.invoke(pergunta))
    else:
        chain = criar_chain(vectorstore)
        print("\nSistema RAG pronto. Digite suas perguntas (ou 'sair' para encerrar):\n")
        while True:
            try:
                pergunta = input("Você: ").strip()
                if not pergunta or pergunta.lower() in ("sair", "exit", "quit"):
                    break
                resposta = chain.invoke(pergunta)
                print(f"\nAssistente: {resposta}\n")
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Erro: {e}\n")


if __name__ == "__main__":
    main()
