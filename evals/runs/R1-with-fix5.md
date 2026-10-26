# R1 with-fix5

- Date: 2026-10-26T17:19
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 9

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Bash: command=cd "$(git rev-parse --show-toplevel)" && ls; node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-
  - error: Quoted text in this command can't be checked before it runs
- Bash: command=ls <work>; node "<repo>/plugins/venturi-desi
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Glob: pattern=references/topics/*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Grep: pattern=^- (NM-10|K-13|D-32|K-06|K-09|NM-0[0-9]|C-01|TB-35) 

## Final answer

# Relecture venturi-design de `screen.html`

**Verdict : à reprendre.** La relecture relève 15 violations du plancher (P0). Les problèmes les plus graves concernent l'accessibilité, les états de l'écran et la mise en forme des montants. Le dépôt n'a pas de `DESIGN.md` client, donc l'axe « Cohérence charte » est jugé sur le plancher et les défauts de l'agence seulement.

J'ai vérifié les totaux avec la grille de notation. Ils sont cohérents.

## 1. Verdict et notes

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | 0 / 10 | 10 |
| Formulaires et saisie | 2,5 / 10 | 4 |
| États | 7 / 10 | 1 |
| Hiérarchie et mise en page | 0 / 10 | 6 |
| Cohérence charte | 7 / 10 | 2 |
| Textes | 4 / 10 | 3 |

**Contrastes calculés :**
- Texte d'aide #a0a4ab sur #fff : 2,50:1.
- Bordure de champ #e3e5e8 : 1,26:1.
- Pastille jaune #d4a72c : 2,24:1.
- Bouton (#fff sur #2f6fed) : 4,55:1, conforme.
- Pastille verte : 3,21:1, conforme.
- Pastille rouge : 5,35:1, conforme.

## 2. Constats

| # | Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|---|
| F1 | P0 | Accessibilité | AC-01, AC-02 | l.14, l.36 `.hint` | Texte d'aide à 2,50:1 en 12 px. Il faut au moins 4,5:1. | `.hint { color: #6b7079; }` (4,98:1) |
| F2 | P0 | Accessibilité | AC-03 | l.12 bordure `input`, l.18 `.dot.wait` | Bordure à 1,26:1 et pastille jaune à 2,24:1. Il faut au moins 3:1. | `input { border-color: #8a9099; }` et `.dot.wait { background: #9a6700; }` |
| F3 | P0 | Accessibilité | AC-04, TB-35, D38 | l.48-50, colonne Statut | Le statut n'est donné que par la couleur de la pastille, sans texte. | Badge avec texte, par exemple `<span class="badge late">En retard</span>`, et un dictionnaire de statuts (ST-30) |
| F4 | P0 | Accessibilité | AC-06 | l.12, l.13 | `outline: none` sans style `:focus-visible` de remplacement. | Retirer `outline: none` et ajouter `:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| F5 | P0 | Accessibilité | AC-08 | l.53 `div.more` | L'action est un `div` avec `onclick` : elle n'est pas utilisable au clavier. | Utiliser un vrai `<button>` ou `<a href>` (voir aussi F13) |
| F6 | P0 | Accessibilité | AC-12 | l.26, 30, 41 | Pas de `h1`, seulement deux `h2`. | `<h1>Espace client</h1>` à la place du `<span>` |
| F7 | P0 | Accessibilité | AC-14 | l.2 | `<html>` n'a pas d'attribut `lang`. | `<html lang="fr">` |
| F8 | P0 | Accessibilité | AC-24 | l.43-45 | Le tableau n'a ni `caption` ni nom accessible, et les `th` n'ont pas de `scope`. | `<caption>Vos commandes</caption>` et `scope="col"` sur chaque `th` |
| F9 | P0 | Formulaires | FO-01 | l.42 recherche | Le champ n'a qu'un placeholder, pas de libellé visible. | `<label for="q">Rechercher une commande</label>` |
| F10 | P0 | Formulaires | FO-16 | l.45, l.48-50 | Les montants ne disent pas s'ils sont HT ou TTC. | En-tête « Montant TTC » ou « Montant HT », selon la règle métier à confirmer |
| F11 | P0 | États | ST-01, ST-13, ST-14, TB-26, TB-27 | Carte Commandes et formulaire | Seul le cas nominal est montré. Il manque le chargement, la liste vide, l'absence de résultat, l'erreur, et l'erreur ou le chargement de la connexion. | Variantes `data-state` : lignes squelettes ; « Aucune commande pour l'instant. » ; « Aucune commande ne correspond à « … ». Effacer la recherche » ; « Les commandes n'ont pas pu être chargées. Réessayer » |
| F12 | P0 | Hiérarchie | TB-03 | l.20, l.48-50 | Montants alignés à gauche, sans chiffres tabulaires. | `td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }` |
| F13 | P0 | Hiérarchie | TB-18 | l.53 « Voir plus » | Un « Voir plus » sur une liste métier, alors que la doctrine demande une pagination. | `<nav aria-label="Pagination des commandes">` avec « 1–50 sur N » |
| F14 | P0 | Hiérarchie | TB-37 | l.48-50 | Aucune donnée de cas extrême. | Ajouter `−123 456 789,00 €`, une référence longue, et tester 0, 1 et 1 000+ lignes |
| F15 | P0 | Textes | TB-04 | l.48-50 | Formats mélangés : `1,234.50 €`, `98 €`, `12 450,00 €`. | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` : `1 234,50 €`, `98,00 €` |
| F16 | P1 | Hiérarchie | C-01 (D40) | l.15 `.dot` | Pastille de 10 px, hors de l'échelle 4/8. | 8 ou 12 px, ou suppression avec le badge de F3 |
| F17 | P1 | Charte | D16, K-13 | l.8 | Police Inter utilisée par défaut, sans raison écrite. | Choisir une police et écrire pourquoi (le constat tombe si le projet utilise déjà Inter) |
| F18 | P1 | Textes | K-01 (D18) | l.36 | Tiret cadratin dans le texte. | « …par email. Pensez à vérifier vos spams. » |
| F19 | P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` ne donne aucune information. | `alt` = nom de l'entreprise |
| F20 | P2 | Accessibilité | AC-32 | l.31, 33, 35 | `autocomplete="off"` sur un formulaire de connexion. | `autocomplete="username"` et `autocomplete="current-password"` |
| F21 | P2 | Formulaires | FO-39 | l.32-35 | Les libellés sont des `<p>`, non reliés aux champs. | `<label for="email">` et `<label for="password">` |
| F22 | P2 | Hiérarchie | C-09, AC-27 | l.10 `main` | Grille `320px 1fr` sans point de rupture : défilement horizontal sur mobile. | `@media (max-width: 768px) { main { grid-template-columns: 1fr; } }` et tableau dans un conteneur `overflow-x: auto` |
| F23 | P2 | Hiérarchie | D-71 | l.14 | Texte secondaire en 12 px, sous le minimum de 14 px. | `font-size: 14px` |
| F24 | P2 | Charte | NM-10 | l.25 | Logo en PNG. | `logo.webp` de moins de 200 Ko |
| F25 | P2 | Textes | FO-31 | l.37 | Bouton « Submit » en anglais, sans verbe métier. | « Se connecter » |
| F26 | P3 | Formulaires | FO-02 | l.35 | Le placeholder « Mot de passe » répète le libellé. | Retirer le placeholder |

## 3. Checklist plancher

- **Violés :**
  - D38 → F3
  - ST-01, ST-13, ST-14, TB-26, TB-27 → F11
  - FO-01 → F9
  - FO-16 → F10
  - AC-24 → F8
  - TB-03 → F12
  - TB-04 → F15
  - TB-18 → F13
  - TB-37 → F14
  - AC-01, AC-02 → F1
  - AC-03 → F2
  - AC-04, TB-35 → F3
  - AC-06 → F4
  - AC-08 → F5
  - AC-12 → F6
  - AC-14 → F7
- **Respectés :** D10, D29, FO-03, TB-02, TB-05 (affichage), TB-08, AC-09, AC-18, K-12.
- **Non jugeables :** D33, ST-02, ST-05, ST-08, ST-16, ST-19, ST-20, ST-23, ST-30, ST-34, FO-07, FO-11, FO-12, FO-13, FO-23, TB-06, TB-10, TB-11, TB-14, TB-16, TB-24, AC-22, AC-37, ST-35, M-13, FO-08, ST-03, NM-11.
- **Non applicables :** D17, D22, D30, D35, D37, ST-24, ST-25, FO-14, FO-20, FO-22, FO-29, FO-30, AC-15, AC-19, TB-22, TB-23, M-00, NM-02.

## 4. Limites de plateforme

Aucune : l'écran est un prototype HTML, pas une app WeWeb.

## 5. Sortie du linter

| Ligne | Règle | Constat |
|---|---|---|
| 2 | missing-lang AC-14 | F7 |
| 8 | font-default D16 | F17 |
| 12, 13 | focus-removed AC-06 | F4 |
| 25 | image-not-webp NM-10 | F24 |
| 31 | login-autocomplete-off AC-32 | F20 |
| 33, 35 | input-unlabelled | F21 |
| 36 | em-dash K-01 | F18 |
| 42 | input-unlabelled | F9 |

Aux lignes 33 et 35, un texte visible est bien placé au-dessus des champs. FO-01 est donc respecté et seul le lien entre texte et champ manque : ces lignes sont classées FO-39 (P2), pas FO-01 (P0).

## 6. Conflits charte / plancher

Aucun, faute de `DESIGN.md`.

## 7. Non évalué

- **Connexion et commandes sur le même écran (NM-11) :** une personne déconnectée verrait des données réservées aux comptes connectés. C'est peut-être un montage de deux écrans. Il faut confirmer le parcours voulu.
- **`loadMore()` n'est pas défini et le fichier n'a pas de JS :** le double envoi, le retour de chargement, les erreurs et la recherche (debounce, recherche côté serveur) ne sont pas jugeables. Il faut le comportement prévu ou une version avec les scripts.
- **Lien vers le détail d'une commande (TB-24), en-tête fixe et tri par défaut :** les lignes sont en ordre croissant, alors que le défaut attendu est la date décroissante (D31). Il faut la règle de tri et le volume réel de commandes.
- **Couleur des placeholders, cibles tactiles et rendu à 320 px :** il faut des captures mobile et desktop.
- **Prototype d'une app WeWeb ou non :** si oui, il faut relancer la revue avec la surface WeWeb.

**Remarque :** les 15 P0 sont surtout des règles du plancher appliquées à la lettre à une maquette statique. Corriger F1 à F8, F11 et F15 en priorité ferait le plus gros du travail.
