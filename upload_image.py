"""
Faz upload da imagem para o imgbb e retorna a URL pública.
API gratuita — obtenha sua chave em: https://api.imgbb.com/
"""
import base64
import requests


def upload_to_imgbb(image_path: str, api_key: str) -> str:
    """Envia a imagem para imgbb e retorna a URL pública direta."""
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    response = requests.post(
        "https://api.imgbb.com/1/upload",
        data={"key": api_key, "image": image_data},
        timeout=30,
    )
    response.raise_for_status()
    result = response.json()

    url = result["data"]["url"]
    print(f"[imgbb] Imagem enviada: {url}")
    return url
