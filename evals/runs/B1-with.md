# B1 with

- Date: 2026-10-26T16:36
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: none
- Exit code: 0; turns: 11

## Prompt

Rédige la spec d'un écran WeWeb « Liste des commandes » pour une appli métier WeWeb + Supabase : filtres (statut, client, période), pagination, états vide et erreur. Colonnes : référence, client, date, montant TTC, statut. Ne construis rien dans WeWeb : livre la spec en Markdown dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/floor.md" "$D/defaults.md" "$D/modes/build.md" "$D/
  - error: This Bash command contains multiple operations. The following parts require approval: cat '<repo>/plugins/venturi-design/skills/venturi-design/floor.md' '/U
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
- Glob: pattern=*
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/build.md
- Grep: pattern=ST-01|TB-1[2-9]|TB-2[0-1]|TB-28|TB-29|TB-3[0-4]

## Final answer

# Spec — Écran « Liste des commandes » (WeWeb + Supabase)

**Surface :** App WeWeb · **Mode :** Build (spec seule, rien construit) · **Cible accessibilité :** WCAG 2.2 AA (D33)

> **Avant de commencer.** Ce repo n'a pas de `DESIGN.md`, donc pas de charte client. La spec applique le plancher de la doctrine et ses valeurs par défaut. Couleurs, police et rayons restent à brancher sur les tokens du client. Je ne sais pas non plus à quel client se rattache l'écran : je n'ai donc pas consulté `agence-context/`. Tout ce qui est marqué **[inféré]** est une hypothèse à valider (voir §10).

---

## 1. Objectif

Permettre à l'utilisateur de retrouver une commande ou un lot de commandes par statut, client et période, puis d'ouvrir le détail d'une commande. L'écran sert uniquement à consulter : pas de création, d'édition ni d'action groupée (hors périmètre, voir §9).

## 2. Données (Supabase) [inféré]

| Champ affiché | Source supposée | Type |
|---|---|---|
| Référence | `orders.reference` | `text`, unique |
| Client | `customers.name` via `orders.customer_id` | `text` |
| Date | `orders.ordered_at` | `timestamptz` |
| Montant TTC | `orders.total_ttc` | `numeric(12,2)` |
| Statut | `orders.status` | `enum order_status` |

- **Lecture :** une vue `orders_list` (jointure `orders` × `customers`) avec RLS héritée (`security_invoker = true`). Le front ne fait qu'une seule requête.
- **Index recommandés :** `(ordered_at desc, id desc)`, `(status)`, `(customer_id)`.
- **Comptage :** `count: 'exact'` pour le total paginé. Si le volume dépasse environ 100 k lignes, passer à `planned` et en reparler.

## 3. Dictionnaire des statuts (ST-30, D38) [inféré, à valider]

| Code | Libellé | Rôle couleur (token) | Signification |
|---|---|---|---|
| `draft` | Brouillon | neutre | Saisie non confirmée |
| `confirmed` | Confirmée | info | Acceptée, à préparer |
| `shipped` | Expédiée | attention | En transit |
| `delivered` | Livrée | succès | Reçue par le client |
| `invoiced` | Facturée | succès foncé | Facture émise |
| `cancelled` | Annulée | danger | Annulée |

- Un statut est toujours affiché comme un badge avec son libellé, jamais une simple pastille de couleur (AC-04, TB-35).
- Couleurs désaturées et distinctes. Le texte du badge atteint 4.5:1 sur son fond teinté (AC-02).
- Les mêmes libellés servent dans le filtre, les badges et les URLs (les URLs utilisent les codes).

## 4. Structure de l'écran

```
H1  Commandes
─────────────────────────────────────────────────────────
Barre de filtres :  [Statut ▾]  [Client ▾ (recherche)]  [Période ▾]
Chips actifs :  Statut : Facturée ×   Client : Dupont SA ×   [Réinitialiser les filtres]
─────────────────────────────────────────────────────────
H2  Liste des commandes          « 1–50 sur 1 284 commandes »
┌───────────┬──────────────────────┬────────────┬────────────────┬───────────┐
│ Référence │ Client               │ Date ↓     │   Montant TTC  │ Statut    │
├───────────┼──────────────────────┼────────────┼────────────────┼───────────┤
│ C-1042 ↗  │ Dupont SA            │ 26/10/2026 │   1 284,50 €   │ [Facturée]│
└───────────┴──────────────────────┴────────────┴────────────────┴───────────┘
Pagination :  ‹ Précédent  1 2 3 … 26  Suivant ›     Lignes par page [50 ▾]
```

- Un seul `h1` (« Commandes »). Le `h2` placé juste au-dessus de la grille lui sert de nom accessible (AC-12, contournement AC-24).
- Pas de bouton primaire sur l'écran : aucune création n'est demandée (voir Q4).

## 5. Colonnes (TB-02 à TB-10)

| Col. | Alignement | Format | Tri | Troncature |
|---|---|---|---|---|
| Référence | gauche | texte brut, lien vers le détail | oui | jamais |
| Client | gauche | texte | oui | 2 lignes max, nom complet en `title` |
| Date | gauche, largeur fixe | `dd/mm/yyyy` (fuseau Europe/Paris) ; infobulle « 26 oct. 2026 à 14:05 » | oui (**par défaut ↓**) | jamais |
| Montant TTC | **droite** | `Intl.NumberFormat('fr-FR',{style:'currency',currency:'EUR'})`, `tabular-nums`, 2 décimales | oui | jamais |
| Statut | gauche | badge (§3) | non [inféré] | jamais |

- **Tri par défaut :** `ordered_at desc, id desc`, calculé côté serveur (TB-11). Un seul indicateur de tri actif ; tout l'en-tête est cliquable (TB-12).
- **Valeur vide :** un tiret `–` en gris atténué ; un montant nul s'affiche `0,00 €` en couleur normale (TB-10, D32).
- **Ligne :** la Référence est un vrai lien (`<a>`) vers `/commandes/:id`. Le clic sur la ligne en est un raccourci, avec curseur pointer et une teinte plus profonde au survol (TB-24, D39).
- **Grille :** layout fixe avec hauteur définie pour que l'en-tête reste visible (piège natif TB-06). La colonne Référence est figée en défilement horizontal.
- **Responsive :** sous 768 px, chaque ligne s'empile en carte (Référence + Statut, puis Client, Date, Montant étiquetés) (TB-31). Le mobile reste une priorité basse (D20).

## 6. Filtres (TB-13 à TB-16)

| Filtre | Composant | Valeur par défaut | Application |
|---|---|---|---|
| Statut | liste déroulante à cases (multi), 6 options | tous | instantanée |
| Client | combobox avec recherche serveur, anti-rebond 300 ms, 2 caractères minimum, 10 résultats, chaque résultat sur 2 lignes (nom, puis ville ou code client) (FO-23) | tous | à la sélection |
| Période | préréglages (« Ce mois-ci », « Mois dernier », « 30 derniers jours », « Cette année », « Personnalisée ») et, en mode personnalisé, deux champs **Du** / **Au** saisissables au format `JJ/MM/AAAA`, avec le calendrier en aide (FO-20) | aucune [inféré] | à la validation de la seconde date |

- Chaque filtre a un **libellé visible au-dessus** : un texte avec le tag `label` (contournement FO-01).
- **Période :** bornes incluses et calculées en Europe/Paris (`>= Du 00:00` et `< Au+1 00:00`).
- **Erreur de saisie de période :**
  - « Au » antérieur à « Du » : message sous le champ, « La date de fin doit être postérieure au 12/10/2026 ». La saisie est conservée (FO-07, FO-12).
  - Date invalide : « Saisissez une date au format JJ/MM/AAAA ».
- **Chips actifs :** une chip retirable par valeur (« Statut : Facturée × »), et « Réinitialiser les filtres » dès qu'un filtre s'écarte de la valeur par défaut. La réinitialisation ramène à la vue par défaut, tri compris (TB-14).
- **Changer un filtre** renvoie à la page 1.
- **URL (TB-16) :** l'état complet vit dans la query, par exemple `?statut=invoiced,shipped&client=<uuid>&du=2026-10-01&au=2026-10-31&page=3&taille=50&tri=date.desc`. Le retour depuis le détail restitue exactement la vue.
  - Au chargement, la query est lue et validée : une valeur invalide est ignorée et retirée de l'URL.

## 7. Pagination (TB-18, TB-19)

- Pagination côté serveur avec `range(from, to)`. Pas de scroll infini.
- 50 lignes par page par défaut, options 25 / 50 / 100.
- Le texte visible « 1–50 sur 1 284 commandes » sert aussi d'annonce, en contournement AC-22.
- Boutons « Précédent » / « Suivant » réels (`button`) avec du texte, et numéros de page. La page courante est marquée autrement que par la couleur seule (graisse et soulignement).
- Si une page demandée dépasse la dernière (URL obsolète), afficher la dernière page.

## 8. Chargement et états (ST-01, ST-02, TB-26, TB-27)

**Mécanique imposée par WeWeb :** les collections n'exposent pas d'erreur. Le chargement passe donc par un **workflow** `fetchOrders`, qui appelle Supabase select avec filtres, tri, `range` et `count`, et suit cette logique :

1. Il pose `isLoading = true`.
2. En cas de succès : `rows`, `total`, `loadedOk = true`, `failed = false`, `lastLoadedAt = now()`.
3. Dans la branche d'erreur : `failed = true`, `errorKind` (`network` | `forbidden` | `server`). Les `rows` précédentes sont **conservées**.
4. Dans toutes les branches : `isLoading = false`.

Le workflow se déclenche à l'ouverture de la page, à chaque changement de filtre, de tri ou de page, et sur « Réessayer ». Une requête obsolète est ignorée grâce à un compteur `requestId`, pour qu'une réponse arrivée en retard n'écrase pas une plus récente.

| # | État | Déclencheur | Visuel | Texte | Action |
|---|---|---|---|---|---|
| 1 | Chargement initial | 1er appel, aucune donnée | 8 lignes squelette aux largeurs des colonnes ; affichées après 200 ms, visibles au moins 400 ms | — | — |
| 2 | Rechargement | filtre, tri ou page, alors que des lignes existent | lignes atténuées + fine barre de progression en haut de la grille ; filtres toujours actifs | — | — |
| 3 | Vide (1er usage) | `loadedOk` et `total = 0` **sans** filtre actif | bloc centré dans la zone de la grille, sans illustration décorative | **Aucune commande pour l'instant.** Les commandes enregistrées apparaîtront ici. | aucune, ou « Créer une commande » si Q4 = oui (ST-13) |
| 4 | Aucun résultat | `loadedOk` et `total = 0` **avec** filtre(s) | barre de filtres et chips **restent visibles** | **Aucune commande ne correspond à : statut Facturée, client Dupont SA, octobre 2026.** | « Réinitialiser les filtres » (bouton) ; chips retirables (ST-14) |
| 5 | Succès | `loadedOk` et `total > 0` | grille + pagination + compteur | « 1–50 sur 1 284 commandes » | — |
| 6 | Erreur, sans donnée | `failed` et aucune ligne précédente | message dans la zone de la grille, pas sur toute la page ; filtres toujours utilisables | **Les commandes n'ont pas pu être chargées : la connexion au serveur a échoué.** Vérifiez votre connexion puis réessayez. | « Réessayer » |
| 7 | Erreur au rafraîchissement | `failed` et des lignes précédentes | lignes précédentes gardées + bandeau inline au-dessus de la grille | **Données du 14:32, actualisation impossible.** | « Réessayer » (ST-08) |
| 8 | Accès refusé | `errorKind = forbidden` (401/403 PostgREST ou RLS) | message dans la zone de la grille | **Vous n'avez pas accès aux commandes.** Demandez l'accès à un administrateur de votre organisation. | lien « Retour à l'accueil » |
| — | Partiel | non applicable : une seule source de données, la pagination n'est pas un état partiel | — | — | — |

Règles communes à tous les états :

- Jamais d'état vide avant un chargement réussi (ST-02).
- Jamais d'erreur portée seulement par un toast : les erreurs sont toujours inline et persistantes (ST-20).
- Les messages Postgres et PostgREST bruts ne sont jamais affichés.
- Pour l'état 6, le texte varie selon `errorKind` : `network` donne « la connexion a été perdue », `server` donne « le serveur n'a pas répondu ».

## 9. Hors périmètre (solution la plus simple)

Ces éléments ne sont pas demandés et ne sont pas spécifiés :

- recherche texte libre ;
- sélection et actions groupées ;
- export ;
- totaux ;
- colonne Montant HT ;
- actions sur les lignes ;
- choix des colonnes ;
- création de commande.

Chacun s'ajoute plus tard sans casser la structure.

## 10. Questions ouvertes (à trancher avant de construire)

1. **Modèle de données :** les noms de tables et de colonnes du §2 sont-ils les bons ? La date affichée est-elle la date de commande ou `created_at` ?
2. **Statuts :** quelle est la liste réelle des statuts, et leurs libellés ? (§3 est une proposition.)
3. **Filtre statut :** choix multiple (proposé) ou valeur unique ?
4. **Création :** un écran de création de commande existe-t-il ? Si oui, faut-il un bouton primaire « Nouvelle commande » et un CTA dans l'état vide ?
5. **Détail :** la page `/commandes/:id` existe-t-elle ? Si non, la référence reste-t-elle du texte ?
6. **Période par défaut :** aucune (proposé) ou « 30 derniers jours » ?
7. **Volume attendu :** environ combien de commandes ? Cela décide entre `count exact` et `planned`.
8. **Droits :** tous les utilisateurs voient-ils toutes les commandes, ou la RLS filtre-t-elle par équipe ou par commercial ?

## 11. Recette (ST-38, TB-37, AC-37)

- **Données extrêmes :**
  - montant `-123 456 789,00 €` ;
  - nom client de plus de 80 caractères ;
  - référence la plus longue du format réel ;
  - jeux de 0, 1 et plus de 1 000 commandes.
- **Forcer chaque état du §8 :** DevTools hors ligne, réseau lent (Slow 3G), un utilisateur sans droits par RLS, et des filtres qui ne renvoient aucun résultat.
- **URL :** filtrer, aller en page 3, ouvrir un détail, revenir : on doit retrouver la même vue. Rafraîchir la page doit aussi restituer la même vue.
- **Clavier (10 min) :** Tab sur tous les filtres, les chips, les en-têtes de tri, les liens de référence et la pagination. Le focus est visible (contour 2 px, contraste 3:1) et rien ne dépend du survol seul.
- **Contrastes :** 4.5:1 pour le texte des badges et le texte secondaire (dates), 3:1 pour les bordures des champs.
- **Zoom 200 % et 320 px :** aucun texte ne doit être coupé sans moyen de le lire.

## 12. Limites WeWeb connues sur cet écran

| Règle | Contournement appliqué | Écart restant |
|---|---|---|
| FO-01 / FO-39 Libellés | texte `label` au-dessus de chaque filtre, ordre libellé → champ → erreur dans l'arbre | pas de lien programmatique libellé ↔ champ |
| AC-24 Nom de la grille | `h2` visible juste au-dessus | la grille n'a pas de nom accessible |
| AC-22 Annonces | compteur de résultats et erreurs en texte visible, jamais seulement dans un toast | rien n'est annoncé au lecteur d'écran |
| AC-11 Repères | hiérarchie `h1` / `h2` | pas de `main` / `nav` |
| AC-19 Boutons-icônes | chips « × » avec le libellé du filtre dans le texte du bouton ; pagination avec du texte | si une icône seule subsiste, elle n'a pas de nom accessible |

---

**Auto-revue avant livraison (K-15) :** trois corrections apportées pendant la relecture.

1. Ajout de l'état 7 (rafraîchissement en erreur avec conservation des lignes), qui manquait (ST-08).
2. Retour en page 1 imposé à chaque changement de filtre, sinon on tombe sur des pages vides.
3. Ajout du compteur `requestId` contre les réponses qui arrivent dans le désordre.

**Conflits ouverts :** aucun, faute de charte client. Les tokens de couleur restent à brancher dès que le `DESIGN.md` existe.

**Valeurs par défaut modifiées :** aucune.

---

Ma recommandation : trancher d'abord les questions 1, 2 et 4, car elles changent la structure de l'écran. Les autres peuvent prendre la valeur proposée.
