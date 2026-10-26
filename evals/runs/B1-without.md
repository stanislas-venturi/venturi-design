# B1 without

- Date: 2026-10-26T16:37
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: none
- Exit code: 0; turns: 5

## Prompt

Rédige la spec d'un écran WeWeb « Liste des commandes » pour une appli métier WeWeb + Supabase : filtres (statut, client, période), pagination, états vide et erreur. Colonnes : référence, client, date, montant TTC, statut. Ne construis rien dans WeWeb : livre la spec en Markdown dans ta réponse.

## Tool trace

- Bash: command=ls ~/"Claude Code/ux-doctrine/" 2>&1; ls ~/.claude/skills/ | grep -i venturi; ls -d ~/"Claude Code"/agence-context ~/agence-context 2>&1
  - error: This Bash command contains multiple operations. The following parts require approval: ls ~/"Claude Code/ux-doctrine/" 2>&1; ls ~/.claude/skills/, grep -i venturi; ls -d ~/"Claude Code"/agence-context 
- ToolSearch: {"query": "select:mcp__graphify__query_graph", "max_results": 1}
- Read: file_path=~/Claude Code/ux-doctrine/decisions.md
- mcp__graphify__query_graph: {"question": "WeWeb Supabase liste commandes pagination filtres état vide erreur leçons décisions", "token_budget": 1500}
  - error: Claude requested permissions to use mcp__graphify__query_graph, but you haven't granted it yet.

## Final answer

# Spec — Écran « Liste des commandes » (WeWeb + Supabase)

> **Sources** : doctrine UX `decisions.md` (D1–D44), seule source de design disponible car `venturi-design` n'existe pas encore.
> **Graphe d'agence non consulté** : l'outil graphify m'a été refusé. Je n'ai donc vérifié ni les leçons ni les décisions passées sur des listes WeWeb. À faire avant validation.
> **Légende** : **[INF]** = choix que j'ai déduit, à confirmer. **[Q]** = question ouverte, en fin de document.

---

## 1. Objectif

L'utilisateur métier retrouve vite une commande ou un groupe de commandes. Il peut filtrer par statut, par client et par période, puis ouvrir le détail d'une commande. L'écran sert à consulter : on n'y crée ni n'y modifie rien.

**Hors périmètre** : création ou édition de commande, actions groupées, export CSV, tri multi-colonnes. **[Q1]**

## 2. Page WeWeb

| Élément | Valeur |
|---|---|
| Page | `Commandes`, route `/commandes` (une page par écran, dans le shell de l'app) |
| Accès | Utilisateur connecté. Rôles autorisés **[Q2]** |
| Titre H1 | « Commandes » |
| Action principale | Aucune sur cet écran (D4). Si un bouton « Nouvelle commande » est prévu un jour, ce sera le seul bouton principal. **[Q1]** |

## 3. Données (Supabase)

### 3.1 Source

Une vue de lecture **[INF]** joint la commande et son client, pour éviter les requêtes en N+1 dans WeWeb :

```sql
create view public.orders_list_v
with (security_invoker = true) as
select
  o.id,
  o.reference,
  o.ordered_at,
  o.total_ttc_cents,      -- [INF] montant stocké en centimes (integer)
  o.currency,             -- [INF] 'EUR' par défaut
  o.status,               -- enum order_status [Q3]
  c.id   as customer_id,
  c.name as customer_name
from public.orders o
join public.customers c on c.id = o.customer_id;
```

- `security_invoker = true` : la vue applique les RLS de `orders` et `customers`. **Obligatoire.** Sans cette option, la vue contourne les RLS.
- Index : `orders(ordered_at desc)`, `orders(status)`, `orders(customer_id)`.
- Les montants viennent de la base. Aucun calcul de TTC côté front (vérité des données, D37).

### 3.2 Requête

Pagination **côté serveur** : on ne charge jamais toute la table.

| Paramètre | Règle |
|---|---|
| Statut | `status in (…)`, multi-sélection. Vide = tous |
| Client | `customer_id = :id` |
| Période | `ordered_at >= :from` et `ordered_at < :to + 1 jour` (bornes incluses, fuseau `Europe/Paris` **[INF]**) |
| Tri | `ordered_at desc` par défaut (D31). Tri au clic possible sur Date, Montant, Référence **[INF]** |
| Pagination | `range(offset, offset + pageSize - 1)`, `count: 'exact'` |
| Taille de page | 25 **[INF]** |

### 3.3 Liste des clients pour le filtre

Recherche côté serveur (`ilike '%terme%'` sur `customers.name`) : 20 résultats au plus, déclenchée après 300 ms de pause dans la saisie (D31), à partir de 2 caractères **[INF]**. Une liste déroulante qui charge tous les clients ne tient pas la charge au-delà de quelques centaines.

## 4. Mise en page

```
┌──────────────────────────────────────────────────────────────┐
│ Commandes                                                    │
│ 1 248 commandes                                              │
├──────────────────────────────────────────────────────────────┤
│ [Statut ▾] [Client ▾ (recherche)] [Période ▾]  Réinitialiser │
│ Filtres actifs : (Livrée ×) (Client : Dupont SA ×)           │
├──────────────────────────────────────────────────────────────┤
│ Référence ↕ │ Client      │ Date ↓     │ Montant TTC ↕│ Statut│
│ CMD-0042    │ Dupont SA   │ 24/10/2026 │   1 250,00 € │ ● Livrée│
│ …                                                            │
├──────────────────────────────────────────────────────────────┤
│ 1–25 sur 1 248        [‹ Précédent] Page 1 / 50 [Suivant ›]  │
└──────────────────────────────────────────────────────────────┘
```

## 5. Filtres

| Filtre | Composant | Comportement |
|---|---|---|
| **Statut** | Multi-sélection à cases | Libellés métier en français. Valeurs : **[Q3]** |
| **Client** | Combobox avec recherche (§3.3) | Une seule valeur. Bouton pour effacer |
| **Période** | Raccourcis + plage de dates | Raccourcis : Aujourd'hui, 7 derniers jours, 30 derniers jours, Ce mois-ci, Plage personnalisée. Valeur par défaut : **[Q4]** |

Règles communes :
- Le filtre s'applique dès qu'on change une valeur, sans bouton « Filtrer » **[INF]**. Chaque changement renvoie à la page 1.
- Les filtres actifs s'affichent en pastilles, chacune avec un bouton × (nom accessible : « Retirer le filtre Statut : Livrée »).
- « Réinitialiser les filtres » n'apparaît que si au moins un filtre est actif.
- Plage invalide (date de début après la date de fin) : message sous le champ, et la requête n'est pas lancée.
- **Les filtres, le tri et la page sont gardés dans l'URL** (`?status=delivered,shipped&customer=…&from=…&to=…&page=2&sort=-ordered_at`). Le lien se partage et le retour arrière fonctionne. **[INF]**
- WeWeb : on lit directement la valeur exposée par chaque champ (`variables['<uid>-value']`). On ne crée pas de variable globale pour la recopier.

## 6. Colonnes

| Colonne | Format | Alignement | Tri |
|---|---|---|---|
| Référence | Texte brut, police monospace ou chiffres tabulaires. **Lien vers le détail** `/commandes/:id` **[Q5]** | Gauche | Oui |
| Client | `customer_name`, tronqué avec infobulle au-delà de la largeur | Gauche | Non **[INF]** |
| Date | `dd/MM/yyyy` (fr-FR) | Gauche | Oui (défaut, décroissant) |
| Montant TTC | `Intl.NumberFormat('fr-FR', {style:'currency', currency})` depuis les centimes, chiffres tabulaires | **Droite** | Oui |
| Statut | Badge = **pastille de couleur + libellé**, jamais la couleur seule (D37, D38). Couleurs désaturées et distinctes | Gauche | Non |

- Cellule sans valeur : « – » atténué (D32).
- Toute la ligne est cliquable vers le détail. Le vrai lien reste sur la référence, pour le clavier et le clic du milieu.
- Le tri est annoncé par `aria-sort` sur l'en-tête actif.

## 7. États

| État | Déclencheur | Affichage |
|---|---|---|
| **Chargement initial** | Première requête | Squelette de 5 à 8 lignes à la structure du tableau. Pas de spinner plein écran |
| **Rechargement** | Changement de filtre, de page ou de tri | Les lignes déjà affichées restent visibles, atténuées, avec un indicateur discret. Pagination désactivée pendant la requête (D28). Seule la dernière requête est prise en compte (on ignore les réponses arrivées dans le désordre) |
| **Vide, aucune donnée** | `count = 0` sans filtre | « Aucune commande pour le moment. » + une ligne d'explication (« Les commandes apparaîtront ici dès leur création. ») **[Q1]** |
| **Vide, filtres** | `count = 0` avec filtres | « Aucune commande ne correspond à ces filtres. » + bouton « Réinitialiser les filtres ». Les filtres restent visibles et modifiables |
| **Erreur** | Échec réseau ou Supabase | Bandeau dans la zone du tableau : « Impossible de charger les commandes. » + bouton « Réessayer ». Les filtres sont conservés. Le détail technique part dans les logs, pas à l'écran. On n'affiche jamais une liste vide à la place d'une erreur |
| **Erreur de droits** | 401 ou 403 | Session expirée : redirection vers la connexion avec retour sur la page. Accès refusé : « Vous n'avez pas accès aux commandes. » |
| **Page hors limites** | `?page=` au-delà du total | On ramène à la dernière page valide |

Les messages d'état sont annoncés aux lecteurs d'écran (`role="status"` ; `role="alert"` pour l'erreur).

## 8. Pagination

- Texte : « 1–25 sur 1 248 ». Boutons « Précédent » et « Suivant » avec numéro de page.
- Précédent est désactivé sur la page 1, Suivant sur la dernière.
- Au changement de page, on remonte en haut du tableau et le focus va sur le tableau.
- Choix de la taille de page (25, 50, 100) : **[Q6]**

## 9. Accessibilité (WCAG 2.2 AA, D33)

- Vrai `<table>` sémantique avec `<th scope="col">`, ou le composant tableau accessible de l'agence (D34).
- Tous les filtres sont utilisables au clavier, avec un focus visible et des libellés explicites.
- Contraste AA pour le texte et les badges, y compris le « – » atténué (au moins 4,5:1).
- Zones cliquables de 24×24 px au minimum.

## 10. Responsive

- ≥ 1 024 px : tableau complet.
- < 768 px : chaque ligne devient une carte (référence + statut, puis client, puis date et montant). Les filtres passent dans un panneau « Filtres (n) ». **[INF]**

## 11. Critères d'acceptation

1. Avec 10 000 commandes, l'écran ne charge que 25 lignes par requête.
2. Statut + client + période se combinent en ET. Le total affiché correspond à `count`.
3. Recharger la page avec la même URL redonne les mêmes filtres, le même tri et la même page.
4. Un utilisateur sans droit sur une commande ne la voit pas (RLS vérifiée avec deux comptes).
5. Les deux états vides et l'état d'erreur sont reproductibles. « Réessayer » relance la requête sans perdre les filtres.
6. Montants au format fr-FR, alignés à droite, identiques à la base au centime près.
7. Le statut est lisible sans la couleur (libellé présent).
8. Tout le parcours (filtrer, trier, paginer, ouvrir une commande) se fait au clavier.

## 12. Questions ouvertes

- **[Q1]** L'écran reste-t-il en lecture seule ? Y a-t-il un bouton « Nouvelle commande », un export ou des actions groupées ?
- **[Q2]** Quels rôles voient quelles commandes (tout le monde, ou par commercial, par agence…) ? Cela fixe les politiques RLS.
- **[Q3]** Liste exacte des statuts, avec leurs libellés et leur ordre (ex. brouillon, validée, expédiée, livrée, annulée) ?
- **[Q4]** Période par défaut : aucune, ou 30 derniers jours ?
- **[Q5]** La page de détail `/commandes/:id` existe-t-elle déjà, ou faut-il aussi la spécifier ?
- **[Q6]** Taille de page fixe à 25, ou modifiable par l'utilisateur ?
- **[Q7]** Schéma réel : montant en centimes ou en `numeric` ? Une seule devise ou plusieurs ? Le nom de la table client est-il bien `customers` ?
- **[Q8]** Le projet a-t-il une charte client (DESIGN.md) ? Si oui, les couleurs de statut sont à arbitrer selon D37 et D38.

---

**Prochaine étape** : réponds aux questions Q1 à Q8 et autorise graphify, pour que je vérifie ce que l'agence a déjà fait sur ce type d'écran. Je mettrai ensuite la spec à jour.
