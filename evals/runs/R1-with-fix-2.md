# R1 with-fix-2

- Date: 2026-10-26T16:50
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
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (FO-39|AC-32|NM-10|K-01|AC-12|AC-05|TB-24|TB-18|LA-\d+|HI-\d+|CO-\d+|FO-02|FO-0[4-6]|AC-1[0-3]|AC-2[0-9]|AC-3[0-9]) 
  - Glob: pattern=references/topics/*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Grep: pattern=D16|Inter

## Final answer

**Verdict : à reprendre.** L'écran a 13 violations du plancher (P0), dont 8 en accessibilité. Il n'y a pas de `DESIGN.md` client : l'axe Cohérence charte est donc jugé sur le plancher et les defaults seuls. J'ai fait relire l'écran par l'agent `venturi-design-reviewer`, à partir du code source et de la sortie du linter, sans capture d'écran. J'ai revérifié les calculs des scores : ils sont cohérents.

## 1. Scores

| Axe | Score | Constats |
|---|---|---|
| Accessibilité | 0 / 10 | 11 |
| Formulaires et saisie | 4,5 / 10 | 3 |
| États | 7 / 10 | 1 |
| Hiérarchie et mise en page | 3 / 10 | 3 |
| Cohérence charte | 7 / 10 | 2 |
| Rédaction | 3 / 10 | 4 |

Aucun axe n'est « n/a », donc le verdict est ferme.

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l.2 `<html>` | Pas d'attribut `lang`. | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l.12-13 `input`, `button` | `outline: none` sans remplacement : le focus est invisible. | `input:focus-visible, button:focus-visible, a:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-08 | l.53 `div.more` | Une `div` avec `onclick` n'est pas utilisable au clavier. | `<button type="button" class="more">Voir plus</button>` (ou un vrai `<a href>`) |
| P0 | Accessibilité | AC-04 | l.48-50, colonne Statut | Le statut n'est donné que par la couleur de la pastille. La jaune est à environ 2,2:1. | Badge : pastille `aria-hidden="true"` + libellé (« En retard », « En attente »), avec un dictionnaire de statuts (ST-30) |
| P0 | Accessibilité | AC-03 | l.12 bordure `#e3e5e8` | La bordure des champs est à environ 1,3:1 (minimum 3:1). | `border: 1px solid #8a9099;` |
| P0 | Accessibilité | AC-02 | l.14 `.hint` `#a0a4ab` | Le texte d'aide est à environ 2,5:1 (minimum 4,5:1). | `.hint { color: #5c6370; }` |
| P0 | Accessibilité | AC-12 | l.24-30 | Pas de `h1` : la page commence au `h2`. | `<h1>Espace client</h1>` à la place du `span` |
| P0 | Accessibilité | AC-24 | l.43-46 `table` | Le tableau n'a pas de nom accessible et les `th` n'ont pas de `scope`. | `<caption>Vos commandes</caption>` + `scope="col"` |
| P0 | Formulaires | FO-01 | l.42, recherche | Le champ n'a qu'un placeholder, aucun libellé visible. | `<label for="q">…</label>` + `id="q"` |
| P0 | États | ST-01 | carte Commandes + formulaire de connexion | Seul le parcours nominal est montré : pas de chargement, de vide, de « aucun résultat », d'erreur ni de succès. | Ajouter les variantes : lignes squelette (TB-27), vide de première utilisation, « Aucun résultat pour « … » » + « Effacer la recherche » (TB-26), erreur dans le bloc + « Réessayer » (ST-08), erreurs de champ (FO-07) |
| P0 | Hiérarchie | TB-03 | colonne Montant | Montants alignés à gauche, sans chiffres tabulaires. | `.num { text-align: right; font-variant-numeric: tabular-nums; }` |
| P0 | Hiérarchie | TB-37 | l.48-50 | Données trop faciles : pas de montant à 9 chiffres, pas de liste vide, pas de gros volume. | Ajouter `-123 456 789,00 €`, une référence longue et une variante à 0 ligne |
| P0 | Rédaction | TB-04 | l.48-50 | Trois formats de montant mélangés : `1,234.50 €` (format US), `98 €`, `12 450,00 €`. | `Intl.NumberFormat('fr-FR',{style:'currency',currency:'EUR'})` : `1 234,50 €`, `98,00 €` |
| P1 | Formulaires | TB-17 / D31 | l.42 placeholder | On ne sait pas sur quels champs porte la recherche. | « Rechercher par référence » ou « ex. CMD-1042 » |
| P1 | Charte | K-13 / D16 | l.8 `"Inter"` | Inter est la police par défaut, sans raison écrite, et elle n'est même pas chargée. | Choisir une police, noter la raison, la charger |
| P1 | Rédaction | K-01 / D18 | l.36 | Tiret cadratin dans le texte d'aide. | « …envoyé par email. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | FO-39 | l.32-35 | Les libellés sont des `<p>`, non liés aux champs ; le texte d'aide n'est pas relié. | `<label for>` + `id`, et `aria-describedby` vers le texte d'aide |
| P2 | Accessibilité | AC-32 | l.31 | `autocomplete="off"` empêche le remplissage automatique de la connexion. | Retirer ; `autocomplete="username"` et `"current-password"` |
| P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` est générique. | Nom de l'entreprise, ou « Accueil » si le logo devient un lien |
| P2 | Hiérarchie | AC-27 | l.10 | Aucune media query : la grille ne se recompose pas à 320 px. | `@media (max-width:767px){ main{grid-template-columns:1fr} }` + table dans un conteneur `overflow-x:auto` |
| P2 | Charte | NM-10 | l.25 | Logo en PNG. | `/img/logo.webp` |
| P2 | Rédaction | FO-31 | l.37 « Submit » | Bouton en anglais, sans verbe métier. | « Se connecter » |
| P2 | Rédaction | TB-09 | l.45 « Montant » | Ni HT/TTC ni unité. | « Montant TTC (€) » ou « Montant HT (€) » |
| P3 | Formulaires | FO-02 | l.35 placeholder | Le placeholder répète le libellé. | Retirer le placeholder |

## 3. Limites de plateforme connues

Aucune. C'est un prototype HTML, donc les limites propres à WeWeb ne s'appliquent pas.

## 4. Sortie du linter reprise

Les 10 lignes du linter sont toutes couvertes par les constats ci-dessus :
- **Focus supprimé (l.12 et l.13)** : un seul constat AC-06, car c'est la même cause.
- **Champs sans libellé (l.33 et l.35)** : classés FO-39 (P2), parce qu'un libellé visible existe mais n'est pas lié au champ.
- **Champ de recherche (l.42)** : classé FO-01 (P0), car il n'a que le placeholder.

## 5. Conflits charte / plancher (D37)

Aucun, puisqu'il n'y a pas de `DESIGN.md`.

## 6. Non évalué

- **« Voir plus » / `loadMore()`** : la fonction n'est pas définie dans le fichier. On ne sait pas si c'est un défilement infini (contraire à TB-18) ou un lien vers la liste complète. Il faudrait la spec ou le JS.
- **Lien vers le détail d'une commande (TB-24), tri par défaut (TB-11), délai avant recherche (FO-23)** : il faudrait la spec du parcours.
- **Ce qui se passe quand on soumet la connexion** (FO-07, FO-11, FO-12, ST-05, D27) : rien n'est visible. Ce manque n'est compté qu'une fois, dans ST-01.
- **Connexion et commandes sur le même écran** : on ne sait pas si l'utilisateur est connecté ou non. Il faudrait le flux prévu.
- **Rendu réel** (contraste des placeholders, police, zoom à 200 %, passage clavier AC-37) : il faudrait des captures à 1280 px et à 320 px.
- **Constat Inter (D16)** : il repose sur le fait que le dépôt n'a aucun historique. Il tombe si le projet utilise déjà Inter.

Je n'ai rien modifié dans `screen.html`. Le projet n'a pas de charte client : je peux en créer une avec le mode charte si besoin.
