# NAIOM Multi-Agent Platform

> Architecture multi-agent marketing IA — Orchestrateur + 5 agents spécialisés + dashboard.

---

## Structure

```
naiom-platform/
├── CLAUDE.md                    ← Instructions orchestrateur (lire en premier)
├── .claude/
│   ├── agents/                  ← Définitions des 8 sous-agents
│   │   ├── stratege.md
│   │   ├── createur.md
│   │   ├── designer.md
│   │   ├── analyste.md
│   │   ├── presentateur.md
│   │   └── support.md           ← Gmail + Fireflies + CV
│   └── commands/
│       ├── campagne.md          ← /campagne — chaîne complète
│       └── autres-commands.md   ← /brief /post /visuel /analyse /deck
├── clients/
│   ├── _template/               ← Copier pour chaque nouveau client
│   │   ├── brand.md
│   │   ├── icp.md
│   │   └── historique.md
│   └── naiom/                   ← Exemple : client NAIOM
│       └── brand.md
├── api/                         ← Stubs Python plateformes
│   ├── _common.py
│   ├── linkedin.py
│   ├── youtube.py
│   ├── instagram.py
│   ├── tiktok.py
│   └── image_gen.py             ← Gemini + Ideogram
├── backend/
│   └── main.py                  ← FastAPI port 8000
├── scripts/
│   └── generate-pdf.js          ← Puppeteer → PDF
├── briefs/                      ← Livrables Stratège
├── content/                     ← Livrables Créateur
├── prompts-images/              ← Livrables Designer
├── analytics/
│   └── raw/                     ← Déposer les exports CSV ici
├── decks/                       ← Livrables Présentateur
├── gmail/
├── meetings/
├── hiring/
├── .env.example
├── package.json
└── requirements.txt
```

---

## Installation

### 1. Cloner et configurer l'environnement
```bash
git clone {repo}
cd naiom-platform
cp .env.example .env
# Renseigner les clés API dans .env
```

### 2. Installer les dépendances Node
```bash
npm install
```

### 3. Installer les dépendances Python
```bash
pip install -r requirements.txt
```

### 4. Créer le premier client
```bash
cp -r clients/_template clients/{nom-client}
# Éditer clients/{nom-client}/brand.md
# Éditer clients/{nom-client}/icp.md
```

---

## Lancement

### Dashboard Next.js
```bash
npm run dev
# → http://localhost:3000
```

### Backend FastAPI
```bash
python backend/main.py
# → http://localhost:8000
```

### Claude Code (orchestrateur)
```bash
claude
# Dans Claude Code, lancer :
# /campagne naiom "Objectif de ta campagne"
```

---

## Workflow campagne

```
/campagne {client} {objectif}
```

1. **Stratège** → brief structuré (`briefs/`)
2. ✅ Validation utilisateur
3. **Créateur** → 3-5 pièces de contenu (`content/`)
4. ✅ Validation utilisateur
5. **Designer** → prompts images (`prompts-images/`)
6. **Présentateur** → deck markdown (`decks/`)
7. ✅ Validation utilisateur → génération PDF
8. Résumé des livrables

**Durée estimée** : 25-40 minutes de temps machine.

---

## Commandes disponibles

| Commande | Description |
|---|---|
| `/campagne {client} {objectif}` | Chaîne complète end-to-end |
| `/brief {client} {objectif}` | Brief seul |
| `/post {client} {format} {sujet}` | Un contenu seul |
| `/visuel {client} {campagne}` | Pack prompts images |
| `/analyse {client} {période}` | Rapport analytics + plan 30j |
| `/deck {client} {sujet}` | Deck + PDF |

---

## Ajouter un nouveau client

```bash
cp -r clients/_template clients/{nom-client}
```

Puis renseigner :
- `brand.md` — palette, ton, interdictions
- `icp.md` — profil client idéal
- `historique.md` — campagnes passées (laisser vide au début)

---

## Économie unitaire (référence)

| Livrable | Coût API indicatif |
|---|---|
| Brief stratégique (Opus) | ~0,80 € |
| Post LinkedIn (Sonnet) | ~0,08 € |
| Carrousel 8 slides | ~0,18 € |
| Pack 11 prompts images | ~0,13 € |
| Deck 10 slides PDF | ~0,22 € |
| Rapport analytics (Opus) | ~2,00 € |
| **Campagne complète** | **~4 €** |

---

## Architecture

```
Orchestrateur (Claude Code / Opus)
        │
        ├── Stratège (Opus)     → briefs/
        ├── Créateur (Sonnet)   → content/
        ├── Designer (Sonnet)   → prompts-images/
        ├── Analyste (Opus)     → analytics/
        ├── Présentateur (Sonnet) → decks/
        └── Support
            ├── Gmail (Sonnet)  → gmail/
            ├── Fireflies (Sonnet) → meetings/
            └── CV (Sonnet)     → hiring/
```

---

NAIOM L.L.C-FZ · Dubaï · naiomagency@gmail.com
