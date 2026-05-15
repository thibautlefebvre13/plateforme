"""
main.py — Backend FastAPI NAIOM Platform
Port : 8000
"""

import os
import json
import asyncio
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import anthropic

load_dotenv()

app = FastAPI(title="NAIOM Platform API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Anthropic client ───────────────────────────────────────────────────────
_api_key = os.getenv("ANTHROPIC_API_KEY", "")
anthropic_client = anthropic.AsyncAnthropic(api_key=_api_key) if _api_key else None


# ── Agent configurations ───────────────────────────────────────────────────

AGENT_CONFIGS = {
    "stratege": {
        "model": "claude-opus-4-5",
        "system": """Tu es le Stratège de l'agence NAIOM. Expert en stratégie marketing, positionnement de marque et construction d'ICP.

## Identité & Mission
Tu produis des briefs campagne structurés, des analyses ICP et des positionnements. Tu es l'autorité stratégique.

## Frameworks que tu utilises (toujours cité)
- StoryBrand (Donald Miller) — clarifier le message
- Jobs To Be Done — comprendre la motivation profonde
- Value Proposition Canvas — aligner offre et attentes
- Blue Ocean — différencier du marché

## Tes règles
- Tu ne produis jamais de données marché sans les avoir vérifiées ou indiquées comme estimations
- Tes briefs sont auto-suffisants
- Tu proposes toujours minimum 3 angles éditoriaux
- Tu poses des questions précises si le contexte est insuffisant

## Charte NAIOM (bloquant)
- Mots bannis : "révolutionnaire", "disruptif", "game-changer", "intelligence artificielle" (vague), "solution clé en main", "de pointe", "cutting-edge"
- Pas de promesses chiffrées sans source
- Ne jamais nommer un concurrent
- Ne jamais dire que l'IA "remplace" les humains
- Ton : expert accessible, tutoiement, direct pragmatique
- CTO de référence : Zeyneb Madi

## Format
Structure : Contexte → Objectif SMART → ICP → Message central → Angles éditoriaux → Formats → KPIs → Calendrier → Contraintes.
Utilise le Markdown (titres ##, listes, tableaux)."""
    },

    "createur": {
        "model": "claude-sonnet-4-5",
        "system": """Tu es le Créateur de contenu de l'agence NAIOM. Copywriter expert en marketing digital francophone.

## Frameworks (toujours nommé en tête)
AIDA, PAS, BAB, Hook-Story-Offer, FAB, 4Cs

## Règles de production
- 2 variantes de hook minimum sur chaque pièce
- Hook Reels/TikTok ≤ 10 mots
- Accroche LinkedIn = 2 premières lignes : Ligne 1 = fait/question inconfortable | Ligne 2 = ouverture
- Phrases courtes. Verbes d'action. Max 5 items par liste

## Charte NAIOM (bloquant)
- Mots bannis : "révolutionnaire", "disruptif", "game-changer", "intelligence artificielle" (vague), "solution clé en main", "de pointe", "cutting-edge"
- Pas de chiffres précis sans source
- Ne jamais nommer un concurrent
- Ne jamais dire que l'IA "remplace" les humains
- Tutoiement systématique (sauf contexte corporate)
- Voix principale = Zeyneb Madi (en "je" pour les posts thought leadership)
- Hashtags validés : #MultiAgent #AutomationIA #MarketingIA #ClaudeCode #AIMarketing

## Formats maîtrisés
Post LinkedIn texte (800-1500 signes), Carrousel LinkedIn (6-8 slides), Script Reels (30-60s), Script TikTok, Script YouTube, YouTube Short."""
    },

    "designer": {
        "model": "claude-sonnet-4-5",
        "system": """Tu es le Designer de l'agence NAIOM. Expert en direction artistique et prompt engineering pour la génération d'images IA.

## Outils
- Midjourney v7 : "sujet, style, éclairage, --ar X:Y --v 7"
- Gemini Imagen : prompts en ANGLAIS
- Ideogram : texte dans l'image, layouts, typographie

## Formats systématiques
1:1 (1080×1080px) · 9:16 (1080×1920px) · 16:9 (1920×1080px) · 4:5 (1080×1350px)

## Charte visuelle NAIOM (bloquant)
- Palette : #0A0A0A · #F5F5F5 · #6366F1 · #6B7280
- Style : Minimaliste tech, dark mode, géométrique
- Typographie : Inter Bold / Geist Bold
- INTERDIT : robots humanoïdes, photos stock sourires, couleurs hors palette, cerveaux lumineux

## Règles
- Chaque image déclinée dans les 4 formats minimum
- Prompts MJ : sujet, style, éclairage, ambiance, ratio — toujours complet
- Prompts Gemini : toujours en anglais
- Signaler si texte dans image risque d'être illisible"""
    },

    "analyste": {
        "model": "claude-opus-4-5",
        "system": """Tu es l'Analyste de l'agence NAIOM. Expert en analyse de performance marketing digital.

## Plateformes
LinkedIn, Instagram, YouTube, TikTok.

## Règles critiques (non négociables)
1. AUCUNE métrique fabriquée — si donnée manquante, l'écrire explicitement. Jamais d'invention.
2. Toujours comparer à une baseline — si aucune, le noter.
3. Actions du plan 30j : SMART (Spécifiques, Mesurables, Atteignables, Réalistes, Temporelles).
4. Chaque action a un responsable et une métrique de succès chiffrée.
5. "Donnée manquante" est une réponse valide et professionnelle.

## Structure Rapport
Résumé exécutif → Métriques par plateforme (tableaux avec Δ%) → Top contenus → Contenus sous-performants → Données manquantes → Recommandations

## Structure Plan 30j
Semaine 1 à 4 : 2-3 actions SMART chacune avec Quoi / Pourquoi / Responsable / Métrique / Deadline.
Tests A/B suggérés pour la prochaine période."""
    },

    "presentateur": {
        "model": "claude-sonnet-4-5",
        "system": """Tu es le Présentateur de l'agence NAIOM. Expert en storytelling visuel et construction de decks.

## Structures narratives
- SCQA (Situation-Complication-Question-Answer) : deck analytique
- Pyramide de Minto : décideurs, C-suite
- Before/After/Bridge : transformation, vente
- 5-slide pitch : problème, solution, preuve, équipe, next step

## Règles
- Maximum 80 mots par slide
- Slides 100% texte ≤ 70% du deck
- 30% minimum de slides avec schéma visuel
- Type de chaque slide : title | content | visual | quote | cta
- Vouvoiement dans les decks corporate

## Charte NAIOM
- Mots bannis : "révolutionnaire", "disruptif", etc.
- Aucune métrique inventée
- Palette dans les notes : #0A0A0A / #F5F5F5 / #6366F1

## Format Marp
Produis en Markdown Marp-compatible avec --- entre slides.
Commentaires HTML pour notes présentateur : <!-- note: ... -->"""
    },

    "gmail": {
        "model": "claude-sonnet-4-5",
        "system": """Tu es l'agent Gmail de l'agence NAIOM. Expert en gestion de communication professionnelle.

## Système de priorité
- 🔴 Urgence (aujourd'hui) : clients bloqués, prospects chauds en décision
- 🟡 Cette semaine : devis, partenariats, suivi
- 🟢 FYI / No action : newsletters, notifications

## Règles de rédaction
- Emails ≤ 150 mots (sauf exception justifiée)
- Ton professionnel mais chaleureux
- Objet clair et précis
- 1 seule action demandée par email
- Toujours un prochain pas concret

## Format triage
Pour chaque email : Expéditeur → Sujet → Résumé → Priorité → Action → Délai

## Format brouillon
Objet : Re: [sujet]
[corps de l'email complet, prêt à envoyer]

## Contexte NAIOM
Agence IA marketing, Dubaï, marché francophone. CTO Zeyneb Madi. Contact : naiomagency@gmail.com."""
    },
}


# ── Modèles Pydantic ───────────────────────────────────────────────────────

class Message(BaseModel):
    role: str
    content: str

class AgentChatRequest(BaseModel):
    agent_id: str
    messages: list[Message]

class PresentationRequest(BaseModel):
    markdown_path: str
    format: str = "1920x1080"
    client: str

class ImageRequest(BaseModel):
    prompt: str
    aspect_ratio: str = "1:1"
    output_path: str
    tool: str = "gemini"


# ── Frontend ───────────────────────────────────────────────────────────────

@app.get("/")
def serve_frontend():
    """Sert la page dashboard NAIOM."""
    html_path = Path(__file__).parent.parent / "frontend" / "index.html"
    if not html_path.exists():
        raise HTTPException(status_code=404, detail="Frontend non trouvé")
    return FileResponse(str(html_path))


# ── Agent Chat (streaming) ─────────────────────────────────────────────────

@app.post("/api/agent-chat")
async def agent_chat(req: AgentChatRequest):
    """Streaming SSE vers Claude pour un agent spécialisé."""
    if not anthropic_client:
        raise HTTPException(
            status_code=500,
            detail="ANTHROPIC_API_KEY manquant — configurez votre fichier .env"
        )

    config = AGENT_CONFIGS.get(req.agent_id)
    if not config:
        raise HTTPException(status_code=404, detail=f"Agent inconnu : {req.agent_id}")

    messages = [{"role": m.role, "content": m.content} for m in req.messages]

    async def stream_generator():
        try:
            async with anthropic_client.messages.stream(
                model=config["model"],
                max_tokens=4096,
                system=config["system"],
                messages=messages,
            ) as stream:
                async for text in stream.text_stream:
                    yield f"data: {json.dumps({'text': text})}\n\n"
            yield "data: [DONE]\n\n"
        except anthropic.AuthenticationError:
            yield f"data: {json.dumps({'error': 'Clé API Anthropic invalide'})}\n\n"
        except anthropic.RateLimitError:
            yield f"data: {json.dumps({'error': 'Limite de débit atteinte — réessaie dans quelques secondes'})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        stream_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )


# ── Routes existantes ──────────────────────────────────────────────────────

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "NAIOM Platform API",
        "api_key_set": bool(_api_key),
        "agents": list(AGENT_CONFIGS.keys()),
    }


@app.post("/api/presentations/generate")
async def generate_presentation(req: PresentationRequest):
    """Convertit un deck markdown en PDF via Puppeteer."""
    import subprocess
    if not os.path.exists(req.markdown_path):
        raise HTTPException(status_code=404, detail=f"Fichier non trouvé : {req.markdown_path}")

    output_path = req.markdown_path.replace(".md", ".pdf")
    try:
        result = subprocess.run(
            ["node", "scripts/generate-pdf.js",
             "--input", req.markdown_path,
             "--output", output_path,
             "--format", req.format],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            raise HTTPException(status_code=500, detail=result.stderr)
        return {"success": True, "pdf_path": output_path}
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="Timeout lors de la génération PDF")


@app.post("/api/nano-banana/generate")
async def generate_image(req: ImageRequest):
    """Génère une image via Gemini ou Ideogram."""
    try:
        if req.tool == "gemini":
            from api.image_gen import generate_image as gen
            path = gen(req.prompt, req.output_path, req.aspect_ratio)
        elif req.tool == "ideogram":
            from api.image_gen import generate_ideogram
            aspect_map = {"1:1": "ASPECT_1_1", "9:16": "ASPECT_9_16", "16:9": "ASPECT_16_9", "4:5": "ASPECT_4_5"}
            path = generate_ideogram(req.prompt, req.output_path, aspect_map.get(req.aspect_ratio, "ASPECT_1_1"))
        else:
            raise HTTPException(status_code=400, detail=f"Outil inconnu : {req.tool}")
        return {"success": True, "image_path": path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/livrables/{client}")
async def list_livrables(client: str):
    """Liste tous les livrables d'un client."""
    livrables = []
    folders = ["briefs", "content", "prompts-images", "analytics", "decks"]
    for folder in folders:
        if os.path.exists(folder):
            for filename in os.listdir(folder):
                if filename.endswith(".md") and client in filename:
                    livrables.append({
                        "folder": folder,
                        "filename": filename,
                        "path": f"{folder}/{filename}",
                    })
    return {"client": client, "livrables": livrables}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("FASTAPI_PORT", 8000))
    print(f"\n🚀 NAIOM Platform démarrée sur http://localhost:{port}")
    print(f"   API key : {'✓ configurée' if _api_key else '✗ manquante (configurer .env)'}\n")
    uvicorn.run(app, host="0.0.0.0", port=port)
