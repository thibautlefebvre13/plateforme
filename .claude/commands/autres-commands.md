# /brief

Lance uniquement le Stratège pour produire un brief.

## Usage
```
/brief {client} {objectif}
```

## Exemple
```
/brief naiom "Positionner notre service d'automatisation IA pour les PME françaises"
```

## Ce que fait l'orchestrateur
1. Vérifie brand.md + icp.md du client
2. Lance le Stratège
3. Retourne le chemin du brief produit

---

# /post

Lance uniquement le Créateur pour une pièce de contenu.

## Usage
```
/post {client} {format} {sujet}
```

## Formats disponibles
`linkedin-long` | `linkedin-carrousel` | `reels` | `tiktok` | `youtube-long` | `youtube-short`

## Exemple
```
/post naiom linkedin-long "Comment on a réduit de 80% le temps de production campagne"
```

## Ce que fait l'orchestrateur
1. Lit le dernier brief disponible pour ce client (ou demande d'en préciser un)
2. Lance le Créateur avec le format et sujet demandés
3. Retourne le chemin du contenu produit

---

# /visuel

Lance uniquement le Designer pour un pack de prompts images.

## Usage
```
/visuel {client} {campagne}
```

## Exemple
```
/visuel naiom lancement-multi-agent
```

## Ce que fait l'orchestrateur
1. Lit brand.md + le brief de la campagne + le contenu associé
2. Lance le Designer
3. Retourne le chemin du pack de prompts

---

# /analyse

Lance uniquement l'Analyste sur des exports analytics.

## Usage
```
/analyse {client} {période}
```

## Exemple
```
/analyse naiom mai-2026
```

## Ce que fait l'orchestrateur
1. Vérifie la présence de fichiers dans `analytics/raw/`
2. Lance l'Analyste
3. Retourne les chemins du rapport et du plan 30j

⚠️ Déposer les exports CSV/JSON dans `analytics/raw/` avant de lancer la commande.

---

# /deck

Lance uniquement le Présentateur pour un deck.

## Usage
```
/deck {client} {sujet} [--source brief|rapport|contenu]
```

## Exemple
```
/deck naiom pitch-prospect --source brief
/deck naiom rapport-mensuel --source rapport
```

## Ce que fait l'orchestrateur
1. Identifie la source (brief, rapport ou contenu) la plus récente du client
2. Lance le Présentateur
3. Demande validation avant génération PDF
4. Génère le PDF si validé
