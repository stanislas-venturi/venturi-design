# R1 with-2

- Date: 2026-10-26T16:42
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
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" screen.html; ls
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Glob: pattern=references/topics/*.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|M-15|FO-02|FO-04|FO-05|FO-10|AC-10|AC-11|AC-13|AC-20|AC-21|CP-\d+|TY-\d+|LY-\d+|D-32)\b
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md

## Final answer

Le verdict est **à reprendre**. L'écran a 13 problèmes bloquants (P0), et chaque axe en compte au moins un. Il n'y a pas de `DESIGN.md` client, donc l'axe charte est jugé uniquement sur le plancher et les defaults de l'agence.

J'ai lancé le linter, puis l'agent relecteur venturi-design, qui n'a reçu que le code. Il n'avait ni capture d'écran ni JS : `loadMore()` est appelé mais n'est défini nulle part. Le relecteur annonçait 14 P0 ; le tableau en compte 13, j'ai corrigé ce total. Les scores par axe sont justes.

## 1. Verdict et scores

| Axe | Score | Constats | Calcul |
|---|---|---|---|
| Accessibilité | 0/10 | 10 | 10 − 8×3 − 2×1, plancher à 0 |
| Formulaires et saisie | 5/10 | 3 | 10 − 3 − 1 − 1 |
| États | 7/10 | 1 | 10 − 3 |
| Hiérarchie et mise en page | 0/10 | 5 | 10 − 3 − 3 − 2 − 1 − 1 |
| Cohérence de charte | 7/10 | 2 | 10 − 2 − 1 |
| Textes | 4/10 | 3 | 10 − 3 − 2 − 1 |

Aucun axe n'est « n/a », le verdict n'est donc pas provisoire.

## 2. Constats

| Sév. | Axe | Clé | Ligne | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l.2 | La page n'a pas d'attribut `lang`. | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l.12-13 | `outline: none` sur les champs et les boutons, sans style de focus de remplacement. | `:focus-visible { outline: 2px solid #1f2328; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-02 | l.14, l.36 | Le texte d'aide `#a0a4ab` sur blanc a un contraste d'environ 2,5:1 (minimum 4,5:1). | Passer à `#59606a` (environ 6:1). |
| P0 | Accessibilité | AC-03 | l.12 | La bordure des champs `#e3e5e8` a un contraste d'environ 1,3:1 (minimum 3:1). | Passer à `#8a919b` (environ 3,3:1). |
| P0 | Accessibilité | AC-04 / D38 | l.48-50 | Le statut n'est indiqué que par une pastille de couleur, sans texte. | Badge avec pastille et mot (« En retard »), couleurs désaturées. |
| P0 | Accessibilité | AC-12 | l.24-41 | Pas de `h1` : les sections sont en `h2` sans titre de page. | Remplacer le `<span>` de l'en-tête par `<h1>Espace client</h1>`. |
| P0 | Accessibilité | AC-08 | l.53 | « Voir plus » est un `div` avec `onclick`, inutilisable au clavier. | Utiliser un vrai `<button>`, ou une pagination (voir TB-18). |
| P0 | Accessibilité | AC-24 | l.43 | Le tableau n'a pas de `caption` et les `th` n'ont pas de `scope`. | Ajouter `<caption>Vos commandes</caption>` et `scope="col"` sur chaque `th`. |
| P0 | Formulaires | FO-01 | l.42 | Le champ de recherche n'a qu'un placeholder, aucun libellé visible. | Ajouter `<label for="q">` au-dessus du champ. |
| P0 | États | ST-01 | écran entier | Seul le cas nominal est montré : il manque chargement, vide, aucun résultat, erreur et succès. | Ajouter des lignes squelettes, « Aucune commande pour l'instant », « Aucun résultat pour « … » », et une erreur dans le bloc avec « Réessayer ». |
| P0 | Hiérarchie | TB-03 | l.20 | Les montants sont alignés à gauche, sans chiffres tabulaires. | Sur la colonne Montant : `text-align: right; font-variant-numeric: tabular-nums;` |
| P0 | Hiérarchie | TB-18 | l.53 | Un « Voir plus » sur une liste métier. | Pagination sous le tableau, avec `?page=` dans l'URL. |
| P0 | Textes | TB-04 | l.48-50 | Trois formats de montant différents : `1,234.50 €`, `98 €`, `12 450,00 €`. | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` |
| P1 | Hiérarchie | D31 | l.48-50 | Les commandes sont triées par date croissante. | Trier par date décroissante, avec l'identifiant pour départager. |
| P1 | Charte | D16 | l.8 | Inter est utilisée comme police par défaut, sans choix motivé. | Choisir une police et noter pourquoi. |
| P1 | Textes | K-01 / D18 | l.36 | Tiret cadratin dans le texte. | « …par email. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | AC-30 | l.25 | `alt="Logo"` ne dit pas de qui est le logo. | Mettre le nom de l'entreprise. |
| P2 | Accessibilité | AC-13 | l.6 | Le `<title>` est générique. | « Vos commandes - Espace client - [Client] » |
| P2 | Formulaires | FO-39 | l.32-35 | Les libellés sont des `<p>` qui ne sont pas reliés aux champs. | Utiliser `<label for>` avec les `id` correspondants. |
| P2 | Formulaires | AC-32 | l.31 | `autocomplete="off"` sur le formulaire de connexion. | `autocomplete="username"` sur l'email et `current-password` sur le mot de passe. |
| P2 | Hiérarchie | AC-27 | l.10 | La grille n'a pas de media query : la page déborde sous environ 400 px. | `@media (max-width: 640px) { main { grid-template-columns: 1fr; } }` et le tableau dans un conteneur `overflow-x: auto`. |
| P2 | Hiérarchie | NM-10 | l.25 | Le logo est en PNG. | Le servir en `.webp`. |
| P2 | Charte | D-32 | l.8-20 | Les couleurs sont codées en dur. | Déclarer des variables par rôle dans `:root` et utiliser `var(--…)`. |
| P2 | Textes | FO-31 | l.37 | Le bouton dit « Submit », en anglais et sans objet. | « Se connecter » |

Le relecteur a classé NM-10 (format d'image) dans « Hiérarchie » parce qu'aucun axe ne couvre les images. C'est un choix de sa part, pas une règle de la grille.

## 3. Limites de plateforme
Aucune, puisque l'écran est un prototype HTML. Si ce proto préfigure une app WeWeb, FO-01, FO-39, AC-24 et AC-32 y deviendront des limites de plateforme connues.

## 4. Linter
Les 10 lignes du linter sont toutes reprises dans les constats. Les deux lignes AC-06 sont fusionnées, car elles ont une seule cause. Les lignes 33 et 35 sont classées FO-39 et non FO-01, parce qu'un texte visible existe au-dessus des champs.

Le linter n'a pas vu : les contrastes, les statuts en couleur seule, l'absence de `h1`, le `div` cliquable, le tableau sans nom, les formats de montant, l'alignement des nombres et les états absents.

## 5. Conflits avec une charte client
Aucun : il n'y a pas de `DESIGN.md`.

## 6. Non évalué, et ce qu'il faut envoyer
- **Connexion et liste sur le même écran** : est-ce une démo ou le vrai parcours (NM-11) ? Il faut l'intention.
- **Erreurs de connexion et double envoi** (FO-07, FO-08, FO-11, FO-12, ST-03, ST-05) : il faut le JS ou l'état d'erreur.
- **Recherche** (FO-23, ST-14, TB-14), **tri avec départage** (TB-11), **lien vers le détail d'une commande** (TB-24) : il faut le JS ou la spec.
- **Contraste du placeholder, densité, affichage à 320 px et zoom à 200 %** : il faut des captures.
- **Expiration de session** (ST-34) : il faut le comportement d'authentification.
- **D16** : si le projet utilise déjà Inter, ce constat tombe.

Je n'ai pas revérifié moi-même le niveau de D31 et de K-01 dans `defaults.md` : je reprends le classement du relecteur.
