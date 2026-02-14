"""
Exemplo 3 - Chain (cadeia)
Conectar prompt + LLM + parser para obter texto final.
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
        ("human", "Liste 3 tipos de investimento em renda fixa."),
    ])

    chain = prompt | obter_llm() | StrOutputParser()

    texto = chain.invoke({})
    print(texto)
