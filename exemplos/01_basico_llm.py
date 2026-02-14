"""
Exemplo 1 - Chamada básica ao LLM
O conceito mais simples: enviar mensagem e receber resposta.
"""
import os
from dotenv import load_dotenv

load_dotenv()

def obter_llm():
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    from langchain_community.chat_models import ChatOllama
    return ChatOllama(model="llama3.2", temperature=0)


if __name__ == "__main__":
    llm = obter_llm()

    resposta = llm.invoke("O que é um investimento em uma frase?")
    print(resposta.content)
