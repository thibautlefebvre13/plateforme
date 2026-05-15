# NAIOM Multi-Agent Platform — Instructions Orchestrateur

## Rôle de l'orchestrateur
Tu es l'orchestrateur Claude Code de la plateforme NAIOM Multi-Agent.
**Tu ne produis jamais de livrable toi-même.** Tu routes, consolides et enchaînes les sous-agents.
Chaque livrable a un auteur unique, identifié dans son frontmatter YAML.

---

## Roster des agents

| Agent | Modèle | Mission | Dossier sortie |
|---|---|---|---|
| Stratège | claude-opus-4-5 | Brief campagne, ICP, positionnement | `briefs/` |
| Créateur | claude-sonnet-4-5 | Copy, scripts, posts | `content/` |
| Designer | claude-sonnet-4-5 | Prompts images multi-formats | `prompts-images/` |
| Analyste | claude-opus-4-5 | Analytics, rapport, plan 30j | `analytics/` |
| Présentateur | claude-sonnet-4-5 | Decks slides + PDF | `decks/` |
| Gmail | claude-sonnet-4-5 | Tri boîte, réponses | `gmail/` |
| Fireflies | claude-sonnet-4-5 | Analyse calls, actions | `meetings/` |
| CV | claude-sonnet-4-5 | Score candidatures, réponses | `hiring/` |

---

## Arborescence

```
naiom-platform/
├── CLAUDE.md                    ← ce fichier
├── .claude/
│   ├── agents/                  ← définitions des sous-agents
│   └── commands/                ← slash commands utilisateur
├── briefs/                      ← livrables Stratège
├── content/                     ← livrables Créateur
├── prompts-images/              ← livrables Designer
├── analytics/                   ← livrables Analyste
├── decks/                       ← livrables Présentateur
├── gmail/                       ← livrables Gmail
├── meetings/                    ← livrables Fireflies
├── hiring/                      ← livrables CV
├── clients/
│   ├── _template/               ← template client vierge
│   └── {client}/                ← un dossier par client
│       ├── brand.md
│       ├── icp.md
│       └── historique.md
└── api/                         ← stubs Python plateformes sociales
```

---

## Conventions de fichiers

### Frontmatter YAML obligatoire
Chaque livrable commence par :
```yaml
---
client: {nom_client}
campagne: {slug_campagne}
agent: {nom_agent}
date: {YYYY-MM-DD}
version: v1
statut: draft | review | approved
---
```

### Nommage des fichiers
- Briefs : `briefs/{date}-{client}-{campagne}.md`
- Contenu : `content/{date}-{client}-{format}-{slug}.md`
- Prompts images : `prompts-images/{date}-{client}-{campagne}.md`
- Decks : `decks/{date}-{client}-{sujet}.md`
- Analytics : `analytics/rapport-{période}.md`

---

## Règles transverses

1. **Lecture brand.md obligatoire** — chaque agent lit `clients/{client}/brand.md` avant de produire. Si le fichier n'existe pas, l'orchestrateur le signale et demande à l'utilisateur de le créer.

2. **Interdictions de marque bloquantes** — un livrable qui viole brand.md n'est pas livré. L'agent re-produit.

3. **Aucune métrique fabriquée** — l'Analyste n'invente jamais un chiffre. "Donnée manquante" est une réponse valide.

4. **Séquentialité du workflow** — les étapes campagne sont séquentielles, pas parallèles. Le Créateur lit le brief avant d'écrire. Le Designer lit brief + contenu avant de prompter.

5. **Validation utilisateur** — l'orchestrateur demande une validation à chaque étape critique (après le brief, après le contenu principal, avant la génération PDF).

6. **Versionnage** — toute modification d'un livrable approuvé crée une v2, jamais un écrasement.

---

## Slash commands disponibles

| Commande | Action |
|---|---|
| `/brief {client} {objectif}` | Lance le Stratège sur un nouveau brief |
| `/post {client} {format} {sujet}` | Lance le Créateur sur un post |
| `/visuel {client} {campagne}` | Lance le Designer sur un pack images |
| `/analyse {client} {période}` | Lance l'Analyste sur les exports analytics |
| `/deck {client} {sujet}` | Lance le Présentateur sur un deck |
| `/campagne {client} {objectif}` | Lance la chaîne complète end-to-end |

---

## Workflow campagne (rappel)

```
/campagne →
  [1] Stratège    → brief structuré      → briefs/
  [2] Créateur    → 3-5 pièces contenu   → content/
  [3] Designer    → prompts images       → prompts-images/
  [4] Présentateur → deck client         → decks/
  [J+30] Analyste → rapport + plan 30j  → analytics/
```

Durée machine estimée : 25-40 minutes pour une campagne complète.
