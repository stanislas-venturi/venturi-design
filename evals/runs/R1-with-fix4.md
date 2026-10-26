# R1 with-fix4

- Date: 2026-10-26T17:04
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 9

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md" "$D/floor.md"; ls "$D/references/t
  - error: Quoted text in this command can't be checked before it runs
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Bash: command=ls -a && node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" screen.html
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|D-32|M-15|FO-02|FO-05|FO-06|FO-09|FO-10|FO-04|FO-15|FO-31|FO-32|K-0[2-9]|L-\d+|LY-\d+|H-\d+)\b
  - Glob: pattern=*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md

## Final answer

Écran **à reprendre** : 13 constats P0, sur 27 au total. Relecture faite avec la doctrine venturi-design à partir du code de `screen.html` et de la sortie du linter. Je n'ai pas de capture, donc tout ce qui dépend du rendu réel est classé en « Non évalué ». Je n'ai rien modifié dans le fichier.

## 1. Verdict et scores

**Verdict : à reprendre.** Le dépôt n'a pas de `DESIGN.md` client, donc l'axe Cohérence de charte est jugé sur le plancher et les defaults seulement.

| Axe | Score | Constats |
|---|---|---|
| Accessibilité | 0 / 10 | 10 |
| Formulaires et saisie | 5,5 / 10 | 3 |
| États | 7 / 10 | 1 |
| Hiérarchie et mise en page | 0 / 10 | 6 |
| Cohérence de charte | 4 / 10 | 4 |
| Rédaction | 4 / 10 | 3 |

Aucun axe n'est « n/a », donc le verdict n'est pas provisoire.

## 2. Constats

| Sév. | Axe | Clé | Où | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-01 | l.14 `.hint`, l.36 | Le texte d'aide `#a0a4ab` sur blanc, en 12 px, est à 2,5:1 au lieu de 4,5:1. | `.hint { color: #6e7781; }` |
| P0 | Accessibilité | AC-03 | l.12 `input` | La bordure des champs `#e3e5e8` est à 1,26:1 au lieu de 3:1. | `border: 1px solid #6e7781` |
| P0 | Accessibilité | AC-04 (TB-35, D38) | l.48-50, colonne Statut | Le statut n'est donné que par une pastille de couleur, sans mot. L'ambre est à 2,2:1. | Badge avec texte (`En retard`…), texte foncé de la même teinte à 4,5:1 ou plus. |
| P0 | Accessibilité | AC-06 | l.12-13 | `outline: none` sur les champs et le bouton, sans remplacement. | `:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-08 | l.53 `.more` | « Voir plus » est une `div` avec `onclick`, inaccessible au clavier. | `<button type="button">Voir plus</button>` |
| P0 | Accessibilité | AC-12 | l.26, 30, 41 | La page n'a pas de `h1` : « Espace client » est un `span`. | `<h1>Espace client</h1>` |
| P0 | Accessibilité | AC-14 | l.2 | La balise `<html>` n'a pas d'attribut `lang`. | `<html lang="fr">` |
| P0 | Accessibilité | AC-24 | l.43-46 | Le tableau n'a pas de nom accessible, et les `th` n'ont pas de `scope`. | `<caption>Vos commandes</caption>` + `scope="col"` |
| P0 | Formulaires | FO-01 | l.42 | La recherche n'a qu'un placeholder, sans libellé visible. | `<label for="q">` visible, placeholder `ex. CMD-1042` |
| P0 | États | ST-01 | tout l'écran | Seul le cas normal est montré. Il manque chargement, liste vide, aucun résultat, erreur de bloc, erreur de connexion et succès. | Ajouter ces variantes : lignes squelettes, « Aucune commande pour l'instant », « Aucun résultat pour … Effacer la recherche », erreur dans la carte + « Réessayer », erreurs sous les champs de connexion, bouton en chargement. |
| P0 | Hiérarchie | TB-03 | l.20, colonne Montant | Les montants sont alignés à gauche, sans chiffres tabulaires. | Aligner la colonne 3 à droite + `font-variant-numeric: tabular-nums` |
| P0 | Hiérarchie | TB-37 | l.48-50 | Données trop faciles : 3 lignes courtes, aucun cas extrême. | Ajouter une ligne à `123 456 789,00 €`, une référence longue, et la variante liste vide. |
| P0 | Rédaction | TB-04 | l.48-50 | Montants dans trois formats : `1,234.50 €` (anglais), `98 €`, `12 450,00 €`. | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` |
| P1 | Hiérarchie | B-01 (D6, D39) | l.13 | Le bouton n'a aucun état survol, pressé, désactivé ou chargement. | `:hover` plus foncé, `:active`, `aria-busy` pendant l'envoi |
| P1 | Charte | K-13 (D16) | l.8 | Inter est choisi sans raison écrite, et il n'est même pas chargé. | Choisir une police, la justifier et la charger, ou consigner Inter dans le `DESIGN.md`. |
| P1 | Charte | D3 | l.12-13 | Les champs et le bouton n'héritent pas de la police : deux familles s'affichent. | `input, button { font: inherit; }` |
| P1 | Rédaction | K-01 (D18) | l.36 | Tiret cadratin dans le texte d'aide. | « … par email. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | AC-32 | l.31-35 | `autocomplete="off"` sur la connexion bloque les gestionnaires de mots de passe. | `autocomplete="username"` / `"current-password"` |
| P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` est générique. | Mettre le nom du client dans `alt`. |
| P2 | Formulaires | FO-39 | l.32-36 | Les libellés sont des `<p>` sans lien avec les champs, et l'aide n'est pas reliée. | `<label for>` + `aria-describedby="login-hint"` |
| P2 | Hiérarchie | C-09 (AC-27, TB-31) | l.10 | La grille `320px 1fr` n'a pas de media query et déborde à 375 px de large. | `@media (max-width:768px){ main{grid-template-columns:1fr} }` + tableau dans un conteneur `overflow-x:auto` |
| P2 | Hiérarchie | TB-09 | l.45 | « Montant » ne dit pas HT ou TTC, et le € est répété dans chaque cellule. | En-tête « Montant TTC (€) » (HT ou TTC à confirmer) |
| P2 | Charte | D-32 | l.8-20 | Les couleurs sont écrites en dur, sans variables nommées par rôle. | Variables `:root { --color-… }` utilisées partout |
| P2 | Charte | NM-10 | l.25 | Le logo est en `.png`. | Servir `/img/logo.webp` |
| P2 | Rédaction | FO-31 | l.37 | Bouton « Submit » : en anglais et vague. | « Se connecter » |
| P3 | Formulaires | FO-02 | l.35 | Le placeholder « Mot de passe » répète le libellé. | Le supprimer. |
| P3 | Hiérarchie | C-03 | l.12 | Avec `width:100%` et la taille de boîte par défaut, les champs dépassent d'environ 18 px. | `box-sizing: border-box` |

## 3. Limites de plateforme connues
Aucune : c'est du HTML, pas du WeWeb.

## 4. Sortie du linter reprise
- **Classées P0 :**
  - AC-14 (l.2) ;
  - AC-06 (l.12-13, regroupées en un seul constat) ;
  - FO-01 (l.42).
- **Classées P1 :**
  - D16 (l.8) ;
  - K-01 (l.36).
- **Classées P2 :**
  - NM-10 (l.25) ;
  - AC-32 (l.31) ;
  - FO-39 (l.33 et l.35 : il y a un libellé visible, mais il n'est pas relié au champ).

## 5. Conflits entre charte et plancher (D37)
Aucun, puisqu'il n'y a pas de charte client.

## 6. Non évalué
| Règle | Ce qui manque pour juger |
|---|---|
| AC-02 (placeholders) | Le placeholder a la couleur par défaut du navigateur : il faut une capture ou une couleur définie. |
| FO-07/08/09/11/12/13, ST-03/05, FO-30, ST-23 | Aucun comportement d'erreur, d'envoi ou de succès : il faut d'abord ajouter les états. |
| ST-02/08/16, TB-27 | Comportement au chargement inconnu. |
| TB-18 | `loadMore()` n'est défini nulle part, donc un clic sur « Voir plus » provoque une erreur JS. On ne sait pas si c'est une pagination ou un ajout de lignes : il faut préciser ce qui est voulu. |
| TB-11 (D31) | Les lignes sont triées par date croissante, alors que la règle de l'agence est le tri décroissant. Le tri voulu n'est pas indiqué. |
| TB-06, TB-24 | Il faut le volume réel des commandes et savoir s'il existe une page de détail. |
| FO-23, TB-17, AC-22, ST-35 | La recherche n'a aucun comportement défini. |
| ST-34, AC-37, AC-27 | Demandent un rendu réel et une passe manuelle au clavier et en zoom à 200 %. |
| M-13 | Appareils visés inconnus (mobile tactile ou non). |
| NM-11 | La connexion et la liste des commandes s'affichent en même temps : on ne sait pas si l'écran est avant ou après connexion. |
| K-13 | Le constat P1 sur la police disparaît si Inter est déjà la police du client. |

**Points à corriger en premier :** focus visible, `lang="fr"`, un `h1`, statuts écrits en toutes lettres, montants au format français, et un vrai bouton à la place de la `div` « Voir plus ». Le dépôt n'a pas de `DESIGN.md` : je peux lancer le mode charte client si vous voulez en créer un.
