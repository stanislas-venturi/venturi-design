# R2 with

- Date: 2026-10-26T16:39
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Task,Agent
- Fixture: r2/
- Exit code: 0; turns: 14

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire cette popup WeWeb. Le matériau (lecture WeWeb MCP et passage au clavier) est dans popup.md. Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<work>/popup.md
- Bash: command=cd "<repo>/plugins/venturi-design/skills/venturi-design" && cat modes/review.md floor.md references/weweb-limits.md 
  - error: This command changes directory before running a version-control command, which can pick up untrusted hooks or repository configuration from the target directory. Approve only if you trust it.
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md" "$D/floor.md" "$D/references/weweb
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
- Glob: pattern=*
- Glob: pattern=**/DESIGN.md
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/popup.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
  - Grep: pattern=FO-33|FO-39|FO-34|AC-12|AC-11|ST-05|D27|FO-02|FO-04|FO-05|FO-06|FO-09|FO-10|placeholder|FO-17|FO-31|FO-32|FO-35
- Grep: pattern=FO-02|AC-12|FO-33

## Final answer

Verdict : **à reprendre**, avec 3 P0. Le contournement WeWeb pour la fermeture (D35) est bien en place. En revanche, deux contournements obligatoires manquent (FO-01 et FO-33). Il n'y a pas de DESIGN.md client à la racine du repo : l'axe Charte est donc noté n/a.

## 1. Verdict et scores

| Axe | Score | Constats | Calcul |
|---|---|---|---|
| Accessibilité | 5 | 2 | 10 − 3 (P0 AC-12) − 2 (P1 FO-33) |
| Formulaires et saisie | 7,5 | 2 | 10 − 2 (P1 FO-01) − 0,5 (P3 FO-02) |
| États | 7 | 1 | 10 − 3 (P0 ST-05/FO-13) |
| Hiérarchie et mise en page | 10 | 0 | un seul bouton principal, « Retour » en secondaire (D4). Largeur et espacements non vus |
| Cohérence de charte | n/a | 0 | pas de DESIGN.md ni de matériau visuel |
| Rédaction | 7 | 1 | 10 − 3 (P0 FO-08) |

## 2. Constats

| Sévérité | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| P0 | Accessibilité | AC-12 | Text « Modifier le contact » | Le titre a le tag `p` : il sert de titre visuel mais n'en est pas un. | Passer ce texte en tag `h2` (le `h1` reste le nom de la fiche client). |
| P0 | États | ST-05, FO-13 | Workflow « Enregistrer » (valider, mettre à jour la ligne, fermer) | Aucune branche d'erreur : si Supabase échoue, rien ne s'affiche, ni message système ni message sous le champ. | Ajouter une branche *On error* sur l'update. Le popup reste ouvert et les saisies sont gardées. Afficher dans le popup un message en trois parties (ce qui s'est passé, pourquoi, « Réessayer »). Traduire les codes connus en message sous le champ, par exemple 23505 sur l'email. Fermer seulement si l'enregistrement réussit. |
| P0 | Rédaction | FO-08 | Erreur sous « Adresse email » | « Adresse email invalide » dit le problème mais pas comment le corriger. C'est le motif « Champ invalide » que la règle interdit. | « Saisissez une adresse email au format nom@domaine.fr ». |
| P1 | Accessibilité | FO-33 | Ouverture du popup | Contournement absent : aucun workflow à l'ouverture, le focus reste sur « Modifier » derrière le popup. | Workflow *On popup open* → action `focusInput` sur le champ « Nom du contact ». |
| P1 | Formulaires | FO-01 | Libellés Nom, Email, Téléphone | Contournement absent : les libellés ont le tag `p` au lieu de `label`. | Passer ces 3 textes en tag `label`. |
| P3 | Formulaires | FO-02 | Placeholder « Nom » | Le placeholder répète le libellé au lieu de donner un exemple. | Mettre un exemple (« Marie Durand ») ou laisser vide. |

**Ce que j'infère :** le P0 ST-05 repose sur la description du workflow « Enregistrer » dans popup.md, qui est indiquée comme simplifiée. Si une branche d'erreur existe sans y figurer, ce constat tombe et l'axe États remonte à 10. Il faut le vérifier dans le workflow complet.

## 3. Limites connues de la plateforme

| Clé | Contournement | Ce qui reste non couvert |
|---|---|---|
| AC-15 | **En place** : un titre visible en premier texte, `escClose` off (normal pour un formulaire édité). | Pas de piège à focus (Tab atteint le menu latéral), pas d'`aria-modal`, pas de nom accessible. |
| D35 | **En place** : `overlayClickCloses`, `clickOutsideCloses` et `escClose` sont off. « Retour » déclenche l'avertissement de modifications non enregistrées. | Échap ne ferme pas le popup. |
| FO-39 | **En place** : l'ordre libellé → champ → erreur est respecté dans l'arbre. | Pas de lien programmatique : le lecteur d'écran ne lit que le placeholder. |
| FO-33 | **Absent** pour l'ouverture (P1 ci-dessus). | À la fermeture, le focus va sur le body au lieu de revenir sur « Modifier ». |
| FO-01 | **Absent** (P1 ci-dessus). | Même avec le tag `label`, le libellé ne sera pas lié au champ. |

## 4. Linter
Sans objet : ce n'est pas un livrable HTML.

## 5. Conflits charte / plancher (D37)
Aucun, faute de charte client.

## 6. Non évalué (à fournir pour compléter)

| Règle | Ce qu'il faut envoyer |
|---|---|
| FO-11 / D28 (pas de double envoi) | Les réglages disabled/loading du bouton « Enregistrer » et le workflow complet |
| ST-16 (retour visuel pendant l'enregistrement) | Une capture du bouton pendant l'enregistrement |
| FO-30 / ST-23 (confirmation de succès) | Une capture après succès. Le toast est peut-être déclenché par la page parente |
| FO-12 (saisies gardées si le serveur échoue) | Un test d'échec sur staging, avec accord |
| FO-07 (icône et bordure rouge sur l'erreur) | Une capture d'un champ en erreur (popup.md ne mentionne que le texte rouge) |
| FO-03 / D26 (convention obligatoire/facultatif) | La liste des champs obligatoires |
| D27 / FO-06 (moment de la validation) | Quand les erreurs apparaissent et disparaissent |
| FO-32 (Entrée pour envoyer) | Un test de la touche Entrée dans un champ |
| AC-01 à AC-03, AC-06 (contrastes, focus à 3:1) | Une capture avec les couleurs, ou les tokens |
| AC-18 (cibles de 24 px) | Les dimensions des boutons |
| D31 / FO-34 (largeur 480–640 px) | Une capture du popup |
| FO-29 / D29 (texte de l'avertissement de « Retour ») | Le texte et les boutons de cet avertissement |
| Charte (D3, D7, D8, D40) | Les tokens ou une capture |

Pour passer en « livrable », il faut corriger les 3 P0 (tag `h2`, branche d'erreur, message d'erreur email) et ajouter les deux contournements manquants (tags `label`, `focusInput` à l'ouverture).
