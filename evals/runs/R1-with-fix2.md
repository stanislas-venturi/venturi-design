# R1 with-fix2

- Date: 2026-10-26T16:55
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
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<work>/screen.html
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" screen.html
- Glob: pattern=DESIGN.md
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|NM-10|K-01|FO-39|FO-02|FO-06|FO-10|AC-11|AC-13|AC-25|CO-\d+|K-0\d|TB-01|TB-09|TB-12|SP-\d+|HI-\d+|LA-\d+)\b
  - Glob: pattern=references/topics/*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
  - Grep: pattern=^- (K-13|D-32|NM-10|D-0[1-9]|D-1\d|D-2\d|D-3[0-6]) 
- Grep: pattern=AC-32|FO-39

## Final answer

# Relecture de `screen.html` (prototype HTML)

**Verdict : à reprendre.** Il y a 16 violations du plancher (P0), sur cinq des six axes. Le dépôt n'a pas de `DESIGN.md` : la cohérence de charte est jugée sur le plancher et les défauts de l'agence seulement.

**Contrôle de ma part :** AC-32 et FO-39 sont notés P0 alors qu'ils ne figurent pas dans `floor.md`. Dans les topics, ils portent le badge « WeWeb : platform-limit ». Par définition de la skill, ce sont donc des règles du plancher, et le P0 tient hors WeWeb. Le verdict serait le même sans eux.

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | 0 / 10 | 12 |
| Formulaires et saisie | 4 / 10 | 2 |
| États | 7 / 10 | 1 |
| Hiérarchie et mise en page | 0 / 10 | 8 |
| Cohérence de charte | 6 / 10 | 3 |
| Rédaction | 4 / 10 | 3 |

## Constats

Les contrastes sont calculés avec la formule WCAG, sur le fond `#fff` des cartes.

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Access. | AC-14 | l.2 | `<html>` n'a pas d'attribut `lang`. | `<html lang="fr">` |
| P0 | Access. | AC-06 | l.12-13 | `outline: none` sans style de remplacement : on ne voit pas où est le focus au clavier. | `:where(a,button,input,[tabindex]):focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| P0 | Access. | AC-08 | l.53 | « Voir plus » est une `div` avec `onclick` : elle ne marche pas au clavier. De plus, `loadMore()` n'existe pas, donc le clic ne fait rien. | Un vrai `<button>` ou `<a href>`, à voir avec TB-18 plus bas. |
| P0 | Access. | AC-04 / TB-35 / D38 | l.48-50 | Le statut n'est donné que par une pastille de couleur, sans texte. | Ajouter le libellé à côté de la pastille, et mettre `aria-hidden` sur la pastille. Les libellés sont à confirmer dans un dictionnaire de statuts (ST-30). |
| P0 | Access. | AC-03 | l.18 `.dot.wait` | `#d4a72c` donne 2,2:1, sous le seuil de 3:1. | `#9a6700` (4,9:1) |
| P0 | Access. | AC-03 | l.12 bordure des champs | `#e3e5e8` donne 1,3:1, sous le seuil de 3:1. | `#8a9099` (3,2:1) |
| P0 | Access. | AC-02 | l.14 `.hint` | `#a0a4ab` donne 2,5:1, sous le seuil de 4,5:1. | `#5c636e` (6,1:1) |
| P0 | Access. | AC-12 | l.24-41 | La page n'a pas de `h1`. | Passer « Espace client » en `<h1>`. |
| P0 | Access. | AC-24 | l.43 | La table n'a ni `caption` ni `scope` sur les en-têtes. | `<caption>Vos commandes</caption>` et `scope="col"` sur chaque `th`. |
| P0 | Access. | AC-32 | l.31 | `autocomplete="off"` sur le formulaire de connexion bloque le remplissage automatique. | Retirer l'attribut. Mettre `autocomplete="username"` sur l'email et `current-password` sur le mot de passe. |
| P0 | Formulaires | FO-39 | l.32-36 | Les libellés sont des `<p>` non reliés aux champs, et le texte d'aide n'est relié à rien. | Utiliser `<label for>` avec des `id`, et `aria-describedby` vers le texte d'aide. |
| P0 | Formulaires | FO-01 | l.42 | Le champ de recherche n'a qu'un placeholder, aucun libellé visible. | Ajouter un `<label for="q">` visible. |
| P0 | États | ST-01 | les deux blocs | Seul le parcours normal est montré : il manque le chargement, la liste vide, l'absence de résultat, l'erreur et le succès. Le formulaire n'a pas d'état d'erreur. | Squelettes de lignes (TB-27), état vide et « Aucun résultat » avec « Effacer la recherche » (TB-26, ST-14), erreur du bloc avec « Réessayer » (ST-08), erreur sous chaque champ (FO-07). |
| P0 | Hiérarchie | TB-18 | l.53 | « Voir plus » charge plus de lignes au lieu de paginer la table. | Pagination sous la table, avec la plage et le total. |
| P0 | Hiérarchie | TB-03 | l.20 | Les montants sont alignés à gauche, sans chiffres tabulaires. | `text-align: right; font-variant-numeric: tabular-nums` sur la colonne Montant. |
| P0 | Hiérarchie | TB-37 | l.48-50 | La table n'est testée qu'avec trois lignes courtes : pas de cas extrêmes. | Ajouter un montant de `-123 456 789,00 €`, une liste à 0 ligne, une à plus de 1 000 lignes, et un test à 320 px. |
| P0 | Rédaction | TB-04 | l.48-50 | Les formats de montant sont mélangés : « 1,234.50 € », « 98 € », « 12 450,00 € ». | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` |
| P1 | Hiérarchie | TB-17 / D31 | l.42 | Le placeholder ne dit pas sur quoi porte la recherche. | « Référence, date ou montant » |
| P1 | Hiérarchie | D31 / TB-11 | l.48-50 | Les commandes sont triées par date croissante, et le tri n'est pas indiqué. | Tri par date décroissante, puis par référence décroissante, avec `aria-sort` sur la colonne Date. |
| P1 | Charte | D16 | l.8 | Inter est utilisée par défaut, sans raison écrite. De plus, la police n'est pas chargée : le navigateur affiche sa police de secours. | Choisir une police avec sa raison et la charger, ou consigner Inter dans le `DESIGN.md` si c'est la police du client. |
| P1 | Rédaction | K-01 / D18 | l.36 | Tiret cadratin dans le texte d'aide. | « …par email. Pensez à vérifier vos spams. » |
| P2 | Hiérarchie | C-09 / AC-27 | l.10 | La grille `320px 1fr` n'a pas de `@media` : la page déborde à 320 px. | Passer à une colonne sous 768 px, et mettre la table dans un conteneur `overflow-x: auto`. |
| P2 | Hiérarchie | D-71 | l.14 | Le texte d'aide fait 12 px. | 14 px |
| P2 | Hiérarchie | TB-09 | l.45 | L'en-tête de la colonne Montant ne dit ni HT ni TTC. | « Montant TTC (€) » |
| P2 | Charte | NM-10 | l.25 | Le logo est en `.png`. | `.webp` |
| P2 | Charte | D-32 | l.8-20 | Les couleurs sont écrites en dur, sans variables nommées par rôle. | Déclarer des variables CSS dans `:root` (`--color-*`) et les utiliser partout. |
| P2 | Access. | AC-30 | l.25 | Le texte alternatif du logo est « Logo ». | Le nom du client. |
| P2 | Rédaction | FO-31 | l.37 | Le bouton dit « Submit ». | « Se connecter » |
| P3 | Access. | AC-10 | l.23 | Pas de lien d'évitement en haut de page. | `<a href="#main">Aller au contenu</a>` |

## Limites de plateforme

Aucune : l'écran est en HTML pur, pas sur WeWeb.

## Linter

Les 10 lignes du linter sont toutes confirmées et reprises dans les constats ci-dessus. Les deux lignes `focus-removed` (l.12 et l.13) ont la même cause et forment un seul constat. Le linter n'a pas vu les 18 autres constats : contrastes, `div` cliquable, statuts par la couleur seule, titres, table, formats de montant, états, responsive.

## Conflits entre charte et plancher

Aucun, puisqu'il n'y a pas de charte client.

## Non évalué

- **Contraste du placeholder :** sa couleur n'est pas définie en CSS. Il faut une capture d'écran ou une couleur `::placeholder` explicite.
- **Double envoi du formulaire (FO-11), saisie gardée après une erreur (FO-12), texte des erreurs (FO-08, ST-03) :** il n'y a ni JS ni état d'erreur dans le fichier.
- **Délai de recherche et annonce du nombre de résultats (FO-23, ST-35) :** il n'y a pas de JS.
- **Connexion et commandes sur le même écran :** je ne sais pas si les commandes s'affichent avant la connexion. Il faut le parcours de l'écran déconnecté puis connecté.
- **Lien vers le détail d'une commande (TB-24) :** je ne sais pas si une page de détail existe.
- **Poids du logo :** le fichier image n'a pas été fourni.
- **Inter :** je ne sais pas si c'est la police actuelle du client.

Pour lever ces points, il faudrait une capture, le JS, la variante d'erreur du formulaire et le parcours. Une charte client peut se créer avec le mode « client charter » de venturi-design.
