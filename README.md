# venturi-design

Plugin Claude Code qui porte la doctrine UX/UI de l'agence Venturi AI. Chaque session Claude
applique la même doctrine, sur toutes les machines : pour concevoir un écran, une page ou un
visuel, pour relire et noter un écran existant, et pour poser la charte d'un client.

**Surfaces couvertes** : applications métier WeWeb + Supabase, prototypes HTML, sites et
landing pages, visuels marketing générés.

**Contenu** : 705 principes (sources : chaîne Tim Gabe, reels, supplément B2B, NegoFlow
Marketing) et 57 décisions d'arbitrage (D1 à D57), une skill, un agent de relecture et un
contrôle HTML.

## Sommaire

1. [Prérequis](#prérequis)
2. [Installation](#installation)
3. [Mise à jour, désactivation, désinstallation](#mise-à-jour-désactivation-désinstallation)
4. [Utilisation](#utilisation)
5. [Ordre de priorité et niveaux des règles](#ordre-de-priorité-et-niveaux-des-règles)
6. [Dépannage](#dépannage)
7. [Structure du dépôt](#structure-du-dépôt)
8. [Contribuer](#contribuer)
9. [Changelog](#changelog)

## Prérequis

- **Claude Code** installé (CLI, app de bureau ou extension IDE) et connecté
  (`claude auth login`).
- **Accès au dépôt** : il est privé, sous le compte GitHub `venturi-ai`. Demander une
  invitation de collaborateur à Stanislas, l'accepter, puis vérifier que `git` ou `gh` est
  connecté à ce compte GitHub sur la machine (`gh auth status`).
- **Node.js** pour le contrôle HTML. **Python 3** et **uv** seulement pour contribuer.

## Installation

À faire une fois par machine. Le plugin s'installe pour l'utilisateur (scope `user`) et sert
ensuite dans tous les projets.

### Depuis un terminal (recommandé)

Fonctionne partout, y compris quand on utilise l'app de bureau.

```bash
claude plugin marketplace add venturi-ai/venturi-design
```

```bash
claude plugin install venturi-design@venturi-design
```

### Depuis une session Claude Code en terminal

```
/plugin marketplace add venturi-ai/venturi-design
/plugin install venturi-design@venturi-design
```

### Vérifier

```bash
claude plugin list
```

La ligne `venturi-design@venturi-design` doit afficher la version et `✔ enabled`. Dans une
nouvelle session, deux éléments deviennent disponibles :

- la skill `venturi-design:venturi-design` ;
- l'agent `venturi-design:venturi-design-reviewer`.

Les sessions déjà ouvertes ne voient le plugin qu'après redémarrage.

## Mise à jour, désactivation, désinstallation

| Action | Commande |
|---|---|
| Récupérer la dernière version | `claude plugin marketplace update venturi-design` puis `claude plugin update venturi-design@venturi-design` |
| Désactiver sans désinstaller | `claude plugin disable venturi-design@venturi-design` |
| Réactiver | `claude plugin enable venturi-design@venturi-design` |
| Désinstaller | `claude plugin uninstall venturi-design@venturi-design` |
| Retirer la marketplace | `claude plugin marketplace remove venturi-design` |

La mise à jour automatique d'une marketplace privée demande un jeton GitHub sur la machine.
Sans jeton, lancer la mise à jour à la main après chaque nouvelle version (voir le
[changelog](#changelog)).

## Utilisation

La skill se déclenche d'elle-même sur le travail de design des projets de l'agence et des
clients. Pour être sûr qu'elle est utilisée, la nommer dans la demande (« avec
venturi-design ») ou l'appeler directement :

```
/venturi-design:venturi-design
```

Elle ne se déclenche pas pour du code sans effet sur l'interface (back, SQL, workflows de
données) ni pour des questions d'UI générales sans lien avec un projet Venturi.

### Comment elle travaille

1. Elle identifie la **surface** (app WeWeb, prototype HTML, site, visuel) et le **mode**
   (construction, relecture, charte client). Elle pose la question si la demande est floue.
2. Elle lit le **plancher** (`floor.md`, règles non négociables), puis le `DESIGN.md` du
   client à la racine du dépôt courant, puis les **défauts** de l'agence (`defaults.md`).
3. Elle ne charge que les références utiles à la tâche (fichier de surface et quelques
   thèmes), jamais toute la doctrine.
4. Elle signale tout conflit entre la charte du client et la doctrine au lieu de trancher
   seule, avec deux ou trois options.

Elle répond en français. Code, identifiants et messages de commit restent en anglais.

### Mode Construction (par défaut)

Pour concevoir ou construire un écran, une page ou un visuel. La skill s'auto-relit avant de
livrer et termine par un compte rendu de livraison.

Exemples de demandes :

- « Avec venturi-design, construis la popup de création de facture dans WeWeb : client,
  date, lignes d'articles, total TTC. »
- « Fais un prototype HTML de la liste des commandes, avec filtres et pagination. »
- « Conçois la landing page de lancement du module Stock. »
- « Génère un visuel LinkedIn pour annoncer la nouvelle fonctionnalité d'export. »

### Mode Relecture

Pour auditer un écran existant. Le rapport donne :

- les constats classés de P0 (bloquant) à P3 (finition), chacun avec la règle enfreinte et
  une correction concrète ;
- une note sur 10 sur six axes : accessibilité, formulaires et saisie, états, hiérarchie et
  mise en page, cohérence avec la charte, textes ;
- un verdict : « à reprendre » (au moins un P0), « livrable » (aucun P0 et chaque axe
  noté à 7 ou plus) ou « livrable avec réserves ».

Exemples de demandes :

- « Relis cet écran en mode relecture venturi-design » avec une capture d'écran.
- « Fais une relecture venturi-design de la page Commandes du staging NegoFlow. »
- « Relis `prototype/index.html` avec venturi-design. »

Fournir la matière : capture, URL, code ou page WeWeb. La session principale la rassemble
(navigation en lecture seule, aucune modification de données sans accord), passe le
contrôle HTML sur les livrables HTML, puis confie le tout à l'agent
`venturi-design-reviewer`. Cet agent n'a pas de navigateur : il note uniquement ce qu'il
reçoit, avec une grille fixe, pour que les mêmes constats donnent toujours les mêmes notes.

### Mode Charte client

Pour créer ou vérifier le `DESIGN.md` d'un client, à la racine de son dépôt, au format
Impeccable/Stitch (jetons en en-tête, règles nommées). Le modèle de départ est
[`templates/DESIGN.md`](plugins/venturi-design/skills/venturi-design/templates/DESIGN.md).
La skill liste aussi les choix du client qui touchent au plancher, pour arbitrage.

Exemples de demandes :

- « Crée le DESIGN.md de ce client avec venturi-design, à partir de sa charte PDF. »
- « Vérifie le DESIGN.md de ce dépôt contre la doctrine venturi-design. »

Sans `DESIGN.md`, la skill le signale et propose ce mode. Ce n'est pas bloquant : elle
travaille alors avec les défauts de l'agence sur le contenu existant, sans inventer de
marque.

### Contrôle HTML

Contrôle sans dépendance des livrables HTML/CSS. Il signale sans bloquer (code de sortie 0),
au format `fichier:ligne règle message`. Règles : `missing-lang`, `input-unlabelled`,
`login-autocomplete-off`, `focus-removed`, `font-default`, `gradient-text`,
`image-not-webp`, `em-dash`.

Depuis ce dépôt :

```bash
node plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs chemin/vers/page.html
```

Depuis le plugin installé (remplacer `1.0.0` par la version installée) :

```bash
node ~/.claude/plugins/cache/venturi-design/venturi-design/1.0.0/skills/venturi-design/scripts/lint-html.mjs chemin/vers/page.html
```

En mode Relecture, la skill le lance elle-même.

## Ordre de priorité et niveaux des règles

1. **Le plancher de la doctrine ne se négocie pas** : contraste, focus, clavier, statut
   jamais signalé par la couleur seule, formulaires, tableaux, états, vérité des données,
   mécaniques limites.
2. **L'identité du client l'emporte** : palette, typo, espacements, rayons, imagerie, voix.
3. **Puis les défauts de la doctrine.**

Tout conflit entre ces niveaux est signalé à l'humain, jamais tranché en silence (D22, D37).

| Niveau | Effet |
|---|---|
| `floor` | Respecté sans exception. Une violation est un P0 en relecture. |
| `default` | S'applique sauf raison écrite, consignée dans le `DESIGN.md` du client (section « Overrides of agency defaults »). Une dérogation sans raison est un P1. |
| `finish` | Qualité visuelle et émotion, une fois le plancher et la structure en place. |
| `platform-limit` | Règle du plancher que la plateforme ne permet pas nativement (WeWeb aujourd'hui). Le contournement natif décrit dans `references/weweb-limits.md` est obligatoire. L'écart est signalé comme limite connue, jamais noté P0. |

## Dépannage

| Symptôme | Cause probable et solution |
|---|---|
| La skill ne se déclenche pas | Session ouverte avant l'installation : en ouvrir une nouvelle. Sinon, nommer « venturi-design » dans la demande ou appeler `/venturi-design:venturi-design`. |
| `marketplace add` échoue (dépôt introuvable, 404) | Invitation au dépôt non acceptée, ou compte GitHub de la machine différent. Vérifier avec `gh auth status`. |
| `/plugin` indisponible dans l'app de bureau | Les commandes `/plugin` ouvrent une fenêtre de terminal. Passer par `claude plugin …` dans un terminal. |
| Ancienne version après une publication | Lancer `claude plugin marketplace update venturi-design` puis `claude plugin update venturi-design@venturi-design`. |
| Une autre skill de design contredit venturi-design | venturi-design l'emporte (D22). Ajouter la règle de priorité au `CLAUDE.md` global si elle n'y est pas déjà. |

## Structure du dépôt

```
.claude-plugin/marketplace.json        marketplace (un seul plugin)
plugins/venturi-design/
  .claude-plugin/plugin.json           manifeste et version du plugin
  agents/venturi-design-reviewer.md    agent de relecture notée
  skills/venturi-design/
    SKILL.md                           point d'entrée : surface, mode, chargements
    floor.md, defaults.md              générés depuis doctrine/
    modes/                             build.md, review.md, client-charter.md
    references/surfaces/               une fiche par surface
    references/topics/                 13 thèmes, générés depuis doctrine/
    references/weweb-limits.md         limites WeWeb et contournements
    references/libraries.md            bibliothèques de référence (D36)
    templates/DESIGN.md                modèle de charte client
    scripts/lint-html.mjs              contrôle HTML
doctrine/                              source de vérité
  decisions.md                         D1 à D57
  levels.json                          niveau de chaque décision et principe
  principles/*.jsonl                   principes par source
tools/build_references.py              générateur des références
tests/                                 tests Python et Node
evals/                                 scénarios de comportement et résultats
```

## Contribuer

La doctrine de `doctrine/` fait foi. `floor.md`, `defaults.md` et `references/topics/` en
sont générés : ne jamais les modifier à la main. Toute modification de la doctrine passe par
un arbitrage humain.

1. Créer une branche depuis `main`. Jamais de commit sur `main`.
2. Modifier `doctrine/`, ou les fichiers rédigés à la main : `SKILL.md`, `modes/`,
   `references/surfaces/`, `references/weweb-limits.md`, `references/libraries.md`,
   `templates/`, l'agent.
3. Régénérer les références :
   ```bash
   python3 tools/build_references.py
   ```
4. Lancer les tests et la validation :
   ```bash
   uv run --with pytest pytest -q
   ```
   ```bash
   node --test tests/
   ```
   ```bash
   claude plugin validate .
   ```
5. Pour un changement de comportement, relancer les scénarios concernés de
   `evals/scenarios.md` :
   ```bash
   python3 evals/run.py <scénario> <with|without>
   ```
   Une exécution `without` n'est une base valable que si venturi-design n'est pas installé,
   ou est désactivé, sur la machine.
6. Monter la version (versionnage sémantique) dans
   `plugins/venturi-design/.claude-plugin/plugin.json` et `.claude-plugin/marketplace.json`,
   puis ajouter une entrée au changelog.
7. Commits au format Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`),
   sujet de 50 caractères au plus, en anglais. Ouvrir une PR, fusionnée en squash, puis
   poser le tag `vX.Y.Z` sur `main`.

## Changelog

- **1.2.0** (08/12/2026) : principes UX de Stanislas (recettes client du 27/11 et NegoFlow du 04/12).
  - D48 à D54 (défaut) : divulgation progressive, valeurs par défaut, zone du pouce, états vides,
    conventions, vitesse perçue, valeurs d'abord.
  - D56 (plancher) : jamais bloqué ; un contrôle guide, seule une exigence légale, de sécurité
    ou d'intégrité bloque, avec sa raison et sa correction.
  - D55 et D57 (méta) : test du flou avant la note et parcours de tous les trajets, dans les
    modes Relecture et Construction. Précision sur D17 : jamais le `confirm()` du navigateur.
- **1.1.0** (26/10/2026) : écarts relevés par la relecture NegoFlow EPIC 18.
  - D29 l'emporte sur FO-31 : on sort d'une fenêtre par « Retour » ou « Garder… ». FO-31,
    AC-16 et TB-21 sont alignés ; « Annuler » reste réservé au toast.
  - D45 et FO-41 : champs en 16 px au moins sur mobile (zoom iOS), niveau défaut (P1).
  - D46 : D33 (cible AA) et ST-01 (table des états) sont des règles de spec, jugées une fois
    par spec, hors des notes d'écran (marque `[spec rule]` dans `floor.md`).
  - D47 : appareil principal dans le `DESIGN.md` ou la spec ; s'il s'agit du téléphone, les
    constats [mobile] montent d'un cran, plafonné à P1.
- **1.0.0** (26/10/2026) : première version.
  - Modes Construction, Relecture et Charte client, agent de relecture, contrôle HTML.
  - Références générées depuis la doctrine : D1 à D44 et 714 principes (704 hors doublons).
  - Limites WeWeb issues de la recette du 26/10/2026.
  - Les mécaniques limites (D10) sont rendues comme « à ne pas faire », sans liste
    Faire/Éviter. F-64 et E-40 sont sortis de D10.
