"""
_common.py — Helpers partagés par tous les stubs API NAIOM
"""

import os
import json
import httpx
from typing import Any


def get_env(key: str) -> str:
    """Lit une variable d'env — lève une erreur explicite si absente."""
    value = os.environ.get(key)
    if not value:
        raise EnvironmentError(
            f"Variable d'environnement manquante : {key}\n"
            f"Copie .env.example vers .env et renseigne ta clé."
        )
    return value


def http_get(url: str, headers: dict, params: dict = None) -> dict:
    """GET synchrone avec gestion d'erreur standard."""
    response = httpx.get(url, headers=headers, params=params or {}, timeout=30)
    response.raise_for_status()
    return response.json()


def http_post(url: str, headers: dict, payload: dict) -> dict:
    """POST synchrone avec gestion d'erreur standard."""
    response = httpx.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def write_output(path: str, content: str) -> None:
    """Écrit un fichier de sortie, crée les dossiers si nécessaire."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Fichier écrit : {path}")


def read_brand(client: str) -> str:
    """Lit le brand.md d'un client — requis avant toute production."""
    path = f"clients/{client}/brand.md"
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"brand.md introuvable pour le client '{client}' ({path})\n"
            f"Crée le fichier depuis clients/_template/brand.md"
        )
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
