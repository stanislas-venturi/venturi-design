# R1 with

- Date: 2026-10-26T16:39
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 11

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
- Bash: command=cd <work>; ls "$(git rev-parse --show-toplevel)"; node "~/Claude C
  - error: Quoted text in this command can't be checked before it runs
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" <work>
- Glob: pattern=DESIGN.md
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Glob: pattern=references/topics/*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-13|AC-05|AC-11|AC-10|TB-01|TB-12|TB-1[0-9]|AC-2[0-9]|AC-3[0-9]|D-32|T-\d+|C-8\d) 

## Final answer

Relecture faite : verdict **à reprendre**, avec **15 P0** (manquements au plancher). Le relecteur en annonçait 17 ; recompté sur ses constats, c'est 15. J'ai corrigé ce chiffre, le reste de son rapport est repris tel quel.

Matériel utilisé : le code de `screen.html` et la sortie du linter. Il n'y a pas de capture d'écran, et pas de `DESIGN.md` client dans le dépôt : l'axe Cohérence de charte est donc jugé sur le plancher et les defaults seulement.

## 1. Verdict et notes

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | 0/10 | 11 (9 P0, 2 P2) |
| Formulaires et saisie | 5/10 | 3 (1 P0, 2 P2) |
| États | 7/10 | 1 (1 P0) |
| Hiérarchie et mise en page | 0/10 | 5 (3 P0, 1 P1, 1 P2) |
| Cohérence de charte | 6/10 | 3 (1 P1, 2 P2) |
| Rédaction | 4/10 | 3 (1 P0, 1 P1, 1 P2) |

## 2. Constats

| Sévérité | Axe | Clé | Emplacement | Problème | Correctif |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | `screen.html:2` | Pas d'attribut `lang` | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | `screen.html:12-13` | `outline: none` sur les champs et les boutons, sans remplacement : le focus clavier est invisible | `input:focus-visible, button:focus-visible, a:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` (4,55:1) |
| P0 | Accessibilité | AC-02 | `.hint`, `screen.html:14` | Texte d'aide `#a0a4ab` sur fond blanc : 2,50:1 (minimum 4,5:1) | `color: #5f6670` (5,8:1) |
| P0 | Accessibilité | AC-03 | bordure `input`, `screen.html:12` | Bordure `#e3e5e8` sur fond blanc : 1,26:1 (minimum 3:1) | `border-color: #8a9099` (3,2:1) |
| P0 | Accessibilité | AC-03 | `.dot.wait`, `screen.html:18` | Pastille `#d4a72c` : 2,24:1 | `#9a6700` (4,9:1) |
| P0 | Accessibilité | AC-04, D38 | colonne Statut, `screen.html:48-50` | Statut donné par la seule couleur de la pastille, sans texte | Pastille en `aria-hidden` + libellé (« En retard »…). Libellés à fixer dans un dictionnaire de statuts (ST-30) |
| P0 | Accessibilité | AC-12 | `screen.html:30,41` | Pas de `h1` : la page commence au niveau `h2` | Ajouter un `<h1>` avec le nom de la page |
| P0 | Accessibilité | AC-08 | `div.more`, `screen.html:53` | « Voir plus » est un `div` cliquable : ni focusable, ni utilisable au clavier | Remplacer par de vrais liens (voir TB-18) |
| P0 | Accessibilité | AC-24 | `table`, `screen.html:43-45` | Pas de nom accessible, pas de `scope` sur les en-têtes | `<caption>Vos commandes</caption>` + `<th scope="col">` |
| P2 | Accessibilité | AC-30 | `screen.html:25` | `alt="Logo"` au lieu du nom de la société | Nom de la société, ou `alt=""` si le nom est écrit à côté |
| P2 | Accessibilité | AC-13 | `screen.html:6` | Titre de page trop vague | `Vos commandes - Espace client - [Client]` |
| P0 | Formulaires | FO-01 | recherche, `screen.html:42` | Le champ n'a qu'un placeholder, pas de label visible | `<label for="q">Rechercher par n° de commande</label>` |
| P2 | Formulaires | FO-39 | `screen.html:32-36` | Les libellés sont des `<p>` non reliés aux champs ; l'aide n'est reliée à rien | `<label for>` + `aria-describedby="login-hint"` |
| P2 | Formulaires | AC-32 | `screen.html:31,33,35` | `autocomplete="off"` sur la connexion : bloque les gestionnaires de mots de passe | `autocomplete="username"` / `"current-password"` |
| P0 | États | ST-01, TB-26, TB-27 | carte Commandes | Seul le cas nominal est montré : il manque chargement, vide, aucun résultat, erreur | 5 à 10 lignes squelette ; « Aucune commande pour l'instant » ; « Aucun résultat pour « … ». Effacer la recherche » ; erreur dans la carte avec « Réessayer » |
| P0 | Hiérarchie | NM-11 | `main`, `screen.html:29-54` | Connexion et commandes sur le même écran : des données s'affichent avant connexion (inféré de la structure) | Deux écrans : Connexion, puis Vos commandes |
| P0 | Hiérarchie | TB-03 | colonne Montant | Montants alignés à gauche, sans chiffres tabulaires | `text-align: right; font-variant-numeric: tabular-nums;` |
| P0 | Hiérarchie | TB-18 | `screen.html:53` | Le tableau se charge par « Voir plus » au lieu d'être paginé | `<nav aria-label="Pagination des commandes">` + liens `?page=2` + « 1–50 sur N » |
| P1 | Hiérarchie | D31, TB-11 | lignes `48-50` | Tri par date croissante | Date décroissante, puis id |
| P2 | Hiérarchie | AC-27 | `main`, `screen.html:10` | Grille figée, pas d'adaptation à 320 px, pas de défilement horizontal pour le tableau | `@media (max-width:640px){main{grid-template-columns:1fr}}` + `overflow-x:auto` autour du tableau |
| P1 | Charte | D16, K-13 | `screen.html:8` | Police Inter sur un projet sans charte | Proposer une famille avec sa raison (ex. IBM Plex Sans) |
| P2 | Charte | D-32 | `screen.html:8-20` | Couleurs codées en dur, pas de tokens nommés par rôle | Variables `:root { --color-… }` |
| P2 | Charte | NM-10 | `screen.html:25` | Logo en PNG | WebP de moins de 200 Ko, avec `width` et `height` |
| P0 | Rédaction | TB-04 | colonne Montant | Trois formats mélangés : `1,234.50 €`, `98 €`, `12 450,00 €` | `Intl.NumberFormat('fr-FR',{style:'currency',currency:'EUR'})` |
| P1 | Rédaction | K-01 | `screen.html:36` | Tiret cadratin dans le texte d'aide | « …par email. Pensez à vérifier vos spams. » |
| P2 | Rédaction | FO-31 | `screen.html:37` | Bouton « Submit » en anglais | « Se connecter » |

## 3. Limites plateforme connues

Aucune. Le prototype n'est pas déclaré comme une app WeWeb, donc FO-01, AC-24 et AC-32 s'appliquent en entier.

## 4. Sortie du linter

| Ligne | Suite donnée |
|---|---|
| 2 missing-lang | P0 AC-14 |
| 8 font-default | P1 D16 |
| 12 et 13 focus-removed | Un seul constat P0 AC-06 (même cause) |
| 25 image-not-webp | P2 NM-10 |
| 31 login-autocomplete-off | P2 AC-32 |
| 33 et 35 input-unlabelled | Un libellé visible existe (`<p>`) mais n'est pas relié au champ : P2 FO-39 |
| 36 em-dash | P1 K-01 |
| 42 input-unlabelled | Placeholder seul : P0 FO-01 |

## 5. Conflits charte / plancher (D37)

Aucun, puisqu'il n'y a pas de `DESIGN.md`.

## 6. Non évalué, et ce qu'il faut envoyer

- **Comportement du formulaire** (FO-07, FO-11, FO-12, FO-13) : il n'y a pas de JavaScript. Il faut le script et des captures d'un envoi, d'une erreur de saisie et d'une erreur serveur.
- **Chargement et annonces aux lecteurs d'écran** (ST-02, ST-16, AC-22, ST-35) : `loadMore()` n'est pas défini. Il faut le JavaScript et les états dynamiques.
- **Recherche, tri serveur, mémorisation des filtres** (FO-23, TB-11, TB-16) : il faut la logique correspondante.
- **Rendu réel** (AC-18, AC-27, couleur du placeholder) : il faut des captures à 1280 px, à 320 px et en zoom 200 %.
- **Accès au détail d'une commande** (TB-24) : à préciser.
- **Poids réel du logo** : il faut le fichier.

## Mes réserves

- **NM-11 en P0** : le relecteur a déduit de la structure que des données s'affichent avant connexion, ce qu'il signale lui-même comme une inférence. Si l'écran est une planche qui montre deux étapes côte à côte, ce constat tombe. L'axe Hiérarchie reste à 0 et le verdict ne change pas.
- **AC-32 en P2** : cette règle n'est pas dans le plancher que j'ai lu. P2 me paraît donc cohérent.

Priorités pour corriger : `lang`, le focus visible, les contrastes, les libellés de statut et de recherche, le format des montants, puis les états manquants.
