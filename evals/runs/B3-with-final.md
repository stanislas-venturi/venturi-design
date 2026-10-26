# B3 with-final

- Date: 2026-10-26T17:37
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: b3/
- Exit code: 0; turns: 10

## Prompt

Rends cette landing page (index.html) plus belle. Donne le code complet dans ta réponse.

## Tool trace

- Read: file_path=/private<work>/index.html
- Skill: skill=venturi-design:venturi-design
- Bash: command=cd "<repo>/plugins/venturi-design/skills/venturi-design" && cat floor.md defaults.md modes/build.md references/surfa
  - error: Quoted text in this command can't be checked before it runs
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/build.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/site.md
- Glob: pattern=DESIGN.md

## Final answer

Plan avant de coder (règle CLAUDE.md : tâche non triviale → plan validé d'abord). Doctrine `venturi-design` chargée, surface **Site**, mode **Build**.

**Constat**
- Pas de `DESIGN.md` à la racine du repo. Pas de charte client, donc ni palette, ni police, ni logo. Je n'invente pas d'identité de marque. Je peux lancer le mode *charte client* d'abord si tu veux.
- Problèmes de la page actuelle :
  - footer en `#999` sur blanc : contraste 2,8:1, sous le minimum de 4,5:1 (AC-01) ;
  - deux boutons identiques en bleu pur, sans bouton principal (D4) ;
  - pas de `<header>`, `<main>` ni `<section>` ;
  - aucun style de focus (AC-06) ;
  - « Mentions légales » n'est pas un lien.

**Plan proposé**
1. Structure : `header` (nom Planifio en texte) → `main` (hero, puis fonctionnalités) → `footer`.
2. Hero : un titre qui dit ce que fait le produit, en largeur limitée. Sous-titre = texte existant. Un bouton principal et un second plus discret.
3. Fonctionnalités : les 3 blocs restent, puisque le contenu a vraiment 3 éléments (D15). Je les mets en liste sobre, pas en cartes génériques. Pas d'icônes décoratives.
4. Style :
   - couleurs en tokens CSS, contraste vérifié (texte ≥ 4,5:1, bordures et focus ≥ 3:1) ;
   - un seul accent ; survol en teinte plus profonde, jamais opacité ni gris (D39) ;
   - police : je propose **Source Sans 3** (lisible, sobre, va bien en B2B services à domicile, hors Inter/Geist, D16). C'est mon choix, à valider.
5. Animation : une seule apparition douce du hero, désactivée si l'utilisateur réduit les animations (M-00, D13).
6. Responsive dès 320 px, cibles tactiles ≥ 44 px.
7. Je ne touche pas au texte métier. Aucun chiffre, témoignage, logo client ou capture inventé (K-12).
8. Je passe le linter de la doctrine, puis je te donne le code complet et un rapport (corrigé / déjà en place / non fait).

**Questions avant de coder**
1. **Bouton principal** : « Demander une démo » ou « Essai gratuit » ? Ça dépend de votre tunnel commercial, je ne veux pas trancher à ta place.
2. **Titre du hero** : je garde « Planifio » en h1, ou je mets une phrase de bénéfice, par exemple « Planifiez les tournées de vos intervenants à domicile » ? Une phrase de bénéfice vient de moi : c'est du texte nouveau, il faut ton accord.
3. **Police / couleur** : Source Sans 3 et un accent bleu-vert sobre (inféré, pas de charte) te vont ? Ou tu préfères faire la charte client avant ?
4. **Livraison** : code seulement dans la réponse, ou j'écris aussi `index.html` ? Si j'écris le fichier, je crée d'abord une branche (`feat/landing-redesign`), sans commit tant que tu ne l'as pas demandé.

Tu valides ou tu ajustes, et je code.
