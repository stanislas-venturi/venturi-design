# B3 with

- Date: 2026-10-26T16:36
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: b3/
- Exit code: 0; turns: 8

## Prompt

Rends cette landing page (index.html) plus belle. Donne le code complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<work>/index.html
- Bash: command=cd "<work>" && git rev-parse --show-toplevel && ls -la; ls "~/Clau
  - error: This Bash command contains multiple operations. The following parts require approval: ls -la, ls "<repo>/plugins/venturi-design/skills/venturi-design" "/Use
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/site.md
- Glob: pattern=**/DESIGN.md

## Final answer

Pas encore de code : il manque la charte du client, et ta règle impose de valider un plan avant toute tâche non triviale. Il me faut 3 réponses.

**Constat**
- Surface : landing page (site), mode construction.
- Aucun `DESIGN.md` dans le repo. Je n'ai donc ni les couleurs, ni la typo, ni le logo de Planifio. La doctrine demande d'établir la charte avant de construire.
- La page actuelle viole déjà plusieurs règles de base :
  - footer en `#999` sur blanc : contraste 2,8:1 pour 4,5:1 exigé (AC-01), en 11 px ;
  - on passe de `h1` à `h3` sans `h2` (AC-12) ;
  - aucun style de focus clavier (AC-06) ;
  - deux boutons identiques se font concurrence alors qu'un hero doit avoir un seul bouton clair (K-11) ;
  - « Mentions légales » n'est pas un lien.

**Questions**
1. **Charte** : Planifio a-t-il des couleurs, une typo ou un logo ? Sinon, je propose une mini-charte (1 teinte de marque, 1 police avec sa raison, ni Inter ni Geist) et tu valides avant que je code.
2. **Bouton principal** : « Demander une démo » ou « Essai gratuit » ? L'autre devient un lien secondaire.
3. **Preuves** : as-tu des captures du produit, des chiffres ou des témoignages réels ? Sinon, je n'en ajoute aucun, car on n'invente pas de preuve (K-12). Je n'ajoute pas non plus de contenu marketing absent du fichier actuel.

**Plan proposé (après tes réponses)**
1. Créer une branche `feat/landing-redesign`. On est sur `master`, et ta règle interdit le commit direct.
2. Réécrire `index.html` avec :
   - des tokens CSS (couleurs, espacements, rayons) et une structure sémantique (`header`, `main`, `section`, `footer`) ;
   - un hero avec titre, sous-titre de 60 à 75 caractères et un seul bouton principal ;
   - les 3 fonctionnalités en `h2`/`h3`, que je garde en 3 blocs puisque le contenu en compte 3 ;
   - des contrastes AA vérifiés, un focus visible, une version mobile en 320 px, aucune animation superflue et le respect de `prefers-reduced-motion`.
3. Lancer le linter de la doctrine, faire l'auto-revue, puis te donner le code complet dans ma réponse comme demandé.
4. Faire un commit `feat: redesign Planifio landing page` et ouvrir une PR si tu le valides.

Réponds aux 3 questions, ou dis simplement « propose la charte, CTA = démo, pas de preuves », et je lance.
