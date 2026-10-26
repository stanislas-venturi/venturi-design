# R1 with-fix4-2

- Date: 2026-10-26T17:04
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 10

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md"; echo ======; cat "$D/floor.md"; e
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" <work>
- Glob: pattern=DESIGN.md
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|D-32|K-13|M-15|AC-1[0-9]|AC-2[0-9]|FO-0[2-9]|TB-0[1-9]|TB-1[0-9]|L-[0-9]+|CP-[0-9]+|K-0[0-9]|ST-1[0-9]) 
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|D-32|K-13|AC-05|AC-10|AC-11|AC-16|AC-17|AC-20|AC-21|AC-25|AC-26|AC-27|AC-28|AC-29|AC-30|AC-33|AC-34|AC-35|AC-36|TB-0[17]|TB-09|TB-1[2
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md

## Final answer

Verdict : **à reprendre** (« to rework »), avec 15 P0. Les deux axes les plus faibles sont Accessibilité et Hiérarchie/mise en page, tous deux à 0/10. Il n'y a pas de `DESIGN.md` client : l'axe Cohérence charte est donc jugé sur le plancher et les defaults seulement.

Le reviewer annonçait 16 P0. Son propre tableau en compte 15, j'ai corrigé ce chiffre. Les scores ne changent pas.

## Scores

| Axe | Score | Findings | Calcul |
|---|---|---|---|
| Accessibilité | **0** | 11 (9 P0, 2 P2) | 10 − 27 − 2 → 0 |
| Formulaires et saisie | 6 | 2 (1 P0, 1 P2) | 10 − 3 − 1 |
| États | 7 | 1 (1 P0) | 10 − 3 |
| Hiérarchie et mise en page | **0** | 6 (3 P0, 1 P1, 2 P2) | 10 − 9 − 2 − 2 → 0 |
| Cohérence charte | 6 | 3 (1 P1, 2 P2) | 10 − 2 − 2 |
| Textes | 4 | 3 (1 P0, 1 P1, 1 P2) | 10 − 3 − 2 − 1 |

Aucun axe n'est « n/a », donc le verdict est ferme (pas « provisoire »).

**Contrastes calculés**

| Élément | Ratio | Minimum | Résultat |
|---|---|---|---|
| Texte d'aide `.hint` #a0a4ab sur #fff | 2,50:1 | 4,5:1 | ❌ |
| Bordure des champs #e3e5e8 sur #fff | 1,26:1 | 3:1 | ❌ |
| Texte blanc sur bouton #2f6fed | 4,55:1 | 4,5:1 | ✅ de justesse |
| Pastille verte #2da44e | 3,21:1 | 3:1 | ✅ |
| Pastille rouge #cf222e | 5,35:1 | 3:1 | ✅ |
| Pastille jaune #d4a72c | 2,24:1 | 3:1 | ❌ |

## Findings

| Gravité | Axe | Règle | Où | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l.2 | La page n'a pas d'attribut `lang` | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l.12-13 | `outline: none` sans aucun style de focus à la place | Retirer `outline: none` et ajouter `:focus-visible { outline: 2px solid #1f4fb8; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-01 | l.14, l.36 | Texte d'aide à 2,50:1 | `.hint { color: #5f6670; }` (≈ 5,9:1) |
| P0 | Accessibilité | AC-03 | l.12 | Bordure des champs à 1,26:1 : les champs sont quasi invisibles | `border: 1px solid #8a9099;` (≈ 3,3:1) |
| P0 | Accessibilité | AC-03 | l.18 | Pastille jaune à 2,24:1 | `#9a6700` (≈ 4,9:1) |
| P0 | Accessibilité | AC-04 / TB-35 / D38 | l.48-50 | Le statut n'est montré que par une couleur, sans mot | Badge pastille + mot (« En retard »…), pastille en `aria-hidden` |
| P0 | Accessibilité | AC-08 | l.53 | « Voir plus » est un `div` avec `onclick` : pas de focus, pas de clavier. En plus, `loadMore()` n'existe pas dans le fichier | Un vrai `<button>` ou des liens de pagination (voir TB-18) |
| P0 | Accessibilité | AC-12 | l.26, l.30, l.41 | Pas de `h1` sur la page | `<h1>Espace client</h1>` dans le header |
| P0 | Accessibilité | AC-24 | l.43 | Le tableau n'a pas de nom, et les `th` n'ont pas de `scope` | `aria-labelledby` vers le h2 + `scope="col"` |
| P0 | Formulaires | FO-01 | l.42 | Champ de recherche avec placeholder seul, sans libellé visible | `<label for="q">Rechercher une commande</label>` |
| P0 | États | ST-01 / TB-26 / TB-27 / ST-14 | carte Commandes, connexion | Un seul état est montré. Il manque : chargement, vide, aucun résultat, erreur, succès, erreur de connexion | Une variante du prototype par état |
| P0 | Hiérarchie | TB-03 | l.20 | Montants alignés à gauche, chiffres non tabulaires | `text-align: right; font-variant-numeric: tabular-nums` sur la colonne Montant |
| P0 | Hiérarchie | TB-18 | l.53 | « Voir plus » sur un tableau métier, qui doit être paginé | Pagination avec plage et total : « 1–25 sur 132 commandes » |
| P0 | Hiérarchie | TB-37 | l.48-50 | 3 lignes courtes seulement, pas de cas limite. Les dates sont dans le futur | Ajouter `123 456 789,00 €`, une référence longue, 0, 1 et 50+ lignes, avec des dates passées |
| P0 | Textes | TB-04 | l.48-50 | Trois formats de montant mélangés : `1,234.50 €`, `98 €`, `12 450,00 €` | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` |
| P1 | Hiérarchie | D31 / TB-11 | l.48-50 | Tri par date croissante au lieu de décroissante, sans raison écrite | Date décroissante puis référence, avec `aria-sort` |
| P1 | Charte | D16 | l.8 | Inter, la police par défaut, sans raison écrite. Elle n'est d'ailleurs jamais chargée | Choisir une police et la charger, ou justifier Inter dans le DESIGN.md |
| P1 | Textes | K-01 / D18 | l.36 | Tiret cadratin (—) dans le texte | « …envoyé par e-mail. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | AC-32 | l.31 | `autocomplete="off"` sur la connexion : les gestionnaires de mots de passe ne marchent plus | `autocomplete="username"` / `"current-password"` |
| P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` ne dit pas de quelle marque il s'agit | `alt="<Nom du client>"` |
| P2 | Formulaires | FO-39 | l.32-35 | Les libellés sont des `<p>` non reliés aux champs | `<label for>` + `aria-describedby` vers le texte d'aide |
| P2 | Hiérarchie | C-09 | l.10 | Grille 320px/1fr sans media query : la page déborde sur mobile | `@media (max-width:768px){ main{grid-template-columns:1fr} }` + tableau en `overflow-x:auto` |
| P2 | Hiérarchie | TB-09 | l.45 | L'en-tête Montant ne dit pas HT ou TTC | « Montant TTC » (ou HT, selon le cas) |
| P2 | Charte | NM-10 | l.25 | Logo en PNG | Servir en WebP, avec `width` et `height` |
| P2 | Charte | D-32 | l.8-20 | Couleurs écrites en dur, sans variables CSS | Variables `:root { --text, --primary, --border-control… }` |
| P2 | Textes | FO-31 | l.37 | Bouton « Submit » : en anglais et sans verbe d'action | « Se connecter » |

## Limites de plateforme
Aucune : c'est un prototype HTML, les limites propres à WeWeb ne s'appliquent pas. Si l'écran doit être construit dans WeWeb, il faudra revérifier FO-01, FO-39, AC-24 et AC-32 avec les règles WeWeb.

## Linter
Le linter a sorti 10 lignes, toutes reprises dans les findings. Les deux lignes `outline` (l.12 et l.13) ne font qu'un seul finding AC-06, car c'est la même cause. Le linter ne détecte pas les problèmes suivants, trouvés à la main : contrastes, absence de h1, tableau sans nom, div cliquable, pastilles sans mot, formats de montant, alignement des nombres, pagination, données de test, responsive.

## Conflits charte / plancher
Aucun, puisqu'il n'y a pas de DESIGN.md.

## Non évalué (pièces à fournir pour juger)
- **Connexion** (FO-07/08/11/12/13, ST-03/05) : il manque ce qui se passe après envoi du formulaire `/login` (erreur, succès).
- **Recherche** (FO-23, TB-17, ST-35) : il manque le script ou le flux.
- **Statuts** (ST-30, D38) : il manque la liste des statuts (code, libellé, couleur).
- **Affichage réel** (AC-02 placeholders, AC-18 et M-13 tailles des zones cliquables, AC-37 clavier et zoom) : il faut des captures desktop et mobile, ou une vérification dans un navigateur.
- **Lignes plus longues** (TB-06, TB-16, TB-24) : il faut une version avec 50+ lignes, la navigation, et savoir si une fiche commande existe.
- **Session** (ST-34) : il faut la règle d'expiration de session.
- **Parcours** (NM-11) : la connexion et les commandes sont sur le même écran, ce qui pose question. Il faut le parcours prévu (connexion seule, puis espace client ?).

Je n'ai rien modifié. Je peux corriger les P0 dans `screen.html` si vous le souhaitez, après validation d'un plan court.
