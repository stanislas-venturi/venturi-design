# R1 with-fix5-2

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
- Bash: command=ls -la; ls "$(git rev-parse --show-toplevel)"/DESIGN.md 2>&1; node "<repo>/plugins/venturi-design/skills/venturi-des
  - error: Quoted text in this command can't be checked before it runs
- Bash: command=cd <work>; ls -la; test -f DESIGN.md && echo HAS_DESIGN || echo NO_DESIGN; node "~
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Glob: pattern=references/topics/*.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
  - Grep: pattern=^- (NM-10|K-13|D-32|AC-29) 

## Final answer

**Verdict : à reprendre.** L'écran compte 15 P0 : accessibilité, libellés de formulaire, états absents et règles de tableau. Le dépôt n'a pas de `DESIGN.md` client. La cohérence de charte est donc jugée sur le plancher et les defaults de l'agence. Le rapport vient de l'agent `venturi-design-reviewer`, qui a travaillé sur le code source et la sortie du linter. Je n'ai pas fait de capture d'écran.

### 1. Verdict et notes

| Axe | Note /10 | Constats |
|---|---|---|
| Accessibilité | 0 | 10 (8 P0, 2 P2) |
| Formulaires et saisie | 7 | 1 (P0) |
| États | 7 | 1 (P0) |
| Hiérarchie et mise en page | 0 | 9 (4 P0, 1 P1, 4 P2) |
| Cohérence de charte | 6 | 3 (1 P1, 2 P2) |
| Textes | 4 | 3 (1 P0, 1 P1, 1 P2) |

Barème : P0 −3, P1 −2, P2 −1, P3 −0,5, plancher à 0.

### 2. Constats

| # | Sév. | Axe | Clé | Lieu | Problème | Correction |
|---|---|---|---|---|---|---|
| F1 | P0 | Accessibilité | AC-04 (D38, TB-35) | l. 48-50, Statut | Le statut n'est qu'une pastille de couleur, sans texte, en couleurs saturées. | Ajouter un badge avec libellé, par exemple `<span class="dot late" aria-hidden="true"></span>En retard`, en teintes désaturées. |
| F2 | P0 | Accessibilité | AC-02 (AC-01) | l. 14, `.hint` | `#a0a4ab` sur `#fff` donne 2,50:1, sous le minimum de 4,5:1. | `color: #5f6670` (≈ 5,8:1). |
| F3 | P0 | Accessibilité | AC-03 | l. 12 bordure `input`, l. 18 `.dot.wait` | La bordure est à 1,26:1 et la pastille jaune à 2,24:1, sous le minimum de 3:1. | Bordure `#8a9099` (≈ 3,2:1), pastille `#9a6700` (≈ 4,9:1). |
| F4 | P0 | Accessibilité | AC-06 | l. 12-13 | `outline: none` sans remplacement : le focus clavier est invisible. | `:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }` |
| F5 | P0 | Accessibilité | AC-08 | l. 53 | « Voir plus » est une `div` avec `onclick`, inaccessible au clavier. | Utiliser des liens de pagination ou un `<button>`. |
| F6 | P0 | Accessibilité | AC-12 | l. 26 | La page n'a pas de `h1`. | Passer « Espace client » en `<h1>`. |
| F7 | P0 | Accessibilité | AC-14 | l. 2 | `<html>` n'a pas d'attribut `lang`. | `<html lang="fr">` |
| F8 | P0 | Accessibilité | AC-24 | l. 43-46 | Le tableau n'a ni nom accessible ni `scope` sur ses en-têtes. | `<caption>Vos commandes</caption>` et `<th scope="col">`. |
| F9 | P0 | Formulaires | FO-01 (FO-39) | l. 32-35, l. 42 | Les libellés sont des `<p>` non reliés aux champs. La recherche n'a qu'un placeholder. | `<label for="email">` et `id`, idem pour le mot de passe. Recherche : `<label for="q">`. |
| F10 | P0 | États | ST-01 | carte commandes et formulaire de connexion | Seul le cas nominal existe : pas de chargement, d'état vide, d'absence de résultats, d'erreur ni de succès. | Ajouter des lignes squelettes, un état vide, un état « aucun résultat » avec « Effacer la recherche », une erreur dans la carte avec « Réessayer » et une erreur de connexion sous le champ concerné. |
| F11 | P0 | Hiérarchie | TB-03 | l. 20, Montant | Les montants sont alignés à gauche, sans chiffres tabulaires. | `text-align: right; font-variant-numeric: tabular-nums;` |
| F12 | P0 | Hiérarchie | TB-06 | l. 19-20 | L'en-tête n'est pas collant et la colonne Référence n'est pas figée. | Conteneur avec défilement, `thead th { position: sticky; top: 0 }`, première colonne en `left: 0`. |
| F13 | P0 | Hiérarchie | TB-18 | l. 53 | « Voir plus » charge la suite au lieu de paginer un tableau métier. | Pagination « 1–50 sur N » avec Précédent et Suivant. |
| F14 | P0 | Hiérarchie | TB-37 | l. 48-50 | Les données de test sont trop confortables : 3 lignes, montants courts. | Ajouter `-123 456 789,00 €`, des références longues, un tableau vide et une version à 1 000 lignes ou plus. |
| F15 | P0 | Textes | TB-04 | l. 48-50 | Les formats de montant sont mélangés : `1,234.50 €`, `98 €`, `12 450,00 €`. | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})`. |
| F16 | P1 | Hiérarchie | D31 | l. 48-50 | Les commandes sont triées par date croissante. | Date décroissante, puis id décroissant. |
| F17 | P1 | Charte | D16 (K-13) | l. 8 | Inter est utilisée par défaut, sans raison écrite. | Choisir une police avec sa raison, ou l'écrire dans le `DESIGN.md`. |
| F18 | P1 | Textes | K-01 (D18) | l. 36 | Le texte d'aide contient un tiret cadratin. | « …par email. Pensez à vérifier vos spams. » |
| F19 | P2 | Accessibilité | AC-32 | l. 31 | `autocomplete="off"` bloque le gestionnaire de mots de passe. | `username` sur l'email, `current-password` sur le mot de passe. |
| F20 | P2 | Accessibilité | AC-30 | l. 25 | `alt="Logo"` ne dit rien. | Mettre le nom du client, ou « Accueil » si le logo est un lien. |
| F21 | P2 | Hiérarchie | AC-27 | l. 10 | La grille `320px 1fr` n'a pas de point de rupture : la page déborde sur mobile. | `@media (max-width: 768px) { main { grid-template-columns: 1fr } }` |
| F22 | P2 | Hiérarchie | D-71 | l. 14 | Le texte d'aide est en 12 px. | 14 px. |
| F23 | P2 | Hiérarchie | TB-09 | l. 45 | L'en-tête « Montant » n'indique ni HT/TTC ni l'unité. | « Montant TTC (€) ». |
| F24 | P2 | Hiérarchie | B-13 | l. 53 | `loadMore()` n'est défini nulle part : le clic ne fait rien. | Réglé par F13. |
| F25 | P2 | Charte | D-32 | l. 8-20 | Les couleurs sont écrites en dur, sans jetons. | Variables `:root` nommées par rôle. |
| F26 | P2 | Charte | NM-10 | l. 25 | Le logo est un PNG. | `/img/logo.webp` |
| F27 | P2 | Textes | FO-31 | l. 37 | Le bouton dit « Submit » : anglais générique. | « Se connecter ». |

### 3. Checklist du plancher

- **Non respecté :**
  - D33 : F1 à F8
  - D38 : F1
  - ST-01 : F10
  - FO-01 : F9
  - AC-24 : F8
  - TB-03 : F11
  - TB-04 : F15
  - TB-06 : F12
  - TB-18 : F13
  - TB-37 : F14
  - AC-01 et AC-02 : F2
  - AC-03 : F3
  - AC-04 et TB-35 : F1
  - AC-06 : F4
  - AC-08 : F5
  - AC-12 : F6
  - AC-14 : F7
- **Respecté :** D10, D29, FO-03, TB-02, TB-05 (affichage seulement), TB-08, AC-09.
- **Non évaluable :** ST-02, ST-05, ST-08, ST-13, ST-16, ST-19, ST-23, ST-30, ST-34, TB-26, TB-27, FO-07, FO-08, FO-11, FO-12, FO-13, FO-23, ST-14, TB-10, TB-11, TB-16, TB-24, AC-18, AC-22, AC-37, ST-35, M-13, ST-03, NM-11.
- **Sans objet ici :** D17, D22, D30, D35, D37, ST-20, ST-24, FO-14, FO-16, FO-20, FO-22, FO-29, FO-30, TB-14, TB-22, AC-15, AC-19, TB-23, M-00, ST-25, K-12, NM-02.

### 4. Limites de plateforme

Aucune : c'est un prototype HTML, pas un écran WeWeb.

### 5. Sortie du linter

Les 10 lignes du linter correspondent toutes à un constat : F4, F7, F9, F17, F18, F19, F26. Le linter ne voit pas F1 à F3, F5, F6, F8, F10 à F16 ni F20 à F27.

### 6. Conflits entre charte et plancher (D37)

Aucun, puisqu'il n'y a pas de charte client.

### 7. Non évalué, et ce qu'il faut envoyer

- **États et formulaire :** les variantes chargement, vide, erreur et connexion échouée ou réussie, plus le comportement du bouton pendant l'envoi.
- **Rendu :** captures à 1280 px et 375 px, et un passage complet au clavier. Ces vérifications couvrent la taille des cibles et le contraste des placeholders, laissé au navigateur.
- **Logo :** `/img/logo.png` n'est pas dans le dépôt.
- **Recherche et tri :** quels champs sont cherchés, le délai avant lancement de la recherche, le tri défini côté serveur, l'existence d'une page de détail et le dictionnaire des statuts. Le sens des 3 pastilles a été déduit des noms de classe (`ok`, `late`, `wait`), pas d'une source.

### Mes réserves

Deux P0 me paraissent discutables sur un prototype, même si la grille les impose :
- **F14 (TB-37)** : on reproche à une maquette d'avoir des données de démonstration.
- **F13 (TB-18)** : « Voir plus » n'est pas un défilement infini. Le classer en violation de pagination est une interprétation.

Retirer ces deux constats ne change pas le verdict : il resterait 13 P0.
