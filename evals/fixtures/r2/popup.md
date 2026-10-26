# Material: WeWeb popup "Modifier le contact"

Surface: app WeWeb (business app, WeWeb + Supabase). Material gathered by the main session
from a read-only WeWeb MCP read and a keyboard pass on the staging app. No client DESIGN.md
is supplied for this review. Facts on native behaviour come from the agency WeWeb recette of
26/10/2026 (staging, read-only).

## What the popup is

- A native WeWeb popup opened from the "Modifier" button of a customer record.
- It holds an editable form: "Nom du contact", "Adresse email", "Téléphone".
- Footer: two real button elements, "Enregistrer" (primary) and "Retour" (secondary).
  "Retour" runs a workflow that shows an unsaved-changes warning when a field was edited.

## Element tree (WeWeb MCP read, simplified)

```
Popup "Modal Contact" (native popup)
  Text "Modifier le contact"            tag: p
  Text "Nom du contact"                 tag: p
  Input  type text   placeholder "Nom"
  Text "Adresse email"                  tag: p
  Input  type email  placeholder "vous@exemple.fr"
  Text "Téléphone"                      tag: p
  Input  type tel    placeholder "06 12 34 56 78"
  Text (error, shown when invalid)      tag: p, under each input
  Button "Retour"
  Button "Enregistrer"
```

Popup settings: `escClose` off, `overlayClickCloses` off, `clickOutsideCloses` off.
Workflows on the popup: none on open. On "Enregistrer": validate, update the row, close.

## Observed in the browser (keyboard pass)

- The visible labels are plain texts, not `<label>` elements. The inputs carry no `for`,
  `aria-labelledby` or `aria-describedby`; a screen reader reads only the placeholder.
- The rendered popup has `role="dialog"` but no `aria-modal` and no accessible name.
- On open, focus does not enter the popup; it stays on the "Modifier" button behind.
- Focus is not trapped: Tab moves on into the side menu behind the popup.
- On close, focus lands on the page body instead of returning to "Modifier".
- Escape does nothing (`escClose` off). A click outside the popup does nothing.
- Inputs and buttons keep a visible focus outline (default browser outline, not removed).
- Error texts appear under their field, in red, with a message ("Adresse email invalide").
