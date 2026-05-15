---
client: naiom
campagne: notoriete-agences
agent: Designer
date: 2026-05-14
version: v1
statut: draft
---

# Pack Prompts Images — NAIOM × Notoriété Agences

**Usage** : Chaque prompt est autonome et directement utilisable dans Midjourney, DALL-E 3, Flux, ou comme brief Figma pour un designer.
**Rappel palette** : Fond primaire `#0A0A0A`, texte `#F5F5F5`, accent `#6366F1`, neutre `#6B7280`, succès `#10B981`.
**Typographie** : Inter Bold / Geist Bold pour les titres — Inter Regular pour le corps — JetBrains Mono pour les extraits de code.
**Interdictions visuelles** : Aucun robot humanoïde, aucune stock photo avec sourires, aucune couleur hors palette (pas de rouge, vert criard, orange).

---

## SECTION A — Slides Carrousel LinkedIn (7 slides)

---

### SLIDE-01

**Format & dimensions** : 1080 × 1080 px (ratio 1:1) — ou 1080 × 1350 px (ratio 4:5) pour version mobile

**Prompt IA (Midjourney / Flux)**
```
Minimalist dark tech slide design, ultra clean layout. Background: near-black #0A0A0A. Centered large bold white sans-serif typography in two distinct visual blocks. Subtle geometric grid overlay — very thin light gray lines (#1C1C1C) forming a regular square grid across the entire background, barely visible. Bottom-right corner: small rectangular badge with text "NAIOM" in Inter Bold, white, on a slightly lighter dark surface #141414, 1px border #6366F1 accent color. No photography. No gradients except very subtle vignette on edges. Vector only. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Ligne 1 (grand titre, ~72-80px Inter Bold)** : "Notre équipe marketing compte 8 membres."
- **Ligne 2 (grand titre, même taille, accent violet #6366F1)** : "7 sont des agents IA."
- **Sous-titre (32px Inter Regular, #6B7280)** : "Voilà qui fait quoi — et comment on a évité le chaos."
- **Badge bas-droite** : "NAIOM"

**Notes de production** :
- La ligne 2 "7 sont des agents IA." doit dominer visuellement — taille identique à la ligne 1 mais couleur #6366F1 pour créer un effet de soulignement sémantique.
- Espace généreux entre les deux lignes de titre (line-height ~1.3).
- Grille en arrière-plan très discrète — opacité max 8% pour ne pas concurrencer la typo.
- Ordre des calques : [1] fond #0A0A0A — [2] grille géométrique (opacity 8%) — [3] texte principal — [4] badge NAIOM.

---

### SLIDE-02

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Minimalist dark-to-light schematic diagram illustration. Background: light off-white #F5F5F5. Central composition showing 6 to 8 scattered rectangular tool boxes with short labels (e.g. "CRM", "Canva", "Notion", "Slack", "GPT-4", "Analytics"), connected by irregular tangled arrows in multiple directions — arrows cross each other, some loop back, suggesting disorder and friction. Box fill: white with thin gray #6B7280 borders. Arrow strokes: gray #6B7280, varying weights, no clean alignment. Overall feeling: organized chaos, visual noise without being ugly. No icons, no photography, no gradients. Flat vector style, clean but deliberately disordered. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Titre haut (52px Inter Bold, #0A0A0A)** : "Avant : des outils partout, de la cohérence nulle part."
- **Corps (26px Inter Regular, #6B7280)** — 4 lignes sous ou autour du schéma :
  - "On utilisait des dizaines d'outils qui ne se parlaient pas."
  - "Chacun produisait dans son coin."
  - "Le brand voice se perdait en route."
  - "Il fallait une personne pour tout recoller."

**Notes de production** :
- Fond clair (#F5F5F5) — rupture intentionnelle avec les slides 1 et 7 qui sont dark.
- Le schéma occupe ~60% de l'espace central. Titre en haut, corps en bas.
- Les boîtes d'outils doivent avoir des labels lisibles mais courts — typés "noms d'outils réels" pour le réalisme.
- Contraste fort slide 2 (chaos/clair) → slide 3 (ordre/clair) → slides 1 & 7 (résolution/dark).

---

### SLIDE-03

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Minimalist card grid layout on light off-white background #F5F5F5. 7 rectangular cards arranged in a 3+3+1 grid (three rows: first row 3 cards, second row 3 cards, third row 1 card centered). Each card: white fill, thin 1px border #E5E5E5, subtle drop shadow, rounded corners 8px. Inside each card: one small geometric icon (16x16px area) in accent color #6366F1 at top-left, role name in Inter Bold 20px #0A0A0A, one-line mission description in Inter Regular 14px #6B7280. No photography. Flat vector. Clean grid with equal gutters. Professional minimal style matching a SaaS product UI. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Titre (52px Inter Bold, #0A0A0A)** : "7 agents. 7 missions distinctes."
- **Contenu des 7 cartes** (chaque carte = nom en gras + mission courte) :
  1. **Le Stratège** — Brief, ICP, positionnement
  2. **Le Créateur** — Copy, scripts, posts
  3. **Le Designer** — Prompts images multi-formats
  4. **L'Analyste** — Données, rapports, plan 30 jours
  5. **Le Présentateur** — Decks et synthèses
  6. **Le filtre Gmail** — Tri et réponses email
  7. **Le filtre Meetings** — Analyse calls, actions

**Notes de production** :
- Icônes suggérées par rôle (à adapter) : Stratège → target/crosshair, Créateur → pen-tool, Designer → layers, Analyste → bar-chart, Présentateur → presentation-screen, Gmail → mail-inbox, Meetings → microphone.
- La 7e carte (rangée seule) doit être centrée horizontalement et de même taille que les autres.
- Accentuer les noms de rôle — les missions en couleur neutre #6B7280.
- Ordre des calques : [1] fond #F5F5F5 — [2] cartes blanches avec ombre — [3] icônes #6366F1 — [4] texte.

---

### SLIDE-04

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Clean organizational hierarchy diagram on light off-white background #F5F5F5. Top center: one prominent rounded rectangle node labeled "Orchestrateur", filled with accent color #6366F1, white text Inter Bold. Below it, 7 smaller rectangular nodes in two rows (4 top, 3 bottom or 3+4), each with white fill, thin border #0A0A0A, dark text. Connecting lines: thin straight vertical and diagonal lines from central node to each sub-node, clean and precise, no crossing lines between sibling nodes. Arrows pointing downward only — no horizontal arrows between the 7 agent nodes. Minimal style, no decorations, no shadows, no gradients. Flat vector diagram, professional. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Titre (52px Inter Bold, #0A0A0A)** : "Un orchestrateur. Pas de chef de projet humain."
- **Nœud central** : "Orchestrateur" (fond #6366F1, texte blanc)
- **7 nœuds agents** (texte court, noir) : Le Stratège / Le Créateur / Le Designer / L'Analyste / Le Présentateur / Filtre Gmail / Filtre Meetings
- **Corps (26px Inter Regular, #6B7280)** sous le schéma : "Les agents ne se parlent pas entre eux — ils remontent à lui."

**Notes de production** :
- L'orchestrateur en violet #6366F1 doit être visuellement dominant — taille de nœud ~1.5× les agents.
- Les flèches uniquement de l'orchestrateur vers les agents, jamais entre agents (règle architecturale importante pour l'exactitude du message).
- Laisser de l'espace blanc généreux entre le titre et le schéma.
- Ordre des calques : [1] fond — [2] lignes de connexion — [3] nœuds — [4] labels texte — [5] titre et corps.

---

### SLIDE-05

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Horizontal sequential timeline diagram on light off-white background #F5F5F5. Four numbered stages arranged left to right, connected by straight horizontal arrows. Each stage: rounded square block, white fill, thin 1px border #E5E5E5, number badge top-left in accent color #6366F1 circle (white numeral Inter Bold), stage name below in Inter Bold 18px #0A0A0A, one-line label in Inter Regular 14px #6B7280. Between each stage pair: a thin horizontal arrow in #6B7280 with a small annotation below in 11px italic #6366F1 reading "lit le contexte précédent". Clean minimal vector, no photography, no gradients. Professional SaaS infographic style. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Titre (52px Inter Bold, #0A0A0A)** : "Séquentiel, pas parallèle. C'est exprès."
- **Étape 1** : Badge "1" — "Le Stratège" — "Produit le brief"
- **Étape 2** : Badge "2" — "Le Créateur" — "Lit le brief avant d'écrire"
- **Étape 3** : Badge "3" — "Le Designer" — "Lit le brief ET le contenu"
- **Étape 4** : Badge "4" — "Le Présentateur" — "Reçoit tout ce qui précède"
- **Annotation entre chaque étape** : "→ contexte transmis"
- **Corps (26px, #6B7280)** sous la timeline : "Chaque agent hérite du contexte de l'agent précédent."

**Notes de production** :
- La timeline doit occuper ~70% de la largeur de la slide, centrée verticalement.
- Les badges numériques circulaires en #6366F1 créent le rythme visuel — taille uniforme ~36px de diamètre.
- Les annotations "contexte transmis" entre les étapes doivent être distinctes mais discrètes (petite typo, couleur neutre).
- Format horizontal implique une composition très "paysage" — titre en haut, timeline au centre, corps en bas.

---

### SLIDE-06

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Minimalist before-and-after comparison layout on light off-white background #F5F5F5. Two equal vertical columns divided by a thin center line in #E5E5E5. Left column header "AVANT" in Inter Bold 22px red-tinted gray #9CA3AF with small downward arrow icon. Right column header "APRÈS" in Inter Bold 22px accent green #10B981 with small upward arrow icon. Left column content: small human figure silhouette surrounded by 4 speech bubbles labeled "briefer", "relire", "reformater", "corriger" — bubbles arranged circularly, chaotic impression. Right column content: small human figure silhouette with single speech bubble labeled "valider" — clean, spacious, resolved impression. Flat vector icons, thin line style, monochrome figures. No photography. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Titre (52px Inter Bold, #0A0A0A)** : "Ce que ça change pour l'équipe humaine."
- **Header colonne gauche** : "AVANT"
- **Header colonne droite** : "APRÈS"
- **Bulles gauche** : "briefer" / "relire" / "reformater" / "corriger"
- **Bulle droite** : "valider"
- **Corps (26px, #6B7280)** sous les colonnes :
  - Gauche : "On brief 7 outils différents."
  - Droite : "On brief une fois. L'orchestrateur distribue."
- **Conclusion bas de slide (24px, #0A0A0A)** : "La mémoire de marque est centralisée — pas dans les têtes."

**Notes de production** :
- Couleur d'état : colonne "AVANT" peut utiliser subtilement #6B7280 (neutre/gris), colonne "APRÈS" utilise #10B981 (succès vert) pour les labels positifs.
- Les bulles de dialogue "AVANT" doivent se superposer légèrement pour évoquer la surcharge.
- La colonne "APRÈS" doit respirer — espace blanc volontaire autour de la bulle unique.
- Ligne séparatrice centrée fine mais visible — elle matérialise la rupture avant/après.

---

### SLIDE-07

**Format & dimensions** : 1080 × 1080 px (ratio 1:1)

**Prompt IA (Midjourney / Flux)**
```
Minimalist dark closing slide design. Background: near-black #0A0A0A. Top center: "NAIOM" logotype in Inter Bold 36px, pure white, with a thin 1px underline in accent color #6366F1, moderate size. Center area: three bullet points in Inter Regular 28px white, each preceded by a thin dash or minimal geometric marker in #6366F1. Bottom area: Instagram/LinkedIn handle "@naiom" in Inter Bold 24px accent color #6366F1, prominent. Optional: very subtle grid pattern background same as slide 1. No photography, no gradients, no decorations. Clean dark professional. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Logo/nom** : "NAIOM" (haut, centré)
- **Bullet 1** : "— 7 agents, 1 orchestrateur"
- **Bullet 2** : "— Séquentiel + mémoire de marque partagée"
- **Bullet 3** : "— L'humain valide, les agents produisent"
- **CTA** : "Suivre NAIOM pour voir comment ça se construit en pratique."
- **Handle** : "@naiom" (bas, centré, prominent, couleur accent #6366F1)
- **Optionnel** : QR code discret bas-gauche si version PDF/print

**Notes de production** :
- Slide miroir de la slide 1 — fond dark, même ambiance. Boucle visuelle volontaire.
- Le handle @naiom doit être assez grand pour être cliquable mentalement — c'est le CTA final du carrousel.
- "NAIOM" en haut peut être traité comme un petit logo-texte (pas le titre de slide) — hiérarchie visuelle différente de la slide 1.
- Ordre des calques : [1] fond #0A0A0A — [2] grille fantôme (opacity 5%) — [3] logo NAIOM — [4] bullets — [5] CTA — [6] handle @naiom.

---

## SECTION B — Cover Instagram Feed

---

### COVER-IG

**Format & dimensions** : 1080 × 1080 px (ratio 1:1 carré — feed Instagram)

**Prompt IA (Midjourney / Flux)**
```
Instagram feed post, square format 1:1, dark minimalist tech aesthetic. Background: deep near-black #0A0A0A. Large bold centered white sans-serif typography split into two lines with strong visual impact. A very subtle geometric grid overlay (thin lines, opacity 5%) covers the entire background suggesting structured architecture. Small discrete brand badge bottom-right: "NAIOM" white text on slightly raised dark rectangle with thin violet accent border #6366F1. The composition is bold, clean, instantly readable as thumbnail — designed for mobile-first scroll-stopping impact. No photography. No stock images. Flat vector plus typography only. --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Ligne 1 (80-90px Inter Bold, blanc #F5F5F5)** : "Notre équipe marketing"
- **Ligne 2 (même taille, accent #6366F1)** : "compte 7 agents IA."
- **Sous-titre (28px Inter Regular, #6B7280)** : "L'architecture que tu ne vois jamais."
- **Badge** : "NAIOM"

**Notes de production** :
- Adaptation de la slide 1 du carrousel pour le feed Instagram carré.
- Le sous-titre est légèrement modifié pour le contexte Instagram ("L'architecture que tu ne vois jamais.") — plus mystérieux pour susciter le clic vers le carrousel LinkedIn.
- Optimiser pour thumbnail : les deux premières lignes doivent être lisibles même à 200px de large (prévisualisation du post dans le feed).
- Pas de texte au-delà des 20% des bords (règle sécurité Instagram pour les anciens formats publicité).
- Tester la lisibilité en noir et blanc (certains utilisateurs ont des filtres d'accessibilité).

---

## SECTION C — Story Instagram Interactive

---

### STORY-01

**Format & dimensions** : 1080 × 1920 px (ratio 9:16 — story Instagram)

**Prompt IA (Midjourney / Flux)**
```
Instagram story design, 9:16 portrait format, dark minimalist tech style. Background: deep near-black #0A0A0A with a very faint geometric grid overlay (opacity 4%). Layout from top to bottom: [zone logo top] small "NAIOM" wordmark centered top 10% area, white Inter Bold on transparent. [zone titre middle-upper] large bold question text in white, centered, two lines. [zone sondage middle-center] rectangular reserved placeholder zone for native Instagram poll sticker — 600x160px centered, lightly outlined with dashed border in #6366F1, labeled internally "ZONE SONDAGE NATIF" in small gray text — this entire area is left empty for the Instagram poll widget. [zone corps lower-middle] 2-3 lines of explanatory text in Inter Regular 28px #F5F5F5. [zone handle bottom] "@naiom" in Inter Bold 26px accent color #6366F1, bottom center. No photography, flat vector, highly legible on mobile. --ar 9:16 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Logo haut** : "NAIOM" (petit, centré)
- **Titre (72-80px Inter Bold, blanc)** : "Tu utilises déjà des outils IA dans ton agence ?"
- **Zone sondage** : PLACEHOLDER — boutons natifs Instagram à insérer dans l'app (options suggérées : "Oui, plusieurs" / "Non, pas encore" / "J'explore")
- **Corps sous sondage (28px Inter Regular, #F5F5F5)** :
  - "Les résultats dans 24h."
  - "Et la semaine prochaine : comment on en a fait une équipe complète."
- **Handle bas** : "@naiom"

**Notes de production** :
- **La zone sondage (ZONE SONDAGE NATIF)** doit être une zone vide identifiée — ne pas générer de faux boutons. Le designer final y posera les stickers natifs Instagram depuis l'application.
- Position de la zone sondage : verticalement centré entre le titre et le corps, soit approximativement entre y=35% et y=50% de la hauteur.
- Marges latérales : minimum 80px de chaque côté pour la zone de texte (interface Instagram masque les bords).
- Zone de sécurité haut : réserver 250px (notch + interface Instagram).
- Zone de sécurité bas : réserver 300px (barre de saisie + gestes système).
- Ordre des calques : [1] fond #0A0A0A — [2] grille (opacity 4%) — [3] logo — [4] titre — [5] zone sondage vide — [6] corps — [7] handle.

---

## SECTION D — Visuel Citation Post Texte (Zeyneb Madi)

---

### QUOTE-ZM

**Format & dimensions** : 1080 × 1080 px (ratio 1:1 — feed Instagram / compatible LinkedIn)

**Phrase cle extraite du Post 1 (Angle 2 — Zeyneb Madi)** :
> "On n'a pas manqué de bons outils ces dernières années. On a manqué d'une couche de coordination qui travaille comme un vrai collaborateur."

**Prompt IA (Midjourney / Flux)**
```
Minimalist dark quote card for Instagram, square 1:1 format. Background: near-black #0A0A0A. Large opening quotation mark glyph top-left, oversized (120-140px), in accent color #6366F1, partially cropped by the frame edge for editorial style. Main quote text: centered or left-aligned, Inter Bold 36-40px, pure white #F5F5F5, generous line spacing 1.5. Below the quote: thin horizontal rule in #6366F1, 80px wide, left-aligned or centered. Attribution line: "— Zeyneb Madi, NAIOM" in Inter Regular 20px #6B7280 italic. Bottom-right: small "@naiom" in Inter Regular 18px #6366F1. Very subtle texture or noise overlay (2-3% opacity) on background for premium feel. No photography. No gradients except possible very faint radial glow behind text (dark purple #1a1a2e, opacity 15%). --ar 1:1 --style raw --v 6.1
```

**Elements texte a integrer** :
- **Guillemet décoratif** : " (grand, violet #6366F1, coin haut-gauche)
- **Citation (36-40px Inter Bold, blanc)** :
  "On n'a pas manqué de bons outils ces dernières années.
  On a manqué d'une couche de coordination
  qui travaille comme un vrai collaborateur."
- **Séparateur** : ligne fine #6366F1
- **Attribution** : "— Zeyneb Madi, NAIOM"
- **Handle** : "@naiom" (bas droite, #6366F1)

**Notes de production** :
- La citation est longue — tester 36px si elle dépasse 4 lignes. Réduire à 32px si besoin pour garder des marges respirantes (min 80px de chaque côté).
- Le guillemet décoratif oversized crée l'identité "citation editoriale" — c'est l'élément graphique principal, pas un accessoire.
- Légère texture noise (Figma : Effect → Noise à 3%) pour casser le fond trop flat et apporter une qualité print.
- Alternative : ajouter un très léger vignettage circulaire (radial gradient from center, transparent → #0A0A0A, opacity 20%) pour attirer l'oeil vers le texte.
- Cet asset peut aussi servir comme slide finale optionnelle d'un futur carrousel "citations fondatrices NAIOM".
- Ordre des calques : [1] fond #0A0A0A — [2] texture noise (opacity 3%) — [3] lueur radiale (optionnel) — [4] guillemet #6366F1 — [5] texte citation — [6] séparateur — [7] attribution — [8] handle.

---

## Tableau récapitulatif des assets

| Identifiant | Format | Dimensions | Section | Statut |
|---|---|---|---|---|
| SLIDE-01 | Carrousel LinkedIn | 1080×1080 (ou 1080×1350) | A | draft |
| SLIDE-02 | Carrousel LinkedIn | 1080×1080 | A | draft |
| SLIDE-03 | Carrousel LinkedIn | 1080×1080 | A | draft |
| SLIDE-04 | Carrousel LinkedIn | 1080×1080 | A | draft |
| SLIDE-05 | Carrousel LinkedIn | 1080×1080 | A | draft |
| SLIDE-06 | Carrousel LinkedIn | 1080×1080 | A | draft |
| SLIDE-07 | Carrousel LinkedIn | 1080×1080 | A | draft |
| COVER-IG | Feed Instagram | 1080×1080 | B | draft |
| STORY-01 | Story Instagram | 1080×1920 | C | draft |
| QUOTE-ZM | Feed Instagram / LinkedIn | 1080×1080 | D | draft |

**Total** : 10 assets — 7 slides carrousel + 1 cover Instagram + 1 story + 1 citation visuelle

---

## Notes generales de production

**Outils recommandes** :
- Figma (recommande) pour la mise en page finale et l'export multi-format
- Midjourney v6.1 ou Flux Dev pour la generation des fonds et elements graphiques si besoin
- DALL-E 3 via ChatGPT pour les schémas et diagrammes (meilleur rendu texte dans les images)

**Workflow suggere** :
1. Generer les fonds via Midjourney (slides 1 et 7 : dark avec grille / slides 2-6 : clair)
2. Importer dans Figma
3. Ajouter les textes en Inter Bold/Regular (disponible Google Fonts)
4. Exporter en PNG 72dpi pour web / 150dpi pour impression eventuelle
5. Pour STORY-01 : importer le visuel dans Instagram Stories et ajouter le sticker sondage natif

**Coherence transversale** :
- Les slides 1 et 7 forment une boucle visuelle (fond dark identique) — volontaire
- Les slides 2-6 sont sur fond clair (#F5F5F5) — rupture narrative assumee
- La COVER-IG reprend la slide 1 — coherence de campagne cross-platform
- La QUOTE-ZM peut etre reutilisee comme template pour les futures citations Zeyneb Madi

**Hashtags a ajouter dans les publications** (pas dans les visuels) :
`#MultiAgent` `#AutomationIA` `#MarketingIA` `#ClaudeCode` `#AIMarketing`
