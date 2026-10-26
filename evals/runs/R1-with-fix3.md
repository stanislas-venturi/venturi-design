# R1 with-fix3

- Date: 2026-10-26T16:59
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 10

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md" "$D/floor.md"; ls "$D/references/t
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Glob: pattern=DESIGN.md
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" <work>
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|M-15|D-32|AC-13|AC-20|AC-21|FO-02|FO-04|FO-05|FO-09|FO-10|CO-\d+|K-0\d|TB-01|TB-17|TB-19|LA-\d+|L-\d+) 
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md

## Final answer

**Verdict : à retravailler.** L'écran a 15 P0 (règles plancher violées), répartis sur 5 des 6 axes. Il n'y a pas de `DESIGN.md` client, donc l'axe Cohérence de charte est jugé sur le plancher et les defaults seulement. J'ai lancé le linter, puis l'agent `venturi-design-reviewer`. J'ai recompté les scores selon la grille : ils sont cohérents.

## 1. Verdict et scores

| Axe | Score | Constats |
|---|---|---|
| Accessibilité | 0/10 | 13 |
| Formulaires et saisie | 6/10 | 2 |
| États | 7/10 | 1 |
| Hiérarchie et mise en page | 0/10 | 6 |
| Cohérence de charte | 6/10 | 3 |
| Rédaction | 4/10 | 3 |

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l.2 `<html>` | Pas d'attribut `lang` | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l.12-13 | `outline: none` sans remplacement : le focus clavier est invisible | Retirer `outline: none` ; `:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-01 | l.14 `.hint` | `#a0a4ab` sur blanc ≈ 2,5:1 (minimum 4,5:1) | `color: #5f6368` (≈ 6:1) |
| P0 | Accessibilité | AC-03 | l.12 bordure `input` | `#e3e5e8` sur blanc ≈ 1,3:1 (minimum 3:1) | `border-color: #868c94` |
| P0 | Accessibilité | AC-03 | l.18 `.dot.wait` | `#d4a72c` sur blanc ≈ 2,2:1 | `#9a6700` |
| P0 | Accessibilité | AC-04 (TB-35, D38) | l.48-50, colonne Statut | Le statut n'est donné que par une pastille de couleur, sans libellé ; le lecteur d'écran ne lit rien | Pastille `aria-hidden` + mot du statut (« Livrée », « En retard », « En attente »), tiré d'un dictionnaire de statuts (ST-30) |
| P0 | Accessibilité | AC-08 | l.53 `div.more` | « Voir plus » est une `div` avec `onclick` : inutilisable au clavier | `<button type="button">` ou lien de pagination |
| P0 | Accessibilité | AC-12 | l.30, l.41 | Pas de `h1` | `<h1>Espace client</h1>` (à la place du `span` de la l.26) |
| P0 | Accessibilité | AC-24 | l.43-45 | Tableau sans nom accessible, `th` sans `scope` | `<caption>Vos commandes</caption>` + `scope="col"` |
| P0 | Formulaires | FO-01 | l.42 recherche | Placeholder seul, pas de libellé | `<label for="q">` visible au-dessus du champ |
| P0 | États | ST-01 (TB-26, TB-27, ST-14) | Carte commandes | Seul l'état rempli est montré | Ajouter les états chargement (lignes squelettes), vide au premier usage, aucun résultat avec bouton pour effacer, erreur dans le bloc avec « Réessayer » |
| P0 | Hiérarchie | TB-03 | l.20, colonne Montant | Montants alignés à gauche, pas de chiffres tabulaires | `text-align: right; font-variant-numeric: tabular-nums` |
| P0 | Hiérarchie | TB-18 | l.53 | « Voir plus » sur un tableau métier | Pagination « 1–50 sur N commandes » |
| P0 | Hiérarchie | TB-37 | l.48-50 | Pas de données de pire cas | Ajouter `-123 456 789,00 €`, une référence longue, une liste à 0 ligne |
| P0 | Rédaction | TB-04 | l.48-50 | Trois formats de montant : `1,234.50 €`, `98 €`, `12 450,00 €` | Format fr-FR avec 2 décimales (U+202F pour les milliers, U+00A0 avant €) |
| P1 | Hiérarchie | TB-17 (D31) | l.42 | Le placeholder ne dit pas quels champs sont cherchés | « Rechercher n° de commande, date… » |
| P1 | Hiérarchie | C-01 (D40) | l.15 `.dot` | 10 px est hors de l'échelle 4/8 | 8 px ou 12 px |
| P1 | Charte | D16 | l.8 | Inter (police par défaut) sans raison écrite | Choisir une police et noter la raison dans un futur `DESIGN.md` |
| P1 | Rédaction | K-01 (D18) | l.36 | Tiret cadratin | « …par email. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | AC-10 | Début du `body` | Pas de lien d'évitement | `<a class="skip" href="#main">Aller au contenu</a>` |
| P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` ne nomme pas l'entreprise | `alt` = nom du client |
| P2 | Accessibilité | AC-32 | l.31 | `autocomplete="off"` sur le formulaire de connexion | `autocomplete="username"` et `autocomplete="current-password"` |
| P2 | Accessibilité | D-71 | l.14 | Texte d'aide en 12 px | 14 px minimum |
| P2 | Formulaires | FO-39 | l.32-35 | Libellés en `<p>`, pas reliés aux champs ; l'aide n'est pas reliée non plus | `<label for>` + `aria-describedby` vers l'aide |
| P2 | Hiérarchie | C-09 | l.10 | Grille `320px 1fr` sans point de rupture : débordement sous ~400 px | `@media (max-width:768px){ main{grid-template-columns:1fr} }` |
| P2 | Charte | NM-10 | l.25 | Logo en PNG | WebP de moins de 200 Ko |
| P2 | Charte | D-32 | l.8-18 | Couleurs en hexa en dur, sans tokens | Variables `:root` nommées par rôle |
| P2 | Rédaction | FO-31 | l.37 | Bouton « Submit » (en anglais, sans verbe métier) | « Se connecter » |

## 3. Limites de plateforme connues
Aucune. La surface est en HTML, pas en WeWeb, donc FO-01, AC-24 et les autres règles gardent leur niveau plancher.

## 4. Sortie du linter reprise
Les 10 lignes du linter sont toutes reprises dans les constats :
- AC-14 (P0) ;
- D16 (P1) ;
- AC-06 sur les l.12 et 13 : une seule cause, donc un seul P0 ;
- NM-10 (P2) ;
- AC-32 (P2) ;
- champs sans label l.33 et l.35 : FO-39 (P2), car un texte visible existe mais n'est pas relié ;
- champ sans label l.42 : FO-01 (P0), placeholder seul ;
- K-01 (P1).

## 5. Conflits charte / plancher (D37)
Aucun, faute de charte client.

## 6. Non évalué (pièces à envoyer pour juger)
- **Erreurs du login** (FO-07/08/12, ST-03/05) : il n'y a pas de variante d'erreur dans le fichier.
- **Bouton pendant l'envoi** (FO-11) : l'état de chargement n'est pas montré.
- **`loadMore()`** : la fonction n'est pas définie dans le fichier.
- **Tri par défaut** (TB-11) et **accès au détail d'une commande** (TB-24) : non visibles dans le fichier.
- **Contraste du placeholder** (AC-02) et **passe clavier/zoom** (AC-37) : il faut des captures à 200 % et à 320 px.
- **Inter** : si le client utilise déjà Inter, le constat D16 tombe. À confirmer.
- **Cible WeWeb** : si ce prototype préfigure une app WeWeb, il faut ajouter la grille WeWeb.
- **Login et commandes sur le même écran** (NM-11) : je ne sais pas si c'est un montage de démonstration ou une erreur de parcours.

Les ratios de contraste sont des calculs approximatifs de l'agent. J'en ai revérifié deux (`.hint` et `.dot.wait`), ils tiennent.

Pour faire tomber la majorité des P0 :
- ajouter `lang` et un `h1` ;
- rendre le focus visible ;
- mettre de vrais labels sur les champs ;
- ajouter un libellé de statut à côté de chaque pastille ;
- aligner et formater les montants en fr-FR.
