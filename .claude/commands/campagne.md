# /campagne

Lance la chaîne complète end-to-end pour un client.

## Usage
```
/campagne {client} {objectif en une phrase}
```

## Exemple
```
/campagne naiom "Lancer notre offre multi-agent auprès des agences marketing françaises"
```

## Ce que fait l'orchestrateur

1. Vérifie que `clients/{client}/brand.md` existe → sinon demande création
2. Lance le **Stratège** → brief dans `briefs/`
3. **Validation utilisateur** — "Le brief est prêt. Valider pour continuer ?"
4. Lance le **Créateur** (3 pièces de contenu minimum) → `content/`
5. **Validation utilisateur** — "Contenu prêt. Valider les visuels ?"
6. Lance le **Designer** → `prompts-images/`
7. Lance le **Présentateur** → deck dans `decks/`
8. **Validation utilisateur** — "Deck markdown prêt. Générer le PDF ?"
9. Génère le PDF via Puppeteer
10. Résumé final : liste de tous les livrables produits avec chemins

## Durée estimée : 25-40 minutes (temps machine)
