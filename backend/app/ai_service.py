import os
import json
from openai import OpenAI
from openai import RateLimitError


def extrair_json(texto: str) -> dict | None:
    """
    Extrai o primeiro objeto JSON válido de um texto.
    Evita quebra caso o modelo retorne texto extra.
    """
    try:
        inicio = texto.find("{")
        fim = texto.rfind("}") + 1

        if inicio == -1 or fim == 0:
            return None

        return json.loads(texto[inicio:fim])
    except Exception:
        return None


def analisar_email_com_ia(email_text: str) -> dict:
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return fallback_sem_ia(email_text)

    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
Classifique o email como Produtivo ou Improdutivo
e gere uma resposta automática curta.

Responda SOMENTE em JSON no formato:
{{"categoria":"", "resposta":""}}

Email:
{email_text}
"""

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.2
        )

        content = response.output_text

        parsed = extrair_json(content)

        if not parsed:
            return fallback_sem_ia(email_text)

        return {
            "source": "openai",
            "categoria": parsed.get("categoria"),
            "resposta": parsed.get("resposta"),
            "raw": content
        }

    except RateLimitError:
        return fallback_sem_ia(email_text)

    except Exception as e:
        return {
            "source": "error",
            "message": str(e)
        }


def fallback_sem_ia(email_text: str) -> dict:
    palavras_produtivas = {
        "problema": 2,
        "erro": 2,
        "suporte": 2,
        "ajuda": 2,
        "dúvida": 1,
        "solicito": 2,
        "chamado": 2,
        "atualização": 2,
        "atualizar": 2,
        "produto": 1
    }

    score = 0
    texto = email_text.lower()

    for palavra, peso in palavras_produtivas.items():
        if palavra in texto:
            score += peso

    categoria = "Produtivo" if score >= 2 else "Improdutivo"

    resposta = (
        "Obrigado pelo contato. Vamos analisar sua solicitação."
        if categoria == "Produtivo"
        else "Agradecemos sua mensagem!"
    )

    return {
        "source": "fallback",
        "score": score,
        "categoria": categoria,
        "resposta": resposta
    }
