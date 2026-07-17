"""
ai_sentiment.py
Módulo de Inteligência Artificial simples: análise de sentimento por texto.

Abordagem: análise léxica (baseada em dicionário de palavras), uma técnica
clássica de NLP. Não precisa de internet, chave de API nem modelos pesados —
ideal para estudo e para portfólio, mas o conceito é o mesmo usado em
sistemas reais de análise de sentimento (só que em escala menor).
"""

import re

# Dicionários de palavras associadas a cada sentimento.
# Em um projeto maior, isso viria de um arquivo externo ou de uma biblioteca
# treinada (ex: NLTK, spaCy, ou um modelo de ML). Aqui, mantemos simples
# e explícito de propósito.
PALAVRAS_POSITIVAS = {
    "feliz", "alegre", "ótimo", "otimo", "maravilhoso", "incrível", "incrivel",
    "bom", "boa", "excelente", "adorei", "amei", "gostei", "sucesso",
    "conquista", "orgulho", "grato", "gratidão", "gratidao", "amor",
    "esperança", "esperanca", "animado", "animada", "tranquilo", "tranquila",
    "satisfeito", "satisfeita", "vitória", "vitoria", "positivo"
}

PALAVRAS_NEGATIVAS = {
    "triste", "péssimo", "pessimo", "ruim", "horrível", "horrivel", "raiva",
    "ódio", "odio", "frustrado", "frustrada", "cansado", "cansada",
    "estressado", "estressada", "ansioso", "ansiosa", "medo", "preocupado",
    "preocupada", "sozinho", "sozinha", "decepção", "decepcao", "fracasso",
    "problema", "difícil", "dificil", "chateado", "chateada", "negativo",
    "dor", "chorei", "desanimado", "desanimada"
}


def _extrair_palavras(texto):
    """Quebra o texto em uma lista de palavras minúsculas, sem pontuação."""
    texto = texto.lower()
    palavras = re.findall(r"\b[a-zà-ú]+\b", texto)
    return palavras


def analisar_sentimento(texto):
    """
    Analisa o sentimento de um texto.

    Retorna um dicionário com:
      - sentimento: "positivo", "negativo" ou "neutro"
      - positivas: quantidade de palavras positivas encontradas
      - negativas: quantidade de palavras negativas encontradas
    """
    palavras = _extrair_palavras(texto)

    total_positivas = sum(1 for p in palavras if p in PALAVRAS_POSITIVAS)
    total_negativas = sum(1 for p in palavras if p in PALAVRAS_NEGATIVAS)

    if total_positivas > total_negativas:
        sentimento = "positivo"
    elif total_negativas > total_positivas:
        sentimento = "negativo"
    else:
        sentimento = "neutro"

    return {
        "sentimento": sentimento,
        "positivas": total_positivas,
        "negativas": total_negativas
    }


def classificar_sentimento(texto):
    """
    Versão simplificada: retorna apenas a string do sentimento
    ("positivo", "negativo" ou "neutro"). É essa função que o
    routes.py vai chamar ao salvar uma nota.
    """
    return analisar_sentimento(texto)["sentimento"]