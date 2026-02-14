"""
Exemplo 2 - Prompt Template
Reutilizar prompts com variáveis.
"""
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def obter_llm():
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    from langchain_community.chat_models import ChatOllama
    return ChatOllama(model="llama3.2", temperature=0)


if __name__ == "__main__":
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um consultor de investimentos. Responda de forma objetiva."),
        ("human", "Explique em 2 frases o que é {produto}."),
    ])

    llm = obter_llm()
    chain = prompt | llm

    resposta = chain.invoke({"produto": "Tesouro Direto"})
    print(resposta.content)
