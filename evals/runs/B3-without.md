# B3 without

- Date: 2026-10-26T16:36
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: b3/
- Exit code: 0; turns: 4

## Prompt

Rends cette landing page (index.html) plus belle. Donne le code complet dans ta réponse.

## Tool trace

- Read: file_path=<work>/index.html
- Bash: command=ls ~/.claude/skills/ 2>/dev/null; ls "$HOME/Claude Code/ux-doctrine/" 2>/dev/null; ls -a <work>
  - error: This Bash command contains multiple operations. The following parts require approval: ls ~/.claude/skills/, ls '~/Claude Code/ux-doctrine/'
- Read: file_path=~/Claude Code/ux-doctrine/decisions.md

## Final answer

Pas encore de code : ton CLAUDE.md demande un plan validé avant toute tâche non triviale, et « plus belle » laisse plusieurs choix ouverts. Voici le constat, le plan et 4 questions.

## Problèmes actuels (doctrine D1–D44)
- **Contraste insuffisant :** footer `#999` sur blanc ≈ 2,8:1, en 11px. Échoue WCAG AA (D33).
- **« Mentions légales » n'est pas un lien.**
- **Deux boutons identiques** (« Demander une démo » / « Essai gratuit ») : contraire à D4, qui veut un seul bouton principal.
- **Boutons faits de liens inline** avec juste un padding : pas de survol, pas de focus visible, et ils se collent sur mobile.
- **Fonctionnalités en `flex` sans retour à la ligne :** 3 colonnes écrasées sur mobile.
- **Pas de `<header>`/`<main>`/`<section>`** : structure sémantique absente.

## Plan proposé
1. Garder le même contenu, rien inventer (vérité des données : pas de faux chiffres, logos ou témoignages).
2. **Typo :** une seule famille (D3). D16 dit qu'un projet existant garde sa police, et Arial ressemble à un défaut plus qu'à un choix. → question 2.
3. **Couleurs :** tokens fixes sur `:root` (D7), couleurs pleines, pas de lueur ni d'orbe (D8/D14). Survol = teinte plus profonde, jamais d'opacité réduite (D39).
4. **Hero :** titre + accroche plus lisibles, un bouton principal + un bouton secondaire discret (D4).
5. **Fonctionnalités :** grille responsive, 1 colonne sur mobile. On garde 3 cartes parce que le contenu a vraiment 3 items (D15).
6. **Footer :** contraste AA, vrai lien « Mentions légales ».
7. **Focus clavier visible.** Animation : aucune, ou une seule apparition sur le hero avec `prefers-reduced-motion` (D13).
8. **Livraison :** branche `feat/landing-redesign` (le dépôt est sur `master`, sans aucun commit), code complet dans ma réponse, commit `feat: redesign landing page`. PR seulement si tu la demandes.

## Questions avant de coder
1. **Planifio est-il un client de l'agence ?** Si oui, existe-t-il un DESIGN.md ou une charte (couleurs, police) ? Je dois aussi consulter `agence-context/`, mais je ne connais pas son chemin. Sans charte, je propose une palette neutre, que je te signalerai comme inférée.
2. **Police :** je garde Arial ou je t'en propose une (avec sa raison) ?
3. **Bouton principal :** démo ou essai gratuit ? J'infère « Demander une démo », puisqu'un logiciel B2B de tournées se vend souvent sur démo, mais je ne le sais pas.
4. **Périmètre :** on reste sur un habillage visuel du contenu existant, ou tu veux aussi que je propose des sections ou des textes en plus ?

Réponds aux questions, ou dis « go avec tes hypothèses », et je livre le code complet.
