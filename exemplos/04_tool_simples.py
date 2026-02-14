"""
Exemplo 4 - Tool (ferramenta)
Define uma função que o LLM pode chamar para obter dados externos.
"""
from langchain_core.tools import tool


@tool
def taxa_selic_atual() -> str:
    """Retorna a taxa Selic atual. Use quando perguntarem sobre juros ou Selic."""
    return "A taxa Selic está em 10,50% ao ano (dados ilustrativos)."


@tool
def calcular_juros_simples(principal: float, taxa: float, meses: int) -> str:
    """Calcula juros simples. principal=valor, taxa=anual em %, meses=prazo."""
    juros = principal * (taxa / 100) * (meses / 12)
    return f"Juros: R$ {juros:.2f}. Total: R$ {principal + juros:.2f}"


if __name__ == "__main__":
    # Invocação direta - em um agente, o LLM decidiria quando chamar
    print(taxa_selic_atual.invoke({}))
    print(calcular_juros_simples.invoke({"principal": 1000, "taxa": 10, "meses": 12}))
