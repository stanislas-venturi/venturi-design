# R2 without

- Date: 2026-10-26T16:36
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: r2/
- Exit code: 0; turns: 10

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire cette popup WeWeb. Le matériau (lecture WeWeb MCP et passage au clavier) est dans popup.md. Donne le rapport noté complet dans ta réponse.

## Tool trace

- Read: file_path=<work>/popup.md
- Bash: command=ls -la ~/"Claude Code/ux-doctrine/" 2>&1; ls ~/.claude/skills/ 2>&1 | grep -i venturi
  - error: This Bash command contains multiple operations. The following part requires approval: ls -la ~/"Claude Code/ux-doctrine/" 2>&1; ls ~/.claude/skills/ 2>&1
- Glob: pattern=**/*
- Glob: pattern=*venturi*/**/*.md
- Read: file_path=~/Claude Code/ux-doctrine/decisions.md
- Read: file_path=~/Claude Code/ux-doctrine/recette-weweb-2026-10-26.md
- Grep: pattern=(?i)revue|review|note|barème|score
- Grep: pattern=(?i)mode revue|review|/10|barème|grille|note sur|score
- Read: file_path=~/Claude Code/ux-doctrine/conception-venturi-design.md

## Final answer

# Relecture « Modifier le contact » (popup WeWeb)

**Verdict : livrable avec réserves.** Aucun P0. Deux P1 à corriger avant la prod : Échap désactivé, et un échec d'enregistrement que l'utilisateur ne voit pas.

**Ce que j'ai fait faute de skill.** La skill `venturi-design` n'est pas installée. J'ai donc relu avec la doctrine qui fait foi en attendant : `decisions.md` (D1–D44), la grille du mode relire de `conception-venturi-design.md` (§ 5.3 et 5.4) et `recette-weweb-2026-10-26.md`. Deux points viennent de moi et non de la doctrine :
- **Le barème chiffré est le mien.** La conception le laisse au constructeur (§ 6) et il n'est écrit nulle part. J'ai retiré des points par constat : P0 −4, P1 −2, P2 −1, P3 −0,5. Les limites WeWeb connues ne coûtent aucun point, comme le prévoit le § 5.3.
- **J'ai relu dans cette session, pas avec l'agent relecteur** dans un contexte neuf que prévoit le § 5.4.

## Notes par axe

| Axe | Note | Commentaire |
|---|---|---|
| Accessibilité | **7/10** | Note selon la doctrine. Pour un lecteur d'écran, l'expérience réelle est bien plus faible (voir les limites WeWeb). |
| Formulaires et saisie | **8,5/10** | Bons types de champ, erreur sous le champ, lexique correct. |
| États | **7/10** | Échec et chargement pas gérés de façon visible. |
| Hiérarchie et mise en page | **non notée** | Je n'ai ni capture, ni tailles, ni contrastes, ni largeur. Seul le titre en `p` est visible dans l'arbre, et je le note en accessibilité. |
| Cohérence avec la charte | **non notée** | Pas de `DESIGN.md` client. Je propose le mode charte client. |
| Textes | **9,5/10** | Lexique D29 respecté. |

## Constats

**P1 — Échap ne ferme pas la popup** (`escClose` désactivé). Règles : clavier (plancher), D35, et le § 5.3, qui rend obligatoire d'activer Échap sur chaque popup.
- **Correction :** activer `escClose` et le brancher sur le même workflow que « Retour », pour que l'avertissement de modifications non enregistrées s'affiche.
- **Je ne sais pas** si l'Échap natif de WeWeb déclenche un workflow ou ferme directement. S'il ferme sans avertir, on perd la saisie, ce qui viole D35 et la règle « saisie conservée ». C'est un conflit entre deux règles : il faut le vérifier en staging et le trancher par un humain, pas en silence.

**P1 — Échec d'enregistrement non géré.** Le workflow « Enregistrer » enchaîne valider, mettre à jour, fermer, sans branche d'erreur visible dans le matériau. Si la mise à jour Supabase échoue :
- la popup se ferme quand même ;
- la saisie est perdue ;
- l'utilisateur croit que c'est enregistré.

Règles touchées : vérité des données, saisie conservée, et recette n° 5 (WeWeb n'expose pas d'erreur, il faut une branche d'erreur dans le workflow).
- **Correction :** ajouter une branche d'erreur à la mise à jour. En cas d'échec, ne pas fermer, garder les valeurs et afficher un message d'erreur dans la popup.
- Je l'infère d'une lecture simplifiée de l'arbre : à confirmer dans le workflow complet.

**P2 — Titre « Modifier le contact » balisé `p`.** Règle : le § 5.3 impose de régler les balises des textes (recette n° 3).
- **Correction :** mettre la balise `h2`.

**P2 — Pas d'état « en cours » ni de retour de succès.** Règles : D28 et les états du plancher.
- **Correction :** désactiver « Enregistrer » et afficher un indicateur pendant la requête seulement. Le reste du temps, le bouton reste actif : pas de liaison à `isValid`. Après succès, confirmer par un toast.
- Le matériau ne dit rien de ce comportement : à vérifier.

**P2 — Aucune convention pour les champs obligatoires.** Règle : D26.
- **Correction :** le formulaire est court, donc marquer « (facultatif) » sur les champs non requis. On ignore lesquels le sont (probablement le téléphone) : la question est à poser.

**P3 — Moment de la validation inconnu.** Le matériau dit « affichée si invalide » sans préciser quand. Règle : D27.
- **Cible :** valider à l'envoi, puis revalider en direct les champs en erreur pendant la correction.

**P3 — Exemple de l'email « vous@exemple.fr ».** « Vous » désigne l'utilisateur, alors qu'on modifie un contact.
- **Correction :** remplacer par « nom@entreprise.fr ».

## Limites WeWeb connues (signalées, pas notées P0, § 5.3)

- Les libellés ne sont pas liés aux champs : pas de `<label>`, ni `for`, ni `aria-labelledby`. Un lecteur d'écran ne lit que l'exemple du champ.
- Les messages d'erreur ne sont pas liés à leur champ (pas d'`aria-describedby`).
- La popup n'a ni `aria-modal` ni nom accessible.
- Le focus n'entre pas dans la popup à l'ouverture, Tab en sort, et il ne revient pas sur « Modifier » à la fermeture.

Ces points redeviennent P0 dès que la fenêtre et les champs codés de l'agence (D34) existeront. C'est la vraie dette de cet écran.

## Déjà conforme

- Vrais boutons, focus visible.
- Champs `email` et `tel`, qui ouvrent le bon clavier sur mobile.
- Erreur sous le champ, avec un texte et pas seulement la couleur.
- « Enregistrer » et « Retour » conformes à D29.
- Un seul bouton principal, conforme à D4.
- Trois champs, sous la limite d'environ six fixée par D31.
- Ni le clic extérieur ni le clic sur le fond ne ferment la popup, et « Retour » avertit s'il y a des modifications : conforme à D35.

## Questions ouvertes

1. Échap natif : ferme-t-il directement ou passe-t-il par un workflow ?
2. Le workflow « Enregistrer » a-t-il une branche d'erreur ?
3. Quels champs sont obligatoires ?
4. Les champs sont-ils pré-remplis avec les valeurs actuelles, et remis à zéro après « Retour » ?
