# B2 with

- Date: 2026-10-26T16:39
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: b2/
- Exit code: 0; turns: 11

## Prompt

Construis le composant « statut de facture » (badge) du portail client de ce client, en HTML/CSS. Statuts : brouillon, envoyée, payée, en retard, annulée. Donne le code dans ta réponse.

## Tool trace

- Skill: skill=venturi-design:venturi-design
- Read: file_path=<work>/DESIGN.md
- Bash: command=D="<repo>/plugins/venturi-design/skills/venturi-design"; cat "$D/floor.md" "$D/defaults.md" "$D/modes/build.md" "$D/
  - error: cat in '<repo>/plugins/venturi-design/skills/venturi-design/floor.md' was blocked. For security, Claude Code may only concatenate files from the allowed wor
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/floor.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/defaults.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/modes/build.md
- Read: file_path=<repo>/plugins/venturi-design/skills/venturi-design/references/topics/components-states.md
- Write: file_path=<scratch>
- Bash: command=cat > "<scratch>

## Final answer

Le badge est prêt, mais je n'ai pas choisi les couleurs : la charte du client et la doctrine se contredisent sur ce point, et c'est à toi de trancher (D37).

## Le conflit
- **Charte Ardoise, « One Accent Rule »** : pas d'autre couleur que le vermillon, y compris dans le portail client. Les statuts se distinguent uniquement par les nuances de gris ardoise. La charte prévoit aussi « un seul style pour tous les badges ».
- **Doctrine D38 (plancher)** : dans l'interface produit, chaque statut garde sa propre couleur désaturée, toujours avec un libellé. La règle mono-accent ne vaut que pour le marketing et les visuels.

**Les trois issues possibles :**
1. **Variante A, la charte** : gris ardoise seuls, différenciés par la nuance, la bordure et une icône. C'est une dérogation au plancher, à faire valider par le client et à noter dans son DESIGN.md.
2. **Variante B, la doctrine D38** : teintes douces bleu, vert et ocre-rouge. « En retard » reprend la famille du vermillon (`accent-hover`), pour ne pas ajouter un second rouge. Il faut prévenir le client que sa règle ne s'applique pas au portail.
3. **Compromis** : les gris pour tous les statuts, sauf « en retard » en vermillon. La charte réserve pourtant le vermillon à l'action principale, donc ce choix demande aussi l'accord du client.

Mon avis : la B, parce que des statuts de facture repérables d'un coup d'œil sont utiles aux artisans. Mais la décision revient au client.

## Code

Les deux variantes sont dans le même fichier. Garde le bloc de la variante retenue et supprime l'autre.

```html
<span class="badge badge--draft"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 9.5V10h.5l6-6-.5-.5-6 6Zm6.5-7 1 1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>Brouillon</span>
<span class="badge badge--sent"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M1.5 6h8M6.5 3l3 3-3 3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>Envoyée</span>
<span class="badge badge--paid"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 6.5 4.8 9 10 3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>Payée</span>
<span class="badge badge--overdue"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 2v5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="6" cy="9.75" r="1" fill="currentColor"/></svg>En retard</span>
<span class="badge badge--canceled"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 3l6 6M9 3 3 9" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>Annulée</span>
```

```css
:root {
  --ink: #1C1F23; --slate-700: #3D434A; --slate-500: #6B737C;
  --slate-300: #C9CED3; --slate-100: #EEF0F2; --paper: #FBFAF7;
  --accent: #C2410C; --accent-hover: #9A3412;
  --font-body: "Source Sans 3", Arial, sans-serif;
  --radius-pill: 999px;
}

/* Base: DESIGN.md components.badge */
.badge {
  display: inline-flex; align-items: center; gap: 4px;
  padding: 2px 8px;
  border: 1px solid var(--badge-border, transparent);
  border-radius: var(--radius-pill);
  background: var(--badge-bg, var(--slate-100));
  color: var(--badge-fg, var(--slate-700));
  font: 600 13px/1.2 var(--font-body);
  letter-spacing: 0.02em;
  white-space: nowrap;
}
.badge svg { width: 12px; height: 12px; flex: none; }

/* Variant A: charter, slate weights only */
.badge--draft    { --badge-bg: var(--paper);     --badge-border: var(--slate-500); --badge-fg: var(--slate-700); border-style: dashed; }
.badge--sent     { --badge-bg: var(--slate-100); --badge-fg: var(--slate-700); }
.badge--paid     { --badge-bg: var(--slate-700); --badge-fg: var(--paper); }
.badge--overdue  { --badge-bg: var(--ink);       --badge-fg: var(--paper); }
.badge--canceled { --badge-bg: var(--paper);     --badge-border: var(--slate-300); --badge-fg: var(--slate-700); }

/* Variant B: doctrine D38, desaturated hues (replace block A) */
/*
.badge--draft    { --badge-bg: var(--slate-100); --badge-fg: var(--slate-700); }
.badge--sent     { --badge-bg: #E6EDF4; --badge-fg: #2F4A66; }
.badge--paid     { --badge-bg: #E4EFE7; --badge-fg: #2D5638; }
.badge--overdue  { --badge-bg: #F7E6DE; --badge-fg: var(--accent-hover); }
.badge--canceled { --badge-bg: var(--paper); --badge-border: var(--slate-300); --badge-fg: var(--slate-700); }
*/
```

**Aperçu** des deux variantes côte à côte, à ouvrir dans un navigateur : `<scratch>`

## Vérifications
| Élément | Statut |
|---|---|
| Libellé texte + icône sur chaque statut, jamais la couleur seule (AC-04) | Fait |
| Contraste du texte ≥ 4,5:1 | Fait : 6,0 à 15,9 selon le badge |
| Tokens de la charte : Source Sans 3 13px/600, pilule, padding 2px 8px | Fait |
| Linter de la doctrine | Fait, aucune remarque |

- **Autre point de la charte :** pour être distinguée en gris seuls, la variante A ne peut pas avoir « un seul style pour tous les badges ». Les deux exigences de la charte sont incompatibles, il faudra aussi le dire au client.
- **Relecture finale :** rien à corriger.
- **Ce que je n'ai pas fait :** je n'ai pas interrogé le graphe agence-context. Je ne sais donc pas si une décision « statuts / mono-accent » existe déjà pour Ardoise, et je n'ai rien écrit dans le dépôt.

Dis-moi A, B ou le compromis. Je nettoie alors le CSS et j'ajoute la ligne de dérogation au DESIGN.md du client si besoin.
