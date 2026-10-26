# WeWeb limits

Floor rules that WeWeb cannot meet natively, as verified on 26/10/2026 (NegoFlow staging,
read-only recette). Their level is `platform-limit`:
- the native workaround below is mandatory on every WeWeb deliverable;
- the remaining gap is reported as a known limit, never scored P0;
- a missing workaround is a P1 in review.

## Platform limits and their workaround

### FO-39 Labels, hints and errors linked to fields
- Limit: visible labels are plain texts, not `<label>` elements, and inputs carry no `for`,
  `aria-labelledby` or `aria-describedby`. A screen reader reads only the placeholder.
- Workaround: set the tag of each visible label text to `label`, and keep the order label,
  field, hint, error in the element tree, each directly next to its field, so the visual and
  reading orders match.
- Known limit: no programmatic link until a coded field component exists.

### FO-33 Focus on open, focus back on close
- Limit: popups do not move focus to their first field on open, nor back to the trigger on
  close (focus lands on the page body).
- Workaround: on popup open, run a workflow with the `focusInput` action of the first input.
- Known limit: focus is not returned to the trigger on close.

### AC-15 Modals that trap, label and return focus
- Limit: the native popup has `role="dialog"` but no `aria-modal` and no name; focus is not
  trapped (Tab reaches the page behind).
- Workaround: turn on Escape-to-close (`escClose`), a per-popup setting off by default, on
  every popup that holds no editable form (popups with an editable form: see D35 below).
  Give the popup a visible title as its first text.
- Known limit: no focus trap, no `aria-modal`, no accessible name.

### D35 Dialog holding an edited form
- Floor, not a platform limit: such a popup never closes on an outside click. Keep
  `overlayClickCloses` and `clickOutsideCloses` off on every popup with an editable form;
  a violation is P0.
- Limit: D35 also asks for Escape to close with a warning, and native `escClose` closes
  without any warning.
- Workaround: keep `escClose` off on these popups, and close them only through buttons that
  run the unsaved-changes warning (FO-29).
- Known limit: Escape does not close a popup holding an edited form.

### AC-11 Page landmarks
- Limit: containers have no tag setting, so there is no native `main`, `nav` or `header`.
- Workaround: set text tags deliberately so headings carry the structure: one `h1` per page,
  `h2` per panel (AC-12). Key figures of a KPI are not headings.
- Known limit: no landmarks.

### AC-19 Names on icon-only buttons
- Limit: icon-only buttons render with no text, `aria-label` or `title`; `role` and `aria-*`
  attributes are swallowed by WeWeb.
- Workaround: use a real button with a visible text, or icon plus text, wherever space allows.
  In table rows, keep at most two inline actions and group the rest in a menu whose items
  carry text (TB-22).
- Known limit: remaining icon-only buttons have no accessible name.

### AC-22 Toasts and async updates announced
- Limit: `role` and `aria-live` are swallowed, so toasts and result counts are not announced.
- Workaround: never carry an error or a critical message only in a toast; show it inline and
  persistent next to the action (ST-20). Show result counts as visible text.
- Known limit: no live region until a coded toast host exists in the app layout.

### AC-24 Data table name
- Limit: the native data grid has good keyboard and sort semantics (`role="grid"`, header
  sort state, cell navigation) but no accessible name.
- Workaround: put a visible heading right above the grid, with its text tag set to `h2` or
  `h3`.
- Known limit: the grid itself has no accessible name until a coded table wrapper exists.

### AC-32 and M-15 Autocomplete tokens
- Limit: `autocomplete` is a boolean switch, off by default, which outputs
  `autocomplete="off"`. Tokens such as `username`, `current-password` or `one-time-code`
  cannot be set.
- Workaround: turn autocomplete on for every login, sign-up, account and one-time-code form.
- Known limit: no specific tokens, so password managers and code autofill work less well.

## Native traps that are not platform limits

These floor rules can be met in WeWeb. A violation is scored normally, P0 included.

- A visible label is native: put a visible text above every input, select and group, sentence
  case. A field with no visible label (placeholder only) violates FO-01 and is P0. Only the
  programmatic link between label and field is a platform limit (FO-39).
- Clickable texts and divs are not focusable. Use a button element or a real link for every
  action (AC-08). Seen: a "Créer un compte" span and a "Filtres" div.
- Custom-styled inputs and buttons remove the focus outline. Add a visible `:focus-visible`
  style to each styled component, checked at 3:1 (AC-06). Test custom CSS in a published
  preview: a value accepted by the editor can break in production.
- Collections expose only `isFetching`, `isFetched` and `data`, with no error property. Fetch
  through a workflow with an error branch, and drive the error and empty states from flags
  set there; never show the empty state before a successful load (ST-02, ST-08).
- Page number and filters are not in the URL by default. Put them in query parameters so the
  user gets them back after opening a record (TB-16).
- In auto-height layout, the data grid header scrolls away. Use the fixed layout with a set
  height for long lists (TB-06).
- A loading state copied from another element may point to the wrong one. Check every
  loading condition and animated icon after a copy (ST-16).

## When coded components arrive (D34)

The agency coded components (dialog, announced toasts, icon button, table, list search)
remove these gaps; the recette adds linked form fields to that list. On a screen that uses
them, the matching rule is `floor` again and a violation is P0. Until then, list each limit
under "Known platform limits" in the build or review report.
