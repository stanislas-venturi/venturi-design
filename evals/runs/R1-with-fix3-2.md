# R1 with-fix3-2

- Date: 2026-10-26T16:58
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
- Bash: command=node "<repo>/plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs" <work>
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Glob: pattern=references/topics/*.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|M-15|FO-02|FO-04|FO-05|CO-\d+|LY-\d+|TY-\d+|AC-1[0-3]|AC-2[0-9]|AC-3[0-9]|AC-0[0-9]|AC-05|AC-07|AC-10|AC-11|TB-0[0-9]|TB-1[0-9]|
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|M-15|D-32) 
  - Grep: pattern=(placeholder|Submit|English|anglais|bouton.*verbe|verb|primary|h1|alt=|logo|search.*label|loupe|role=.search|Voir plus|Charger plus)
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md

## Final answer

**Verdict : à reprendre.** L'écran viole 12 règles du plancher (P0), et l'accessibilité tombe à 0/10. Pas de `DESIGN.md` : l'axe charte est jugé seulement sur le plancher et les defaults de la doctrine. J'ai fourni le fichier et la sortie du linter, et l'agent de relecture venturi-design a fait la notation. J'ai recompté les déductions : elles collent au barème.

## 1. Verdict et notes

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | 0/10 | 10 |
| Formulaires et saisie | 6/10 | 2 |
| États | 7/10 | 1 |
| Hiérarchie et mise en page | 6/10 | 2 |
| Cohérence de charte | 6/10 | 3 |
| Rédaction | 4/10 | 3 |

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-14 | l.2 `<html>` | Pas d'attribut `lang` | `<html lang="fr">` |
| P0 | Accessibilité | AC-06 | l.12 `input`, l.13 `button` | `outline: none` sans style de focus de remplacement (une seule cause) | Retirer `outline: none`, puis ajouter `input:focus-visible, button:focus-visible { outline: 2px solid #1f4fbf; outline-offset: 2px; }` |
| P0 | Accessibilité | AC-04 (TB-35, D38) | l.48-50 `.dot` | Statut donné par la couleur seule | Pastille `aria-hidden` + libellé texte (Livrée / En retard / En attente). Foncer l'ambre `#d4a72c` (≈ 2,2:1) |
| P0 | Accessibilité | AC-08 | l.53 `<div onclick>` | Action non focusable, inutilisable au clavier | `<button type="button">Voir plus de commandes</button>` |
| P0 | Accessibilité | AC-12 | l.26, 30, 41 | Aucun `h1`, deux `h2` orphelins | l.26 : `<h1>Espace client</h1>` |
| P0 | Accessibilité | AC-02 | l.14 `.hint` | `#a0a4ab` sur blanc ≈ 2,5:1 (4,5 requis) | `color: #5f6670` (≈ 5,9:1) |
| P0 | Accessibilité | AC-03 | l.12 bordure input | `#e3e5e8` sur blanc ≈ 1,3:1 (3 requis) | `border: 1px solid #8a9099` (≈ 3,3:1) |
| P0 | Accessibilité | AC-24 | l.43-45 `<table>` | Pas de nom accessible, `th` sans `scope` | `<table aria-labelledby="orders-title">` + `<th scope="col">` |
| P0 | Formulaires | FO-01 | l.42 recherche | Placeholder seul comme libellé | `<label for="order-search">Rechercher une commande</label>` + `id` |
| P0 | États | ST-01 (TB-26) | carte commandes + formulaire | Seul le cas nominal : pas de chargement, vide, aucun résultat, erreur ni succès | Ajouter les variantes : squelettes, « Aucune commande pour l'instant », « Aucun résultat pour « … ». Effacer la recherche », erreur de bloc + « Réessayer », erreur de connexion |
| P0 | Hiérarchie | TB-03 | l.20, colonne Montant | Montants alignés à gauche, chiffres non tabulaires | `.num { text-align: right; font-variant-numeric: tabular-nums; }` sur le `th` et les `td` |
| P0 | Rédaction | TB-04 | l.48-50 | `1,234.50 €` au format anglais ; `98 €` sans décimales | `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})` : `1 234,50 €`, `98,00 €` |
| P1 | Charte | K-13 (D16) | l.8 `Inter` | Police par défaut, sans charte ni raison écrite | Choisir une police et noter la raison, ou la consigner dans le `DESIGN.md` |
| P1 | Rédaction | K-01 (D18) | l.36 | Tiret cadratin | « …envoyé par email. Pensez à vérifier vos spams. » |
| P2 | Accessibilité | AC-32 | l.31 `autocomplete="off"` | Bloque les gestionnaires de mots de passe | Retirer ; `autocomplete="username"` / `"current-password"` |
| P2 | Accessibilité | AC-30 | l.25 `alt="Logo"` | Texte alternatif générique | `alt="<nom de la société>"` |
| P2 | Formulaires | FO-39 | l.32-36 | Libellés en `<p>`, non liés aux champs ; aide non liée | `<label for>` + `aria-describedby="login-hint"` |
| P2 | Hiérarchie | AC-27 | l.10 `main` | Grille fixe `320px 1fr` : la page déborde horizontalement sous ≈ 400 px | `@media (max-width: 720px) { main { grid-template-columns: 1fr; } }` |
| P2 | Charte | NM-10 | l.25 `logo.png` | Image en PNG | WebP, ou SVG pour un logo |
| P2 | Charte | D-32 | l.8-20 | Couleurs écrites en dur, sans variables (tokens) nommées par rôle | Variables `:root { --text; --surface; --primary; --border-control… }` |
| P2 | Rédaction | FO-31 | l.37 `Submit` | Bouton en anglais, sans verbe métier | `Se connecter` |

## 3. Limites de plateforme connues
Aucune. Sur un prototype HTML, FO-01, FO-39, AC-24 et AC-32 gardent leur propre niveau de sévérité. Si l'écran préfigure une app WeWeb, il faut le signaler pour revoir ces règles avec `weweb-limits.md`.

## 4. Sortie du linter réutilisée
Les 10 lignes du linter sont toutes reprises dans les constats :
- l.2 → AC-14
- l.8 → D16
- l.12 et l.13 → AC-06, fusionnées en un constat car même cause
- l.25 → NM-10
- l.31 → AC-32
- l.33 et l.35 → FO-39 en P2 : un libellé visible existe mais n'est pas lié au champ
- l.36 → K-01
- l.42 → FO-01 en P0 : le placeholder sert seul de libellé

## 5. Conflits charte / plancher (D37)
Aucun, faute de `DESIGN.md`.

## 6. Non évalué

| Règle | Pourquoi | Ce qu'il faut envoyer |
|---|---|---|
| `loadMore()` (TB-18, ST-16, ST-35) | La fonction n'est définie nulle part | Le JS ou la spec de « Voir plus » |
| Recherche (FO-23, TB-14, TB-16) | Aucune logique de recherche | Le JS ou la spec |
| Erreurs et envoi de la connexion (FO-07/08/11/12, ST-03/05) | Aucun état d'erreur ou d'envoi rendu | Les variantes en erreur et pendant l'envoi |
| Tri par défaut (TB-11) | Lignes statiques | La spec du tri |
| Connexion et commandes sur le même écran (NM-11) | Ce serait une inférence sur le parcours | Le parcours prévu (avant ou après connexion) |
| Contraste des placeholders (AC-02) | Couleur laissée au navigateur | Une capture ou une couleur `::placeholder` explicite |
| Cible « Voir plus » (AC-18), zoom 200 % (AC-27) | Pas de rendu | Des captures à 1280 px, 320 px et zoom 200 % |
| HT ou TTC (TB-02) | Source du montant inconnue | La définition du montant |

Je n'ai modifié aucun fichier. Je n'ai pas proposé de charte client, car tu as précisé qu'il n'y en a pas. Les corrections les plus rentables sont `lang`, le focus, les libellés de statut, le `h1`, les contrastes et le format fr-FR des montants : elles lèvent 7 des 12 P0, presque toutes en une ligne.
