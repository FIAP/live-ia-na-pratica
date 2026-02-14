#!/usr/bin/env python3
"""
Gerador de documentação Markdown a partir de JSON.
Dois fluxos: direto e com correção ortográfica.
"""
import argparse
import json
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def carregar_json(caminho: Path) -> dict:
    """Carrega e valida o JSON."""
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def json_para_markdown(dados: dict) -> str:
    """Converte estrutura JSON em documento Markdown."""
    linhas = []

    # Cabeçalho
    linhas.append(f"# {dados.get('titulo', 'Documento')}\n")
    linhas.append(f"**Autor:** {dados.get('autor', '-')}")
    linhas.append(f"**Data:** {dados.get('data', '-')}")
    linhas.append(f"**Versão:** {dados.get('versao', '1.0')}\n")

    # Resumo
    if resumo := dados.get("resumo"):
        linhas.append("## Resumo\n")
        linhas.append(f"{resumo}\n")

    # Seções
    for secao in dados.get("secoes", []):
        titulo = secao.get("titulo", "Seção")
        conteudo = secao.get("conteudo", "")
        linhas.append(f"## {titulo}\n")
        linhas.append(f"{conteudo}\n")

    return "\n".join(linhas)


def corrigir_ortografia(texto: str) -> str:
    """Aplica correção ortográfica e gramatical via LLM."""
    import os

    prompt = """Corrija a ortografia e a gramática do texto abaixo em português brasileiro.
Mantenha a estrutura, formatação Markdown e o significado. Retorne apenas o texto corrigido, sem explicações.

Texto:
"""
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI

        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    else:
        from langchain_community.chat_models import ChatOllama

        llm = ChatOllama(model="llama3.2", temperature=0)

    resposta = llm.invoke(prompt + texto)
    return resposta.content.strip()


def fluxo_direto(json_path: Path, saida_path: Path) -> str:
    """Fluxo 1: JSON → Markdown (conversão direta)."""
    dados = carregar_json(json_path)
    md = json_para_markdown(dados)
    saida_path.write_text(md, encoding="utf-8")
    return md


def fluxo_com_correcao(json_path: Path, saida_path: Path) -> str:
    """Fluxo 2: JSON → Markdown → Correção ortográfica → Markdown final."""
    dados = carregar_json(json_path)
    md = json_para_markdown(dados)
    md_corrigido = corrigir_ortografia(md)
    saida_path.write_text(md_corrigido, encoding="utf-8")
    return md_corrigido


def main():
    parser = argparse.ArgumentParser(description="Gerador de documentação JSON → Markdown")
    parser.add_argument("json", nargs="?", default="exemplos/documento_exemplo.json", help="Arquivo JSON de entrada")
    parser.add_argument("-o", "--saida", default="saida/documento.md", help="Arquivo Markdown de saída")
    parser.add_argument("--corrigir", action="store_true", help="Aplicar correção ortográfica (Fluxo 2)")
    args = parser.parse_args()

    base = Path(__file__).parent
    json_path = base / args.json if not Path(args.json).is_absolute() else Path(args.json)
    saida_path = base / args.saida if not Path(args.saida).is_absolute() else Path(args.saida)

    saida_path.parent.mkdir(parents=True, exist_ok=True)

    if args.corrigir:
        print("Fluxo 2: JSON → Markdown → Correção ortográfica")
        fluxo_com_correcao(json_path, saida_path)
    else:
        print("Fluxo 1: JSON → Markdown (direto)")
        fluxo_direto(json_path, saida_path)

    print(f"Documento gerado: {saida_path}")


if __name__ == "__main__":
    main()
