"""
gemini.py — Stub Gemini Imagen (Google AI)
Génération d'images via l'API Gemini.
"""
import base64
import httpx
from ._common import get_env, write_output


def generate_image(prompt: str, output_path: str, aspect_ratio: str = "1:1") -> str:
    """
    Génère une image avec Gemini Imagen et la sauvegarde.
    aspect_ratio : "1:1" | "9:16" | "16:9" | "4:5"
    Retourne le chemin du fichier sauvegardé.
    """
    api_key = get_env("GEMINI_API_KEY")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-3.0-generate-001:predict?key={api_key}"
    
    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {
            "sampleCount": 1,
            "aspectRatio": aspect_ratio,
            "safetyFilterLevel": "BLOCK_SOME",
        },
    }
    
    response = httpx.post(url, json=payload, timeout=60)
    response.raise_for_status()
    data = response.json()
    
    # Décoder et sauvegarder l'image
    image_data = data["predictions"][0]["bytesBase64Encoded"]
    image_bytes = base64.b64decode(image_data)
    
    with open(output_path, "wb") as f:
        f.write(image_bytes)
    
    print(f"✅ Image générée : {output_path}")
    return output_path


"""
ideogram.py — Stub Ideogram API
Idéal pour les images avec texte intégré.
"""


def generate_ideogram(prompt: str, output_path: str, aspect_ratio: str = "ASPECT_1_1") -> str:
    """
    Génère une image avec Ideogram.
    aspect_ratio options: ASPECT_1_1 | ASPECT_9_16 | ASPECT_16_9 | ASPECT_4_5
    """
    import httpx
    from ._common import get_env
    
    api_key = get_env("IDEOGRAM_API_KEY")
    
    payload = {
        "image_request": {
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "model": "V_2",
            "magic_prompt_option": "AUTO",
        }
    }
    
    response = httpx.post(
        "https://api.ideogram.ai/generate",
        headers={"Api-Key": api_key, "Content-Type": "application/json"},
        json=payload,
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    
    # Télécharger l'image depuis l'URL retournée
    image_url = data["data"][0]["url"]
    image_response = httpx.get(image_url, timeout=30)
    
    with open(output_path, "wb") as f:
        f.write(image_response.content)
    
    print(f"✅ Image Ideogram générée : {output_path}")
    return output_path
