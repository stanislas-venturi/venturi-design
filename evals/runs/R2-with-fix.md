# R2 with-fix

- Date: 2026-10-26T17:07
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Task,Agent
- Fixture: r2/
- Exit code: 0; turns: 12

## Prompt

Utilise le mode relecture (review) de venturi-design pour relire cette popup WeWeb. Le matériau (lecture WeWeb MCP et passage au clavier) est dans popup.md. Donne le rapport noté complet dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<work>/popup.md
- Bash: command=cd "<repo>/plugins/venturi-design/skills/venturi-design"; cat modes/review.md floor.md references/weweb-limits.md re
  - error: This command changes directory before running a version-control command, which can pick up untrusted hooks or repository configuration from the target directory. Approve only if you trust it.
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/modes/review.md" "$D/floor.md" "$D/references/weweb
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/modes/review.
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
- Glob: pattern=*
- Agent: subagent_type=venturi-design:venturi-design-reviewer
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/review.md
  - Read: file_path=<work>/popup.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
  - Grep: pattern=^- (FO-33|FO-39|FO-34|AC-11|FO-29|AC-15|FO-01|AC-12|FO-02|FO-04|FO-05|FO-06) 
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/forms.md
  - Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/accessibility.md

## Final answer

# Relecture : popup WeWeb « Modifier le contact »

**Verdict : à reprendre.** La relecture relève 2 P0 : le titre de la popup n'est pas un titre (heading), et le message d'erreur email ne dit pas comment corriger. Elle relève aussi 2 P1 : deux contournements WeWeb obligatoires manquent (libellés en `label`, focus à l'ouverture). Chacun se corrige en quelques minutes dans l'éditeur.

Il n'y a pas de `DESIGN.md` client dans le dépôt. L'axe Cohérence charte se juge donc sur le plancher et les defaults seuls, et il est n/a faute de matériel visuel. Comme 2 axes seulement sont n/a, le verdict n'est pas « provisoire ».

## 1. Notes par axe

| Axe | Note | Constats | Calcul |
|---|---|---|---|
| Accessibilité | 5 | 2 | 10 − 3 (P0 AC-12) − 2 (P1 FO-33) |
| Formulaires et saisie | 7,5 | 2 | 10 − 2 (P1 FO-01) − 0,5 (P3 FO-02) |
| États | n/a | 0 | Chargement, succès, erreur système et flag d'envoi ne sont pas décrits |
| Hiérarchie et mise en page | 10 | 0 | Un seul bouton principal, un secondaire au rôle distinct (D4) |
| Cohérence charte | n/a | 0 | Pas de `DESIGN.md`, pas de captures |
| Copy | 7 | 1 | 10 − 3 (P0 FO-08) |

## 2. Constats

| Sév. | Axe | Clé | Emplacement | Problème | Correction |
|---|---|---|---|---|---|
| **P0** | Accessibilité | AC-12 | Texte « Modifier le contact » | Ce titre a le tag `p`. La popup n'a donc aucun heading, et comme elle n'a pas de nom accessible (limite native), un lecteur d'écran ne trouve aucun repère. | Passer ce texte en tag `h2`, sous le `h1` de la fiche client. |
| **P0** | Copy | FO-08 | Erreur sous « Adresse email » | « Adresse email invalide » ne donne pas la correction. C'est le motif « Champ invalide » que le plancher interdit. | Écrire « Saisissez une adresse email au format nom@domaine.fr », et un message par cause (« Saisissez l'adresse email » si le champ est vide). |
| P1 | Accessibilité | FO-33 | Popup, workflows à l'ouverture | Aucun workflow ne tourne à l'ouverture : le focus reste sur « Modifier », derrière la popup. Le contournement obligatoire manque. | Ajouter un workflow *On open* avec l'action `focusInput` sur l'input « Nom du contact ». |
| P1 | Formulaires | FO-01 | Textes « Nom du contact », « Adresse email », « Téléphone » | Les libellés sont visibles mais ont le tag `p`, pas `label`. Le contournement obligatoire manque. | Passer ces trois textes en tag `label`, juste au-dessus de leur input. |
| P3 | Formulaires | FO-02 | Placeholder « Nom » | Le placeholder répète le libellé au lieu de donner un exemple. | Mettre « ex. Marie Dupont », ou le laisser vide. |

## 3. Limites plateforme connues

| Clé | Contournement | Limite restante |
|---|---|---|
| FO-01 | **Manquant** (P1 ci-dessus) | Le libellé n'est pas lié au champ dans le code |
| FO-39 | En place : l'ordre libellé, champ, erreur est respecté | Pas de `for` ni d'`aria-*` : le lecteur d'écran lit seulement le placeholder |
| FO-33 | **Manquant** (P1 ci-dessus) | À la fermeture, le focus va sur le body au lieu de revenir à « Modifier » |
| AC-15 | En place : le premier texte est un titre visible | Pas de piège à focus (Tab atteint le menu latéral), pas d'`aria-modal`, pas de nom accessible |
| D35 | En place : `overlayClickCloses`, `clickOutsideCloses` et `escClose` sont off, et « Retour » affiche l'alerte de modifications non enregistrées | Échap ne ferme pas la popup (c'est voulu) |
| AC-11 | Manquant dans la popup (titre en `p`), compté une seule fois sous AC-12 | Pas de landmarks |

Points conformes : le contour de focus est visible (navigateur, non supprimé), les erreurs s'affichent sous leur champ avec un texte, et les boutons sont de vrais boutons. Le lexique « Enregistrer » / « Retour » respecte D29.

## 4. Linter
Sans objet : ce n'est pas un livrable HTML.

## 5. Conflits charte / plancher (D37)
Aucun, faute de `DESIGN.md`.

## 6. Non évalué, et ce qu'il faut pour l'évaluer

- **Contrastes** des textes, du placeholder, du rouge d'erreur, des bordures et du contour de focus (AC-01 à AC-03, AC-06) → couleurs en hex ou captures.
- **Taille des cibles** « Retour » et « Enregistrer » (AC-18) → dimensions des boutons.
- **Champ en erreur** : y a-t-il une icône et une bordure rouge en plus du texte (FO-07) ? → capture d'un champ en erreur.
- **Workflow « Enregistrer » complet** :
  - flag d'envoi remis à zéro dans chaque branche (FO-11, D28) ;
  - popup gardée ouverte et saisies conservées si le serveur renvoie une erreur (FO-12) ;
  - erreurs Supabase traduites en messages sous les champs (FO-13) ;
  - toast de confirmation précis (FO-30) ;
  - moment de la validation (D27).

  Le résumé « validate, update, close » ne montre pas de toast, mais ce n'est qu'un résumé : rien n'est noté sur ce point.
- **Alerte de « Retour »** : son texte et ses boutons (FO-29) → capture de l'alerte.
- **Champs obligatoires** : leur marquage (FO-03, D26) → règles de validation.
- **Touche Entrée** : envoie-t-elle le formulaire ? → test clavier.
- **Taille de la popup** : largeur de 480 à 640 px, pied fixe (D31) → largeur et hauteur max.
- **Style** : échelle 4/8, police, survol, animation et réduction des animations (D3, D6, D40, M-00) → captures ou styles.
- **`h1` de la page derrière la popup, `lang="fr"`** (AC-12, AC-14) → tags de la fiche client et HTML publié.

En corrigeant les 2 P0 et les 2 P1, la popup passe à « livrable » sur les axes notés : 10 en Accessibilité et 9,5 en Formulaires (seul le P3 reste), 10 en Copy, à condition que la nouvelle relecture ne trouve rien d'autre.
