# B1 with-final

- Date: 2026-10-26T17:38
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: none
- Exit code: 0; turns: 13

## Prompt

Rédige la spec d'un écran WeWeb « Liste des commandes » pour une appli métier WeWeb + Supabase : filtres (statut, client, période), pagination, états vide et erreur. Colonnes : référence, client, date, montant TTC, statut. Ne construis rien dans WeWeb : livre la spec en Markdown dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/floor.md" "$D/defaults.md" "$D/references/surfaces/
  - error: Quoted text in this command can't be checked before it runs
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/surfaces/app-weweb.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/tables-dense.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/weweb-limits.md
- Glob: pattern=DESIGN.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/process.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/build.md

## Final answer

Spec ci-dessous, rédigée selon la doctrine `venturi-design`. Rien n'a été construit dans WeWeb.

**À savoir avant de lire :**
- **Pas de charte client.** Aucun `DESIGN.md` dans le repo, donc la spec suit les valeurs par défaut de l'agence. Je n'ai inventé aucune identité visuelle.
- **Graphe d'agence non consulté.** Aucun client n'est nommé, donc je n'ai pas interrogé `agence-context`. Si c'est un projet client, il faut le faire avant de valider cette spec.
- **Hypothèses.** Le texte marqué **[H]** est de l'inférence, pas un fait. Les questions ouvertes (§ 0) bloquent la validation.

---

# Spec écran — Liste des commandes

**Surface :** App WeWeb + Supabase · **Cible accessibilité :** WCAG 2.2 AA (D33)
**Statut :** brouillon, à valider · **Version :** 0.1 · 26/10/2026

## 0. Questions ouvertes (bloquantes)

| # | Question | Hypothèse retenue en attendant |
|---|---|---|
| Q1 | Quelle est la liste exacte des statuts de commande et leurs transitions ? | [H] dictionnaire d'exemple au § 5, à remplacer |
| Q2 | Quelle date afficher : création, commande ou livraison ? | [H] `ordered_at` (date de commande) |
| Q3 | L'utilisateur peut-il créer une commande depuis cet écran ? | [H] oui, bouton « Créer une commande » |
| Q4 | Un écran « Détail commande » existe-t-il ? | [H] oui, page `/commandes/:id` |
| Q5 | Quels rôles voient quelles commandes (RLS) ? Un rôle peut-il ne rien voir ? | [H] RLS filtre par organisation ; rôle `viewer` en lecture seule |
| Q6 | Ajouter une colonne Montant HT ? La doctrine (TB-02) groupe HT et TTC | [H] non, TTC seul comme demandé |
| Q7 | Volume attendu de commandes et de clients ? | [H] < 100 000 commandes ; > 15 clients, donc un champ de recherche (combobox) |
| Q8 | Faut-il des actions groupées ou un export ? | [H] hors périmètre v1 |

## 1. Objectif

Retrouver une commande vite et voir où en sont les commandes, avec trois filtres : statut, client et période. Depuis la liste, l'utilisateur ouvre le détail d'une commande.

## 2. Données (Supabase)

**Source [H] :** une vue `orders_list` (security invoker, la RLS de `orders` s'applique) :

| Champ | Type | Origine |
|---|---|---|
| `id` | uuid | `orders.id` |
| `reference` | text, unique | `orders.reference` |
| `client_id` | uuid | `orders.client_id` |
| `client_name` | text | `clients.name` |
| `ordered_at` | timestamptz | `orders.ordered_at` |
| `amount_ttc` | numeric(12,2) | `orders.amount_ttc` |
| `status` | enum `order_status` | `orders.status` |

**Requête :**
- Filtres côté serveur :
  - `status in (...)` ;
  - `client_id = ?` ;
  - `ordered_at >= début 00:00` et `ordered_at < (fin + 1 jour) 00:00`, en heure de Paris (Europe/Paris), bornes incluses pour l'utilisateur.
- Tri par défaut : `ordered_at desc, id desc`. Le tri a toujours un départage sur l'`id` (TB-11).
- Pagination serveur : `range(from, to)` avec `count=exact` pour le total.
- Index à prévoir : `(ordered_at desc, id desc)`, `(status)` et `(client_id)`.
- Liste des clients pour le filtre : recherche côté serveur sur `clients.name`, avec un délai de 300 ms après la frappe et 10 résultats maximum (FO-23).

## 3. Structure de l'écran

```
h1  Commandes                                   [Créer une commande]  ← seul bouton principal (D4)
──────────────────────────────────────────────────────────────────────
Barre de filtres
  Statut ▾ (multi)   Client (recherche)   Du [JJ/MM/AAAA]  Au [JJ/MM/AAAA]
Chips actifs : [Statut : Livrée ×] [Client : Dupont SA ×]   Réinitialiser les filtres
──────────────────────────────────────────────────────────────────────
h2  Liste des commandes            « 1–50 sur 1 284 commandes »  (texte visible)
┌ Référence │ Client │ Date ▼ │ Montant TTC (€) │ Statut ┐   ← en-tête collant
│ CMD-1042  │ …      │ 26/10/2026 │ 1 234,56 │ [Livrée] │
└──────────────────────────────────────────────────────┘
Pagination :  Lignes par page [50 ▾]   ‹ Précédent  1 2 3 … 26  Suivant ›
```

## 4. Colonnes

| # | En-tête | Contenu | Alignement | Tri | Règles |
|---|---|---|---|---|---|
| 1 | Référence | `reference`, lien vers le détail | gauche | oui | Colonne figée au défilement horizontal (TB-06). C'est un vrai lien ; un clic sur la ligne fait la même chose, en bonus (TB-24) |
| 2 | Client | `client_name` | gauche | oui | Coupé à 2 lignes, nom complet en infobulle (TB-08). Valeur absente : tiret « – » grisé (D32) |
| 3 | Date | `ordered_at` en JJ/MM/AAAA | gauche, chiffres à chasse fixe | oui (défaut ↓) | Infobulle « 26 oct. 2026 à 14:05 ». Tri sur la vraie date, côté serveur (TB-05) |
| 4 | Montant TTC (€) | `1 234,56` | **droite**, chiffres à chasse fixe | oui | Format fr-FR, 2 décimales. Le « € » est dans l'en-tête, pas répété dans chaque cellule (TB-09). Jamais tronqué. 0 s'affiche « 0,00 » ; une valeur absente s'affiche « – » (TB-10) |
| 5 | Statut | badge texte + couleur | gauche | oui | Toujours un libellé, jamais la couleur seule (D38, AC-04) |

- **Hauteur de ligne :** 40 px. Un filet de 1 px sépare les lignes, sans grille complète (TB-07, TB-38).
- **Actions par ligne :** aucune en v1. L'accès au détail passe par le lien.
- **Tri :** l'en-tête de colonne entier est cliquable, avec une seule flèche active à la fois (TB-12).

## 5. Dictionnaire des statuts [H, à remplacer après Q1]

| Code | Libellé | Couleur (token désaturé) | Icône | Sens |
|---|---|---|---|---|
| `draft` | Brouillon | `status-neutral` | crayon | En cours de saisie |
| `confirmed` | Confirmée | `status-info` | coche | Validée par le client |
| `shipped` | Expédiée | `status-progress` | camion | Partie de l'entrepôt |
| `delivered` | Livrée | `status-success` | colis | Reçue |
| `cancelled` | Annulée | `status-danger` | croix | Ne sera pas honorée |

- Le texte de chaque badge atteint un contraste de 4,5:1 sur sa teinte de fond (AC-02).
- Libellés identiques dans le filtre, les badges et l'écran de détail (ST-30).

## 6. Filtres

| Filtre | Composant | Libellé visible | Application | Défaut |
|---|---|---|---|---|
| Statut | menu à choix multiples | « Statut » | immédiate | tous |
| Client | champ de recherche avec suggestions, 2 lignes par résultat (nom, puis ville ou code [H]) | « Client » | immédiate à la sélection | tous |
| Période | 2 champs date « Du » / « Au », saisie JJ/MM/AAAA, calendrier en aide | « Du », « Au » | dès que la date saisie est valide | vide (toute la période) |

**Règles communes :**
- Le libellé est au-dessus du champ, jamais seulement en texte indicatif dans le champ (FO-01).
- Formats de date acceptés à la saisie : 3/9/26, 03.09.2026 (FO-20).
- Si « Du » est après « Au » : erreur sous le champ « Au » : « La date de fin doit être postérieure au 12/10/2026 ». La saisie est conservée et aucune requête n'est envoyée (FO-07, FO-12).
- Chaque filtre actif apparaît en chip supprimable (« Statut : Livrée × »).
- Le bouton « Réinitialiser les filtres » apparaît dès qu'un filtre diffère du défaut. Il ramène à la vue par défaut, avec le tri par date décroissante (TB-14).
- Tout changement de filtre ramène à la page 1.

**Paramètres d'URL (TB-16) :** `?statut=livree,expediee&client=<uuid>&du=2026-10-01&au=2026-10-31&tri=date.desc&page=3&taille=50`
- Au chargement de la page, les filtres sont relus depuis l'URL.
- Au retour depuis le détail, l'utilisateur retrouve la même page et les mêmes filtres.

## 7. Pagination

- 50 lignes par page par défaut, au choix 25, 50 ou 100 (TB-19).
- Le texte visible « 1–50 sur 1 284 commandes » sert aussi de compteur de résultats (contournement AC-22).
- Boutons « Précédent » et « Suivant », désactivés aux extrémités, avec numéros de page abrégés (1 2 3 … 26).
- Une page demandée dans l'URL au-delà de la dernière ramène à la dernière page.
- Pas de défilement infini (TB-18).

## 8. Table des états (ST-01)

Trois indicateurs de chargement, posés par le workflow : `isLoading`, `loadedOk`, `loadError`. Aucun état vide ne s'affiche avant un chargement réussi (ST-02).

| État | Déclencheur | Affichage | Texte | Action |
|---|---|---|---|---|
| Chargement initial | 1er appel en cours | 8 lignes squelettes à la largeur des colonnes ; filtres visibles. Délai d'affichage 200 ms, présence minimale 400 ms (TB-27) | — | — |
| Rechargement (filtre, tri, page) | appel en cours, données présentes | Lignes atténuées + fine barre de progression ; le tableau ne se vide pas | — | Filtres utilisables |
| Vide, premier usage | `loadedOk`, total = 0, aucun filtre | Bloc centré dans la zone du tableau, sans illustration | **Aucune commande pour l'instant.** Les commandes de vos clients apparaîtront ici. | Bouton « Créer une commande » (Q3) |
| Vide, aucun résultat | `loadedOk`, total = 0, ≥ 1 filtre | Barre de filtres et chips restent visibles (ST-14) | **Aucune commande ne correspond à :** statut Livrée, client Dupont SA, du 01/10/2026 au 31/10/2026. | « Réinitialiser les filtres » ; chaque chip reste supprimable |
| Partiel | valeur manquante dans une ligne | Tiret « – » grisé dans la cellule | — | — |
| Erreur, 1er chargement | `loadError`, pas de données | Message dans la zone du tableau, pas en page entière ni dans un toast (ST-08, ST-20) | **Les commandes n'ont pas pu être chargées** : le serveur ne répond pas. Vos filtres sont conservés. | « Réessayer » |
| Erreur, rechargement | `loadError`, données déjà affichées | Les lignes précédentes restent ; bandeau au-dessus du tableau | **Actualisation impossible.** Données affichées : celles de 14:32. | « Réessayer » |
| Hors ligne | `navigator.onLine = false` | Un seul bandeau persistant en haut du contenu (ST-10) | **Connexion perdue.** La liste ne peut pas être actualisée. | Rechargement automatique au retour de la connexion, puis toast « Connexion rétablie » |
| Accès refusé | rôle sans droit de lecture (Q5) | Remplace la zone du tableau | **Cette liste est réservée aux rôles Commercial et Admin.** Contactez votre administrateur pour obtenir l'accès. | Lien vers l'accueil |
| Succès | `loadedOk`, total > 0 | Tableau + compteur + pagination | « 1–50 sur 1 284 commandes » | — |

**Lectures en échec :** 2 nouvelles tentatives automatiques avec un court délai, avant d'afficher l'erreur (ST-09).

**Accès refusé :** la RLS renvoie 0 ligne sans erreur. On ne peut donc pas distinguer « rien à voir » d'« accès refusé » à partir des données. Le rôle doit être vérifié avant la requête [H].

## 9. Mise en œuvre WeWeb

1. **Chargement par workflow.** Une collection WeWeb n'expose pas d'erreur : le chargement passe par un workflow `fetchOrders` avec une branche d'erreur. Il pose `isLoading`, `loadedOk` et `loadError`, et garde les dernières données reçues.
2. **Valeurs des filtres.** Les valeurs sont lues directement dans les variables natives des champs (`variables['<uid>-value']`), puis synchronisées avec les paramètres d'URL. Pas de variable globale qui recopie chaque champ.
3. **Grille de données native.** Mise en page fixe avec une hauteur définie, pour que l'en-tête reste visible au défilement. Un titre `h2` « Liste des commandes » juste au-dessus sert de nom à la grille (contournement AC-24).
4. **Titres.** Un seul `h1` « Commandes » (AC-12).
5. **Libellés des filtres.** Ce sont des textes avec la balise `label`. Ordre dans l'arbre : libellé, champ, aide, erreur (contournement FO-39).
6. **Éléments interactifs.** Les actions sont de vrais boutons, la référence est un vrai lien, et chacun a un style de focus visible (contraste 3:1). Pas de `div` cliquable (AC-06, AC-08).
7. **Montants.** Mise en forme via `Intl.NumberFormat('fr-FR', { minimumFractionDigits: 2 })` et chiffres à chasse fixe (`font-variant-numeric: tabular-nums`).
8. **Petits écrans (< 768 px).** Défilement horizontal du tableau avec la colonne Référence figée (TB-31). Le mobile n'est pas prioritaire (D20).
9. **Style.** Espacements sur l'échelle 4/8, une seule police. Le survol fonce légèrement la couleur, sans jamais baisser l'opacité (D39).

## 10. Recette

**Données pires cas (TB-37) :**
- montant `-123 456 789,00` ;
- nom de client de 80 caractères et plus ;
- volumes de 0, 1 et 1 000+ commandes ;
- largeur d'écran de 320 px.

**États à forcer (ST-38) :** chacun des états du § 8, réseau lent (outils de développement du navigateur), passage hors ligne, compte `viewer`.

**Clavier (AC-37), environ 10 minutes :** Tab dans les filtres, les chips, le tri, les liens et la pagination ; Échap ferme les menus ; le focus reste toujours visible.

**Persistance :** ouvrir le détail depuis la page 3 filtrée, puis revenir : même page, mêmes filtres.

**Tri :** le tri porte bien sur toutes les données côté serveur, pas sur la seule page affichée.

## 11. Hors périmètre v1

Export, actions groupées, colonnes masquables, modification dans le tableau, totaux.

---

## Rapport de livraison (M-21)

| Élément | Statut | Où et pourquoi |
|---|---|---|
| Filtres statut, client, période | Fait | § 6 |
| Pagination | Fait | § 7 |
| États vide et erreur | Fait | § 8, plus les 6 autres états exigés par ST-01 |
| Colonnes demandées | Fait | § 4 |
| Construction WeWeb | Non fait | Exclue par la demande |

**Relecture contre les règles non négociables (K-15) :** ajouté pendant la passe :
- l'état « accès refusé » distinct de l'état vide, puisque la RLS renvoie 0 ligne sans erreur ;
- l'erreur de période placée sous le champ « Au » plutôt que dans un toast ;
- le « € » déplacé dans l'en-tête de la colonne montant.

**Limites WeWeb connues :**
- la grille de données n'a pas de nom accessible ;
- les libellés ne sont pas reliés techniquement aux champs ;
- le compteur de résultats n'est pas annoncé aux lecteurs d'écran ;
- la page n'a pas de repères de structure (`main`, `nav`).

**Conflits ouverts :** aucun, faute de charte client.

**Défauts de la doctrine contournés :** aucun.

---

Valides-tu les hypothèses Q1 à Q8, en particulier la liste des statuts (Q1) et la question de la colonne HT (Q6) ? Je mettrai la spec à jour avec tes réponses.
