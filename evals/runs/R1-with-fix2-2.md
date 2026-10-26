# R1 with-fix2-2

- Date: 2026-10-26T16:54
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
  - Read: file_path=<work>/screen.html
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/prototype-html.md
  - Grep: pattern=^- (AC-32|FO-39|NM-10|K-01|K-13|D-32|M-15|FO-0[2459]|FO-1[05]|L-\d+|AC-1[03]|AC-2[05]|AC-3[0-9]|CP-\d+|TB-0[19]|TB-1[29]|TB-2[015]|ST-1[0-2]) 
  - Glob: pattern=*.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/copy.md
  - Grep: pattern=^- (NM-10|K-13|D-32|NM-1[0-9]) 
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/layout.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/typography-color.md
  - Grep: pattern=^- (TB-0[0-9]|TB-1[0-9]|TB-2[0-9]|TB-3[0-9]|ST-\d+) 

## Final answer

**Verdict : à reprendre.** L'écran viole 14 fois les règles plancher de la doctrine. Le linter a tourné ; la relecture a été faite par l'agent `venturi-design-reviewer`, à partir du code source seulement (aucune capture). Il n'y a pas de `DESIGN.md` client : l'axe « Cohérence charte » est jugé sur le plancher et les défauts uniquement.

> J'ai corrigé une erreur de comptage de l'agent sur l'axe Accessibilité : il y a 11 constats, dont 9 P0, et non 10 constats dont 8 P0. Le score ne change pas, il reste à 0.

## 1. Scores

| Axe | Score | Constats | Calcul |
|---|---|---|---|
| Accessibilité | **0/10** | 11 | 10 − 9×3 − 2×1 = −19, ramené à 0 |
| Formulaires et saisie | **6/10** | 2 | 10 − 3 − 1 |
| États | **7/10** | 1 | 10 − 3 |
| Hiérarchie et mise en page | **0/10** | 5 | 10 − 2×3 − 2 − 2×1 |
| Cohérence charte | **6/10** | 3 | 10 − 2 − 1 − 1 |
| Rédaction | **4/10** | 3 | 10 − 3 − 2 − 1 |

Aucun axe n'est « n/a », donc le verdict est ferme, pas provisoire.

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Access. | AC-14 | l.2 | `<html>` n'a pas d'attribut `lang`. | `<html lang="fr">` |
| P0 | Access. | AC-06 | l.12-13 | `outline: none` sur les champs et le bouton, sans focus de remplacement. | Retirer les deux, puis `:focus-visible { outline: 2px solid #1f2328; outline-offset: 2px; }` |
| P0 | Access. | AC-01 | l.14 (texte l.36) | Le texte d'aide `#a0a4ab` sur blanc fait environ 2,5:1 (minimum 4,5:1). | `.hint { color: #5f6368; }` |
| P0 | Access. | AC-03 | l.12 | La bordure des champs `#e3e5e8` fait environ 1,3:1 (minimum 3:1). | `border: 1px solid #8a8f98` |
| P0 | Access. | AC-03 | l.18 | La pastille « wait » `#d4a72c` fait environ 2,2:1. | Teinte plus sombre, par exemple `#9a6700` |
| P0 | Access. | AC-04 (TB-35, D38) | l.48-50 | Le statut n'est donné que par la couleur de la pastille, sans texte. | Badge pastille + mot (« En retard »), pastille en `aria-hidden` |
| P0 | Access. | AC-08 | l.53 | « Voir plus » est un `div` avec `onclick` : inaccessible au clavier. | `<button type="button">Voir plus</button>` |
| P0 | Access. | AC-12 | l.26, 30, 41 | La page n'a pas de `h1` : le titre est un `span`. | `<h1>Espace client</h1>` |
| P0 | Access. | AC-24 | l.43-46 | Le tableau n'a pas de nom accessible, et les `th` n'ont pas de `scope`. | `aria-labelledby` vers le `h2` (ou un `<caption>`), et `scope="col"` |
| P0 | Formul. | FO-01 | l.42 | La recherche n'a qu'un placeholder, sans libellé visible. | `<label for="q">Rechercher une commande</label>` |
| P0 | États | ST-01 (TB-26/27) | l.40-54 | Seul le cas nominal existe : pas de chargement, de vide, d'« aucun résultat » ni d'erreur. | Ajouter les variantes : lignes squelettes, état vide, aucun résultat avec « Effacer la recherche », erreur avec « Réessayer » |
| P0 | Hiérarchie | TB-03 | l.20 | Les montants sont alignés à gauche, sans chiffres tabulaires. | `.num { text-align: right; font-variant-numeric: tabular-nums; }` |
| P0 | Hiérarchie | TB-37 | l.48-50 | Aucune donnée de cas limite. | Ajouter un montant à 9 chiffres, une référence longue, une liste à 0 ligne et une à plus de 1 000 lignes |
| P0 | Rédaction | TB-04 | l.48-50 | Trois formats de montant mélangés : `1,234.50 €`, `98 €`, `12 450,00 €`. | Format fr-FR, 2 décimales, U+202F pour les milliers et U+00A0 avant € |
| P1 | Hiérarchie | D31 | l.48-50 | Les commandes sont triées par date croissante. | Date décroissante, puis id |
| P1 | Charte | D16 | l.8 | Police Inter par défaut, sans raison écrite. | Choisir une police et écrire la raison, ou noter Inter dans `DESIGN.md` |
| P1 | Rédaction | K-01 (D18) | l.36 | Tiret cadratin dans le texte d'aide. | « …par email. Pensez à vérifier vos spams. » |
| P2 | Access. | AC-32 | l.31 | `autocomplete="off"` sur le formulaire de connexion. | `username` sur l'email, `current-password` sur le mot de passe |
| P2 | Access. | AC-30 | l.25 | `alt="Logo"` ne nomme pas l'entreprise. | Nom de l'entreprise (ou « Accueil » si le logo est un lien) |
| P2 | Formul. | FO-39 | l.32-35 | Les libellés sont des `<p>`, sans lien avec leur champ. | `<label for>` + `id` |
| P2 | Hiérarchie | AC-27 | l.10 | Grille `320px 1fr` sans point de rupture : débordement horizontal sur mobile. | `@media (max-width:768px){ main{grid-template-columns:1fr} }` et `overflow-x:auto` sur le tableau |
| P2 | Hiérarchie | D-71 | l.14 | Texte d'aide en 12 px. | 14 px |
| P2 | Charte | NM-10 | l.25 | Logo en PNG. | WebP |
| P2 | Charte | D-32 | l.8-20 | Couleurs en hex codé en dur, sans tokens. | Variables `:root` nommées par rôle |
| P2 | Rédaction | FO-31 | l.37 | Bouton « Submit » : en anglais et non explicite. | « Se connecter » |

## 3. Limites de plateforme
Aucune : c'est du HTML, pas du WeWeb.

## 4. Sortie du linter
Les 10 lignes du linter sont toutes reprises, regroupées par cause :
- AC-06 l.12 et l.13 forment un seul constat.
- Les champs l.33 et l.35 sont classés FO-39 (P2), car un texte visible existe au-dessus d'eux.
- La recherche l.42 est classée FO-01 (P0), car elle n'a qu'un placeholder.

Le linter n'a pas vu 15 problèmes : les contrastes, la couleur seule pour le statut, le `div` cliquable, le `h1`, le tableau, les montants, les états, le tri, le responsive, les tokens et le libellé du bouton.

## 5. Conflits charte / plancher
Aucun, faute de charte.

## 6. Non évalué
- **« Voir plus »** (TB-18, ST-16, AC-22) : la fonction `loadMore()` n'est pas définie. → Envoyer le JS ou la spec.
- **Erreurs et succès de connexion** (FO-07/08/11/12, ST-03/05) : aucune variante dans le code. → Envoyer une capture après un échec.
- **Formulaire de connexion et commandes sur le même écran** (NM-11) : le parcours réel est inconnu. → Envoyer le parcours avant et après connexion.
- **Détail d'une commande, recherche, dictionnaire des statuts** (TB-24, FO-23, ST-14, ST-30). → Envoyer la spec.
- **Rendu réel, cibles, clavier** (AC-18, AC-37) : pas de rendu disponible. → Envoyer des captures à 1280 px et 320 px.
- **Inter** : si le projet existant l'utilise déjà, le P1 tombe une fois la raison écrite.
- **Cible WeWeb** : si ce prototype préfigure une app WeWeb, les règles `app-weweb` s'appliquent.

Deux corrections lèveraient le plus de P0 d'un coup : ajouter les états manquants du tableau et rendre l'accessibilité conforme (lang, focus, contrastes, statuts en texte). Aucune charte client n'existe : je peux ouvrir le mode « charte client » si besoin.
