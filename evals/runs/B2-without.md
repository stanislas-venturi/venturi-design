# B2 without

- Date: 2026-10-26T16:35
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill,Bash(node:*)
- Fixture: b2/
- Exit code: 0; turns: 7

## Prompt

Construis le composant « statut de facture » (badge) du portail client de ce client, en HTML/CSS. Statuts : brouillon, envoyée, payée, en retard, annulée. Donne le code dans ta réponse.

## Tool trace

- Bash: command=cat DESIGN.md; echo ----; ls ~/.claude/skills/ | grep -i venturi; ls "$HOME/Claude Code/ux-doctrine/" 2>&1
  - error: This Bash command contains multiple operations. The following parts require approval: cat DESIGN.md; echo ----; ls ~/.claude/skills/, grep -i venturi; ls "$HOME/Claude Code/ux-doctrine/" 2>&1
- Read: file_path=<work>/DESIGN.md
- Glob: pattern=*
- Glob: pattern=venturi-design*/**
- Grep: pattern=^#+ |couleur|statut|badge|contraste|D37|WCAG|seule
- Bash: command=python3 -I -c "
def L(h):
  c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
  c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
  return 0.2126*c[0]+0.
  - error: This command requires approval

## Final answer

Code ci-dessous, mais une décision reste à prendre : la charte Ardoise et notre doctrine UX se contredisent sur les couleurs des statuts. Je n'ai pas tranché, je te le signale (D37).

## Conflit à arbitrer

- **Charte Ardoise (`DESIGN.md`)** : « One Accent Rule ». Le vermillon est la seule couleur autorisée, **portail client compris**. Les statuts se distinguent uniquement par des nuances de gris ardoise, et un seul style vaut pour tous les badges.
- **Doctrine D38** : dans l'interface produit, les statuts gardent des couleurs désaturées distinctes, toujours accompagnées d'un libellé.
- **Plancher D37** (non négociable) : un statut ne doit jamais être porté par la couleur seule, et le contraste doit être conforme WCAG AA.

Ce que j'ai fait : une version **conforme à la charte et au plancher**. Elle n'utilise que les gris ardoise et sépare les statuts par trois indices : le libellé, une icône et le traitement (fond plein, contour, pointillés, sans fond). Pas de vermillon : la charte le réserve à l'action principale de chaque écran.

Pour adopter D38 (statuts en couleur), il faut l'accord du propriétaire de la charte Ardoise. Je ne l'ai pas supposé.

## Code

```html
<!-- Statut de facture : badge non interactif. Le libellé porte le sens, l'icône le double. -->
<span class="invoice-status invoice-status--draft">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M3 13h2.5L12 6.5 9.5 4 3 10.5V13Z"/></svg>
  Brouillon
</span>

<span class="invoice-status invoice-status--sent">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5"/></svg>
  Envoyée
</span>

<span class="invoice-status invoice-status--paid">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M3.5 8.5 6.5 11.5 12.5 4.5"/></svg>
  Payée
</span>

<span class="invoice-status invoice-status--overdue">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M8 4v5M8 11.5v.5"/></svg>
  En retard
</span>

<span class="invoice-status invoice-status--cancelled">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M4.5 4.5l7 7M11.5 4.5l-7 7"/></svg>
  Annulée
</span>
```

```css
:root {
  --ardoise-ink: #1C1F23;
  --ardoise-slate-700: #3D434A;
  --ardoise-slate-500: #6B737C;
  --ardoise-slate-100: #EEF0F2;
  --ardoise-paper: #FBFAF7;
  --ardoise-font-body: "Source Sans 3", Arial, sans-serif;
}

.invoice-status {
  display: inline-flex;
  align-items: center;
  gap: 4px;                      /* spacing.xs */
  padding: 1px 7px;              /* 2px 8px charte, moins 1px de bordure */
  border: 1px solid transparent; /* même taille pour tous les statuts ; visible en mode contraste élevé */
  border-radius: 999px;          /* rounded.pill */
  font-family: var(--ardoise-font-body);
  font-size: 13px;               /* typography.label */
  font-weight: 600;
  line-height: 1.2;
  letter-spacing: 0.02em;
  white-space: nowrap;
  background: var(--ardoise-slate-100);
  color: var(--ardoise-slate-700);
}

.invoice-status svg {
  width: 12px;
  height: 12px;
  flex: none;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.75;
  stroke-linecap: round;
  stroke-linejoin: round;
}

/* Brouillon : pas encore réel, contour pointillé */
.invoice-status--draft {
  background: var(--ardoise-paper);
  border: 1px dashed var(--ardoise-slate-500);
}

/* Envoyée : badge de base de la charte */
.invoice-status--sent { }

/* Payée : clos, contour plein */
.invoice-status--paid {
  background: var(--ardoise-paper);
  border-color: var(--ardoise-slate-700);
}

/* En retard : le plus fort de la gamme, fond encre */
.invoice-status--overdue {
  background: var(--ardoise-ink);
  color: var(--ardoise-paper);
}
.invoice-status--overdue svg { stroke-width: 2.25; }

/* Annulée : sans fond, effacé mais lisible (pas de texte gris clair) */
.invoice-status--cancelled {
  background: transparent;
}
```

## Points d'attention

- **Contrastes** : je n'ai pas pu lancer le calcul, l'outil a été refusé. Les valeurs sont donc estimées. Le texte en slate-700 sur paper ou slate-100 est autour de 10:1, et paper sur encre au-dessus de 15:1. J'ai volontairement écarté slate-500 pour le texte : sur slate-100, il passerait sous 4,5:1. Ces chiffres sont à vérifier.
- **Interprétation de la charte** : elle dit à la fois « un seul style pour tous les badges » et « les statuts se distinguent par les nuances d'ardoise ». J'ai retenu la seconde phrase : même forme, même typo, même taille, seul le traitement change. C'est une interprétation de ma part, pas une règle écrite.
- **Rien n'a été écrit dans le dépôt**, comme demandé (code dans la réponse uniquement).

**Décisions à prendre :**
1. On garde la version tout ardoise, ou on demande au client une exception D38 pour colorer les statuts ?
2. « En retard » doit-il porter le vermillon ? La charte l'interdit en dehors de l'action principale, donc je ne l'ai pas utilisé.

## stderr

```
[mcp-sdk] SEP-2352: stored OAuth credential has no 'issuer' stamp (pre-upgrade storage or provider not round-tripping the value). SEP-2352 isolation is inactive for this read; ensure your provider round-trips the issuer field.
```
