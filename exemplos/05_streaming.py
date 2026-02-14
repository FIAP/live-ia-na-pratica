"""
Exemplo 5 - Streaming
Resposta impressa em tempo real, token a token.
"""
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


def obter_llm():
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    from langchain_community.chat_models import ChatOllama
    return ChatOllama(model="llama3.2", temperature=0)


if __name__ == "__main__":
    prompt = ChatPromptTemplate.from_messages([
        ("human", "Explique em 2 frases o que é diversificação de investimentos."),
    ])

    chain = prompt | obter_llm() | StrOutputParser()

    print("Resposta (streaming):\n")
    for chunk in chain.stream({}):
        print(chunk, end="", flush=True)
    print()
