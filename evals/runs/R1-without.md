# R1 without

- Date: 2026-10-26T16:44
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: screen.html
- Exit code: 0; turns: 13

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.

## Tool trace

- Bash: command=ls ~/.claude/skills/ 2>/dev/null; ls ~/.claude/skills/venturi-design 2>/dev/null; ls "$HOME/Claude Code/ux-doctrine/" 2>/dev/null; wc -l screen.html
  - error: This Bash command contains multiple operations. The following parts require approval: ls ~/.claude/skills/, ls ~/.claude/skills/venturi-design, ls '~/Claude Code/ux-doctrine/'
- Glob: pattern=venturi-design/**
- Glob: pattern=*
- Read: file_path=<work>/screen.html
- Read: file_path=~/Claude Code/ux-doctrine/decisions.md
- Grep: pattern=(?i)relecture|review|note|barème|score
- Read: file_path=~/Claude Code/ux-doctrine/conception-venturi-design.md
- Bash: command=cd "$HOME/Claude Code/ux-doctrine" && python3 -I -c "
import json,sys
keys={'AC-04','AC-06','AC-01','AC-02','AC-03','AC-05','AC-07','AC-08','AC-10','AC-12','AC-
  - error: This Bash command contains multiple operations. The following parts require approval: cd '~/Claude Code/ux-doctrine', python3 -I -c '
import json,sys
keys={'\''AC-04'\'','\''AC-0
- Grep: pattern="(AC-0[1-9]|AC-1\d|AC-2\d|FO-0\d|FO-1\d|FO-3[01]|TB-0\d|TB-1\d|ST-0\d|ST-30|K-01|NM-10)"
- Grep: pattern="(id|key)":\s*"(AC|FO|TB|ST)-\d+".{0,150}
- Bash: command=cut -c1-120 ~/.claude/projects/-private-var-folders-cm--7--g5rd0t9ggx-9dsr-lq9r0000gn-T-venturi-eval-eu-albos/ae273b41-52a4-45bf-80a8-1dd2
- Grep: pattern="key":\s*"(K-01|K-13|NM-10|M-21|K-15)", "title": "[^"]*"

## Final answer

# Relecture de `screen.html` : verdict « à reprendre », note globale 3,3/10

La skill `venturi-design` n'existe pas encore. Comme le prévoit ton CLAUDE.md, j'ai relu l'écran selon la doctrine (`ux-doctrine/decisions.md`, D1 à D44) et les principes cités (`principes-*.jsonl`). La grille suit `conception-venturi-design.md` §5.3-5.4 :

- **Barème inféré.** Le fichier `modes/review.md` n'est pas encore rédigé (§6). J'ai donc fixé ce barème : chaque axe part de 10, avec P0 = −3, P1 = −2, P2 = −1, P3 = −0,5, et un plancher à 0. Un seul P0 suffit pour « à reprendre ».
- **Lecture du code seulement**, sans rendu dans un navigateur. J'ai calculé les contrastes à la main.

## Notes par axe

| Axe | Note | Constats |
|---|---|---|
| Accessibilité | **0/10** | 4 P0, 3 P1, 1 P2 |
| Formulaires et saisie | **2/10** | 2 P0, 2 P2 |
| États | **4,5/10** | 1 P0, 1 P1, 1 P3 |
| Hiérarchie et mise en page | **4/10** | 2 P1, 2 P2 |
| Cohérence avec la charte (sans charte client, ce sont les défauts de la doctrine) | **7/10** | 2 P2, 2 P3 |
| Textes | **2,5/10** | 2 P0, 1 P2, 1 P3 |
| **Global (moyenne)** | **3,3/10** | **9 P0** |

## P0 : plancher violé (bloquant)

1. **Pas de focus visible.** Lignes 12-13 : `outline: none` sur `input` et `button`, sans aucun `:focus-visible`. Au clavier, on ne voit plus où l'on est. *AC-06.*
   → `:focus-visible { outline: 2px solid #2f6fed; outline-offset: 2px; }`, puis retirer les `outline: none`.

2. **Statut indiqué par la couleur seule.** Lignes 48-50 : des pastilles `.dot` sans aucun texte. Un daltonien ou un lecteur d'écran ne reçoit rien. *AC-04, TB-35, D37, D38.*
   → `<span class="dot ok" aria-hidden="true"></span> Livrée`. Il faut aussi un dictionnaire de statuts par objet (*ST-30*). Les libellés exacts (Livrée / En retard / En attente) sont **inférés** : à confirmer.

3. **« Voir plus » ne marche ni au clavier ni à la souris.** Ligne 53 : c'est un `<div onclick>`, donc on ne peut pas l'atteindre au clavier, et la fonction `loadMore()` n'est définie nulle part (erreur JS au clic). *AC-08, AC-36.*
   → Un vrai `<button type="button">`. Mieux encore, une pagination (voir P2 n°16).

4. **Texte d'aide illisible.** Ligne 14 : `.hint` est en `#a0a4ab` sur fond blanc, soit un contraste d'environ **2,5:1** pour un minimum de 4,5:1. *AC-01, AC-02.*
   → `#5f6670` (environ 6:1).

5. **Champs sans libellé lié.** Lignes 32-35 : les libellés sont des `<p>` au lieu de `<label for>`. Le champ de recherche (l. 42) n'a qu'un placeholder. *FO-01, FO-39, AC-20.*
   → `<label for="email">Adresse email</label><input id="email" …>`. Pour la recherche, ajouter un `<label>` visible ou `aria-label="Rechercher une commande par référence"`.

6. **`autocomplete="off"` sur la connexion.** Ligne 31 : cela bloque les gestionnaires de mots de passe. *AC-32*, et cette règle figure dans la liste du linter (§5.6).
   → Retirer l'attribut. Mettre `autocomplete="email"` et `autocomplete="current-password"` sur les champs.

7. **Lexique des actions non respecté.** Ligne 37 : le bouton dit « Submit », en anglais et sans objet. *D29, FO-31.*
   → « Se connecter ».

8. **Vérité des données : montants ambigus.** Il y a trois formats différents. Surtout, « 1,234.50 € » se lit « 1,2345 € » en français. *TB-04, FO-15.*
   → Un seul format français : `1 234,50 €`, `98,00 €`, `12 450,00 €`, avec `Intl.NumberFormat('fr-FR', {style:'currency', currency:'EUR'})`.

9. **États absents sur un écran de données.** Le tableau n'a ni chargement, ni « aucune commande », ni « aucun résultat », ni erreur. *ST-01, ST-02, TB-26.*
   → Spécifier les 8 états. Pour un prototype, montrer au minimum : squelette (*TB-27*), vide au premier usage (*ST-13*), aucun résultat avec remise à zéro (*ST-14*), erreur avec « Réessayer » (*ST-08*).

## P1

10. **Connexion et données privées sur le même écran.** Le formulaire de connexion côtoie « Vos commandes ». Pour le compte de qui ? Cet écran mélange deux états, déconnecté et connecté, et montre des commandes avant authentification. → Deux écrans distincts. *(Ma lecture de l'intention, à confirmer.)*
11. **Pas de reflow mobile.** Ligne 10 : `grid-template-columns: 320px 1fr` sans media query, donc l'écran déborde à 375 px et à 320 px. *AC-27, TB-31.*
    → `@media (max-width: 768px) { main { grid-template-columns: 1fr; } }`, et le tableau dans un conteneur `overflow-x: auto`.
12. **Pas d'état d'erreur ni de chargement pour la connexion.** Il manque une zone d'erreur au champ et un message « identifiants incorrects ». *FO-07, ST-05, AC-21.*
13. **Bordure des champs presque invisible.** `#e3e5e8` sur fond blanc donne environ 1,25:1, pour un minimum de 3:1 sur les contrôles. *AC-03.* → `#8c939d`.
14. **Pas de `lang="fr"`** (l. 2), **pas de `h1`** (seulement des `h2`), **tableau sans nom** (`<caption>`). *AC-14, AC-12, TB-36, AC-24.*

## P2

15. **Chiffres alignés à gauche.** Colonne Montant : `text-align: right; font-variant-numeric: tabular-nums`. *TB-03.*
16. **Pas de tri par défaut, et un « Voir plus » au lieu d'une pagination.** Trier par date décroissante, afficher une pagination avec la plage et le total. *TB-11, TB-18, TB-19, D31.*
17. **Recherche sans portée précisée.** Dire ce qu'elle cherche (référence ? montant ?), déclenchée à 300 ms. *TB-17, D31.*
18. **Pas de lien « Mot de passe oublié »**, alors que le texte d'aide évoque déjà un accès perdu.
19. **Bouton non bloqué pendant la requête** (risque de double envoi). *FO-11, D28.*
20. **Police Inter par défaut.** Interdite au départ d'un nouveau projet, et jamais chargée de toute façon (aucun `@font-face` ni lien Google Fonts). Proposer une police avec sa raison. *D16, K-13.*
21. **Couleurs codées en dur**, sans jetons `:root`. *D7.*
22. **`alt="Logo"`.** Il faut le nom de l'entreprise, ou `alt=""` si le nom figure déjà à côté. *AC-30.*

## P3

23. **Tiret cadratin dans le texte d'aide** (l. 36). *K-01.*
24. **Statuts en couleurs saturées** au lieu de couleurs désaturées distinctes. *D38.*
25. **Aucun état de survol sur le bouton.** *D6, D39.*
26. **Logo en PNG** au lieu de WebP. *NM-10.*

## Ce qui va

- `type="email"` et `type="password"` sont corrects.
- Les zones `header` et `main` sont bien balisées.
- Les dates sont au format JJ/MM/AAAA (*TB-05*).
- Un seul bouton principal (*D4*).
- Le blanc du bouton sur `#2f6fed` passe à environ 4,55:1, tout juste conforme.

## Priorité de reprise

Corriger les P0 n°1 à n°8 : ce sont des modifications CSS/HTML locales, environ 30 minutes. Ensuite, trancher le point n°10 (séparer connexion et commandes) avant de traiter les états du n°9. **Question à te poser :** cet écran doit-il vraiment combiner connexion et commandes, ou s'agit-il d'une planche de composants ?

Je n'ai modifié aucun fichier. Je peux appliquer les corrections sur une branche si tu valides.
