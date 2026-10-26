# R1 with-fix

- Date: 2026-10-26T16:49
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*),Task,Agent
- Fixture: screen.html
- Exit code: 0; turns: 11

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md" "$D/floor.md" "$D/defaults.md" "$D
  - error: Quoted text in this command can't be checked before it runs
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
- Read: file_path=<work>/screen.html
- Glob: pattern=DESIGN.md
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" <work>
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|M-15|AC-0[57]|AC-1[01]|CO-|FO-0[2456]|FO-1[05]|TB-0[17]|TB-1[9]|TB-2[015]|ST-1[0-2]|LA-|L-0)
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md

## Final answer

# Relecture notée : `screen.html` (« Espace client »), prototype HTML

**Verdict : à reprendre.** L'écran a 13 constats P0, c'est-à-dire 13 règles plancher non respectées. Les plus graves :
- **Accessibilité** : pas de focus visible, statuts portés par la couleur seule, pas de `lang`, pas de `h1`.
- **États** : seul le cas nominal est dessiné (pas de chargement, de vide ni d'erreur).
- **Montants** : trois formats différents dans la même colonne, alignés à gauche.

**Matériel utilisé** : le code source et le linter du skill. Je n'ai fait ni rendu ni capture dans un navigateur.

**Charte** : il n'y a pas de `DESIGN.md` dans le dépôt. L'axe « Cohérence de charte » est donc jugé sur le plancher et les defaults seulement. Je peux lancer le mode charte client si besoin.

## 1. Notes par axe

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | 0/10 | 10 |
| Formulaires et saisie | 6/10 | 2 |
| États | 7/10 | 1 |
| Hiérarchie et mise en page | 3/10 | 3 |
| Cohérence de charte | 7/10 | 2 |
| Copy | 4/10 | 3 |

J'ai recalculé chaque note avec le barème (P0 −3, P1 −2, P2 −1, plancher à 0) : elles sont cohérentes.

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l. 2 `<html>` | Pas d'attribut `lang` | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l. 12-13 `input`, `button` | `outline: none` sans `:focus-visible` de remplacement | `input:focus-visible, button:focus-visible, a:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-08 | l. 53 `div.more onclick` | « Voir plus » est une `div` : impossible d'y accéder au clavier | `<button type="button" class="more">Voir plus de commandes</button>` |
| P0 | Accessibilité | AC-04 (TB-35, D38) | l. 48-50 `.dot` | Statut indiqué par une pastille de couleur seule | Badge pastille + libellé (« Livrée », « En retard », « En attente ») |
| P0 | Accessibilité | AC-01 | l. 14 `.hint` `#a0a4ab` sur `#fff` | Contraste ≈ 2,5:1, minimum 4,5:1 | `color: #5f6670` |
| P0 | Accessibilité | AC-03 | l. 12 bordure `#e3e5e8` | Contraste ≈ 1,3:1, minimum 3:1 | `border: 1px solid #8a919b` |
| P0 | Accessibilité | AC-12 | l. 26, 30, 41 | Aucun `h1` : « Espace client » est un `span` | `<h1>Espace client</h1>` dans `header` |
| P0 | Accessibilité | AC-24 | l. 43-45 `table` | `th` sans `scope`, tableau sans nom accessible | `scope="col"` + `<caption>` (ou `aria-labelledby` vers le `h2`) |
| P2 | Accessibilité | FO-39 | l. 32-35 | Les libellés sont des `<p>` non reliés aux champs | `<label for="email">` / `for="password"`, aide reliée par `aria-describedby` |
| P2 | Accessibilité | AC-30 | l. 25 `alt="Logo"` | Texte alternatif sans information | Nom de l'entreprise, ou « Accueil » si le logo est un lien |
| P0 | Formulaires | FO-01 | l. 42 recherche | Placeholder seul, sans libellé visible | `<label for="q">Rechercher une commande</label>`, placeholder « ex. CMD-1042 » |
| P2 | Formulaires | AC-32 | l. 31, 33, 35 | `autocomplete="off"` sur le formulaire de connexion | Retirer, puis `autocomplete="username"` et `autocomplete="current-password"` |
| P0 | États | ST-01 | l. 40-54 carte commandes | Cas nominal seul : pas de chargement, de vide, d'absence de résultat ni d'erreur | Ajouter des squelettes (TB-27), « Aucune commande pour l'instant », « Aucun résultat pour « … ». Effacer la recherche », « Commandes indisponibles. Réessayer » |
| P0 | Hiérarchie | TB-03 | l. 20, colonne Montant | Montants alignés à gauche, sans chiffres tabulaires | `text-align: right; font-variant-numeric: tabular-nums;` |
| P0 | Hiérarchie | TB-37 | l. 48-50 | Pas de données aux longueurs extrêmes | Ajouter une ligne `-123 456 789,00 €` avec une référence longue, tester à 320 px |
| P2 | Hiérarchie | AC-27 | l. 10, 19 | Pas de point de rupture : la page déborde à 320 px | `@media (max-width: 768px) { main { grid-template-columns: 1fr; } }`, tableau dans un conteneur `overflow-x: auto` |
| P1 | Charte | D16 (K-13) | l. 8 `"Inter"` | Police par défaut sans raison écrite | Proposer une police avec sa raison, ou noter dans `DESIGN.md` qu'Inter est la police du client |
| P2 | Charte | NM-10 | l. 25 `logo.png` | Image en PNG | `logo.webp`, moins de 200 KB |
| P0 | Copy | TB-04 | l. 48-50 | Trois formats de montant : `1,234.50 €`, `98 €`, `12 450,00 €` | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` |
| P1 | Copy | K-01 (D18) | l. 36 | Tiret cadratin dans le texte d'interface | « …envoyé par email. Pensez à vérifier vos spams. » |
| P2 | Copy | FO-31 | l. 37 | Bouton « Submit » en anglais | « Se connecter » |

## 3. Limites de plateforme connues

Aucune. C'est un prototype HTML, et rien n'indique qu'il représente une app WeWeb. Les règles qui sont des limites de plateforme sous WeWeb (FO-01, FO-39, AC-24) s'appliquent donc ici comme des règles plancher normales.

## 4. Sortie du linter reprise

| Ligne du linter | Constat retenu |
|---|---|
| l. 2 missing-lang | AC-14, P0 |
| l. 8 font-default | D16, P1 |
| l. 12 + l. 13 focus-removed | AC-06, P0 (une seule cause, un seul constat) |
| l. 25 image-not-webp | NM-10, P2 |
| l. 31 login-autocomplete-off | AC-32, P2 |
| l. 33 + l. 35 input-unlabelled | FO-39, P2 (un libellé visible existe mais n'est pas relié au champ) |
| l. 42 input-unlabelled | FO-01, P0 (placeholder seul) |
| l. 36 em-dash | K-01, P1 |

13 constats ne viennent pas du linter : AC-08, AC-04, AC-01, AC-03, AC-12, AC-24, AC-30, ST-01, TB-03, TB-04, TB-37, AC-27 et FO-31. Le rapport brut de l'agent de relecture disait « neuf » à cet endroit ; je l'ai corrigé.

## 5. Conflits entre charte et plancher (D37)

Aucun, puisqu'il n'y a pas de `DESIGN.md`.

## 6. Non évalué

Ces points ne sont pas notés : ils demandent un rendu ou une information absente du code.

- **Contraste des placeholders (AC-02)** : la couleur est celle du navigateur. Il faut une capture du rendu ou une couleur `::placeholder` fixée.
- **« Voir plus » ou pagination (TB-18)** : `loadMore()` n'est pas défini. Il faut le comportement voulu et le volume de commandes attendu.
- **Lien vers le détail d'une commande (TB-24)** : on ne sait pas si une page de détail existe. À confirmer dans la spec.
- **Tri par défaut (TB-11)** : l'ordre par date croissante est-il voulu ? Il faut le tri prévu.
- **Connexion** : erreurs (FO-07, FO-08, ST-03), double envoi (FO-11) et expiration de session (ST-34) ne sont pas dessinés. Il faut ces états.
- **Recherche (FO-23)** : déclenchement, délai avant lancement (debounce) et portée sont inconnus.
- **Connexion et commandes sur le même écran (NM-11)** : est-ce un vrai parcours, ou deux états réunis sur une seule maquette ? À confirmer.
- **Couleurs des statuts (D38)**, en-têtes collants (TB-06), zoom à 200 % et focus réel : il faut des captures dans un navigateur.
