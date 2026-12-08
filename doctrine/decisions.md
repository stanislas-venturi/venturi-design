# Décisions d'arbitrage — doctrine UX/UI

*Validées par le PO le 26/10/2026. Elles l'emportent sur les principes bruts de `principes-tim-gabe.jsonl` (champ `decision` des entrées concernées).*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D1 | Onboarding | Court par défaut. Long seulement si les réponses changent visiblement le premier écran, ou pour expliquer une offre payante à des utilisateurs très motivés. Applis B2B : court. | E-01 (défaut), E-03 et E-10 (conditionnels) |
| D2 | Perte ou indulgence | Indulgence par défaut (pause, pas de culpabilisation). Pression sur la perte interdite dans les outils de travail, de santé et de finance. | E-43, E-71 (défaut) ; E-77, E-78 (restreints) |
| D3 | Polices | Une seule famille en app. Un duo autorisé sur une page de marque ou un visuel. | D-02 (défaut) ; D-13, D-15 (marque seulement) |
| D4 | Boutons d'action | Un seul bouton principal par écran. Un second, plus discret, seulement si les rôles sont clairement différents. | F-25, C-47 (défaut) ; F-37, C-42 (conditionnels) |
| D5 | Effets | Retenue dans les apps. Au maximum un effet signature par page de marque. Pas de rebond dans les outils métier. | B-42, C-43 (défaut) ; B-51, C-71 (marque seulement) ; B-34 |
| D6 | Survol | Éclaircir ou saturer au survol, jamais assombrir. *Précisé par D39 : l'interdit vise la baisse d'opacité et le grisé ; une teinte plus profonde de la même couleur saturée est permise.* | B-26 l'emporte sur les démos de B-01 |
| D7 | Gris | Codes couleur fixes dans les tokens livrés. Transparences seulement pour explorer. | D-33 l'emporte sur D-26 |
| D8 | Dégradés | Réservés au marketing. Couleurs pleines dans l'app. | D-30 (app), D-31 (marketing) |
| D9 | Ordre de construction | Écarté : « interface avant base de données ». L'ordre suit la pratique de l'agence (back puis front). Le reste du principe (rédiger un cahier des charges avant un outil IA) est conservé. | A-10 (amendé) |
| D10 | Mécaniques limites | Inscrites dans la skill comme **à ne pas faire**, avec leur raison. A-94 et E-39 restent des garde-fous positifs. F-64 et E-40, rédigés comme garde-fous, sortent de D10 (arbitrage PO du 26/10). | B-57, B-76, D-61, E-10, E-26, E-48, E-49, E-68, E-73, E-75, E-77, E-78, F-06, F-42, F-59, F-65, F-66, F-72, F-73 |
| D11 | Valeurs d'animation | Les durées et réglages cités sont des valeurs de démo. Ils deviennent des tokens de mouvement maison, communs à tous les projets. | groupe B (motion-feedback) |
| D12 | Paywall et prix | Partie à part, utilisée seulement pour les projets B2C ou les pages de prix. | catégorie paywall-pricing (F) |

Précisions sur D10 : E-10 et E-77/E-78 relèvent à la fois d'une règle conditionnelle (D1, D2) et de la liste des mécaniques limites. En B2B, elles sont proscrites ; ailleurs, elles restent sous condition et doivent être signalées.

## Arbitrages du supplément (reels et charte anti-slop)

*Validés par le PO le 26/10/2026.*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D13 | Apparitions au défilement | Seulement sur le premier écran et un ou deux moments clés d'une page de marque. Jamais sur chaque section, jamais dans l'app. Toujours avec le respect du réglage « réduire les animations ». | K-09 l'emporte ; B-30, B-32, B-54 restreints ; M-00 |
| D14 | Lueurs, orbes, particules, bento | Interdits par défaut. Autorisés seulement sur un visuel ou une page de marque, quand ils servent l'identité et sont demandés. | K-08 l'emporte ; C-24, C-50, D-24, E-25 restreints |
| D15 | Trois cartes, trois paliers | Pas de structure par réflexe. Seulement si le contenu a vraiment cette forme. | K-10 l'emporte ; B-16, F-71, D-58 conditionnels |
| D16 | Polices par défaut | Nouveau projet : pas d'Inter, Geist ou Space Grotesk au départ ; proposer une police avec sa raison. Les projets existants gardent leur police. | K-13 l'emporte sur D-15 |
| D17 | Annuler plutôt que confirmer | Toast « Annuler » pour les actions réversibles. Fenêtre de confirmation gardée pour l'irréversible ou ce qui a une portée juridique ou financière (facture validée, email envoyé, suppression définitive). | M-05 |
| D18 | Règles d'écriture | Dans la skill, pour les textes d'interface et marketing qu'elle produit. Leur application aux réponses de Claude relève du CLAUDE.md global, pas de la skill. | K-01 à K-05 |
| D19 | Sécurité du code | Hors skill UX. À traiter dans une skill à part ou dans le CLAUDE.md. | K-16 |
| D20 | Détails mobiles natifs | Gardés, marqués « mobile », priorité basse. Le retour prédictif Android est hors de portée de WeWeb. | M-10, M-12, M-14, M-15 |

## Écosystème de skills (état de l'art)

*Validées par le PO le 26/10/2026, appliquées le même jour.*

| # | Sujet | Décision | Mise en œuvre |
|---|---|---|---|
| D21 | Nom de la skill | `venturi-design`, avec une description qui délimite son territoire (applis et protos de l'agence, WeWeb/Supabase, assets de marque). | À la création de la skill |
| D22 | Priorité | En design, `venturi-design` l'emporte sur les autres skills de design ; d'ici sa création, ce fichier fait foi. | Section « Design UI/UX » ajoutée au CLAUDE.md global |
| D23 | Lot taste (Leonxlnx, ancienne version) | Désactivé : il contredit D3, D5, D7, D8, D11, D13, D14, D16. | 7 liens retirés de `~/.claude/skills` ; fichiers conservés dans `~/.agents/skills` |
| D24 | Impeccable | Gardé comme outil appelé explicitement ; hooks automatiques coupés partout. | `env.IMPECCABLE_HOOK_DISABLED=1` dans `~/.claude/settings.json` |
| D25 | frontend-design et plugin design d'Anthropic | Gardés : peu de conflits, la règle de priorité D22 suffit. À réévaluer quand `venturi-design` aura son propre mode revue. | Rien à changer |

## Arbitrages du supplément B2B et références

*Validés par le PO le 26/10/2026.*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D26 | Champs obligatoires | Une seule convention par projet : « (facultatif) » sur les formulaires courts, astérisque avec légende sur les formulaires d'administration longs. | FO-03 |
| D27 | Moment de la validation | À l'envoi, avec récapitulatif des erreurs ; ensuite, revalidation en direct des champs en erreur pendant la correction. | FO-06, FO-09 |
| D28 | Bouton d'envoi | Toujours actif ; désactivé seulement pendant la requête (contre la doc WeWeb qui conseille isValid). | FO-10, FO-11 |
| D29 | Lexique des actions | « Enregistrer » = modification ; « Valider » = changement d'état juridique ; « Annuler » = défaire (toast) ; « Retour » ou « Garder… » pour sortir d'une fenêtre ; jamais « Annuler » seul pour l'action métier (« Annuler la facture »). | FO-31, ST-25, M-05 ; AC-16, TB-21 (alignés en v1.1) |
| D30 | Toast « Annuler » | Au moins 10 s, en pause au survol et au focus, actionnable au clavier ; durée en token maison. | ST-21, AC-23, M-05 |
| D31 | Valeurs maison sans source | Adoptées comme valeurs par défaut révisables : popup ≤ ~6 champs, 480-640 px, ≤ 90vh ; brouillon au-delà de ~10 champs ; arrière-plan au-delà de ~30 s ; 3 toasts empilés max ; 3 à 6 KPI ; premier tri décroissant sur dates et montants ; recherche à 300 ms ; vue scindée dès 1 280 px. | FO-09, FO-28, FO-34, FO-35, ST-18, ST-21, TB-12, TB-17, TB-32, TB-34 |
| D32 | Cellule vide | « – » atténué dans les tableaux ; « Non renseigné » dans les fiches et vues en lecture. | TB-10 |
| D33 | Niveau d'accessibilité | WCAG 2.2 AA comme cible dans toutes les specs ; conformité formelle (audit, déclaration) seulement pour les clients légalement obligés. *Jugée une fois par spec, pas sur chaque écran (D46).* | AC-39 |
| D34 | Composants codés accessibles | Construits une fois au niveau de l'agence (toasts annoncés, fenêtre, bouton-icône, tableau, recherche dans une liste) et réutilisés. | AC-36 |
| D35 | Fenêtre et clic extérieur | Jamais de fermeture au clic extérieur pour une fenêtre contenant un formulaire modifié ; fermeture par boutons ou Échap, avec avertissement. | FO-34 l'emporte sur B-23 |
| D36 | Références et bibliothèques | Bibliothèque de référence gratuite intégrée à la skill : The Component Gallery, IBM Carbon, Shopify Polaris, GOV.UK, Atlassian (liens et règles reformulées). Signets d'inspiration consultés à la main, hors skill : Land-book, Lapa Ninja (landing pages), Pttrns (mobile). Pas d'abonnement Mobbin ou Refero. | — |

## Arbitrages du supplément NegoFlow Marketing

*Validés par le PO le 26/10/2026.*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D37 | Charte client contre doctrine | L'identité du client l'emporte (palette, typo, échelle d'espacement, rayons, imagerie, voix). Le plancher de la doctrine ne se négocie pas (contraste, focus, clavier, statut jamais par la couleur seule, formulaires, tableaux, états, vérité des données, mécaniques limites). Tout conflit est signalé à l'humain, jamais tranché en silence. | NM-15 ; tous |
| D38 | Statuts dans l'interface produit | Le mono-accent d'une charte vaut pour le marketing et les visuels ; dans l'interface produit, les statuts gardent des couleurs désaturées distinctes, toujours avec un libellé. Pour NegoFlow : validé par le PO. | D-30, ST-30, AC-04 ; DESIGN.md NegoFlow |
| D39 | Survol (précision de D6) | Interdit : baisser l'opacité ou griser. Permis : une teinte plus profonde de la même couleur saturée (ex. `#007BFF` vers `#0A46F0`). | D6, B-26, B-01 |
| D40 | Échelle d'espacement client | L'échelle du client s'applique sur ses surfaces marketing (site, visuels) ; l'app WeWeb garde l'échelle 4/8 sauf demande contraire. | C-01 |
| D41 | Hauteur du hero | Le choix du client l'emporte sur son site (application de D37). | C-06, C-32 |
| D42 | Lueurs de marque | Une signature de marque faite de verre, lueur ou flou est l'exception légitime prévue par D14 ; NegoFlow en est l'exemple de référence. | D14, C-50, D-24 |
| D43 | Format du DESIGN.md client | Format Impeccable/Stitch : jetons en en-tête, règles nommées, sidecar `.impeccable/design.json`. NegoFlow sert de modèle. | NM-15 |
| D44 | Règle des deux altitudes | Gardée dans la doctrine sous forme générique, priorité basse, marquée « origine client ». | NM-03 |

## Arbitrages v1.1 (relecture NegoFlow EPIC 18)

*Validés par le PO le 26/10/2026, sur les écarts relevés par la relecture des F1 à F3 de l'EPIC 18.*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D45 | Champs sur mobile | Police d'au moins 16 px dans les champs de saisie, listes et recherches sous le point d'arrêt mobile, pour éviter le zoom d'iOS au focus. Ne jamais bloquer le zoom pour le contourner. Niveau défaut : un écart demande une raison écrite dans le `DESIGN.md` du client. | FO-41 ; D-71, AC-27 |
| D46 | Règles de spec | D33 (cible WCAG 2.2 AA) et ST-01 (table des états) restent au plancher, mais se jugent une fois par spec et non sur chaque écran : un manque est un seul P0 sur la spec, hors des notes et du verdict des écrans. | D33, ST-01 ; `modes/review.md` |
| D47 | Appareil principal | Le `DESIGN.md` du client ou la spec nomme l'appareil principal. Si c'est le téléphone, la revue se fait d'abord à 390 px, et chaque constat marqué [mobile] monte d'un cran, plafonné à P1 (P3 vers P2, P2 vers P1). Le P0 reste réservé au plancher. | `modes/review.md`, `templates/DESIGN.md` |

Précision sur D29 : D29 l'emporte sur FO-31, qui proposait « Annuler » en action secondaire. FO-31, AC-16 et TB-21 sont alignés : on sort d'une fenêtre par « Retour » ou « Garder… », on vide une sélection par « Tout désélectionner », et « Annuler » reste réservé au toast qui défait une action.

## Arbitrages v1.2 (principes UX de Stanislas)

*Intégrés à la demande du PO le 08/12/2026. Source : retours de recette client (27/11) et NegoFlow (04/12),
voir `research/principes-stanislas.md`. Formulation et niveaux à relire dans la PR.*

| # | Sujet | Décision | Clés |
|---|---|---|---|
| D48 | Divulgation progressive | Montrer seulement ce qui sert à l'instant ; détails, réglages avancés et cas rares s'ouvrent au clic. Un écran qui expose tout d'emblée demande une raison écrite. | L-11 |
| D49 | Valeurs par défaut | Préremplir ce que le système sait ou devine (contexte, historique, IA avec son niveau de confiance affiché), le choix le plus probable en premier. FO-24 tient : aucune valeur par défaut sur un choix lourd de conséquences (montant, destinataire, statut légal). | B-74, FO-24 |
| D50 | Zone du pouce | Quand l'appareil principal est le téléphone (D47) : actions principales en bas de l'écran, larges et espacées ; l'informatif en haut. | L-03 ; D47 |
| D51 | États vides | Un état vide de première utilisation montre une illustration ou une icône sobre, une phrase qui dit quoi faire et un bouton d'action évident. Il reste distinct de « aucun résultat » et de l'erreur. | ST-13, TB-26, B-05 |
| D52 | Conventions | Conventions universelles d'abord (loupe pour chercher, vert, orange et rouge pour les statuts avec libellé, glisser pour archiver sur mobile), puis cohérence interne : un même geste ou motif se fait partout de la même façon. Une invention locale demande une raison écrite. | L-04, A-27, D-64, AC-31 ; D38 |
| D53 | Vitesse perçue | Squelette à la forme du contenu plutôt qu'un spinner pour tout chargement de contenu. Interface optimiste pour les petites actions réversibles (D17), jamais pour un acte légal ou financier (valider, envoyer, payer). | M-01, M-02, L-06 |
| D54 | Valeurs d'abord | Sur une fiche ou un récapitulatif, la valeur prime sur son libellé : libellés plus discrets que les valeurs, vrais titres de section, un seul chiffre fort par zone, liens et astérisques neutres, couleur d'action réservée à l'action principale. | L-10, D-14, C-62 ; D4 |
| D55 | Test du flou | Avant d'annoncer une note de relecture, faire le test du flou : où se pose l'œil, combien de niveaux de lecture. Une hiérarchie confuse est un constat de l'axe Hiérarchie, même quand la grille heuristique est pleine. | `modes/review.md` ; D54 |
| D56 | Jamais bloqué | Un contrôle guide, il n'interdit pas : pas de bouton désactivé par un contrôle, pas d'étape imposée, pas de refus sans issue. On signale le problème et on propose de le corriger en un geste (« Reprendre », « Compléter »). Seule une exigence légale, de sécurité ou d'intégrité des données bloque une action, avec sa raison et le moyen de corriger sur place. Une définition de terminé qui écrit « refus » ou « n'est validée que si » se signale et se réécrit. | FO-10 ; D27, D28 |
| D57 | Tous les trajets | Avant de livrer ou de relire une interface, la parcourir trajet par trajet à la place de l'utilisateur réel (terrain, une main, pressé) : première fois, fois suivantes, cas nominal, erreurs, refus d'autorisation, appareil sans la capacité, interruption, lecteur d'écran. | `modes/build.md`, `modes/review.md` |

Précision sur D17 : la confirmation gardée pour un acte irréversible se fait dans une fenêtre de l'application, jamais avec le
`confirm()` du navigateur.
