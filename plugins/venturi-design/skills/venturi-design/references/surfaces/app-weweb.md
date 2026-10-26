# Surface: WeWeb app

Business screens built in WeWeb on Supabase: lists, record sheets, popups, dashboards.

## Load

- `references/topics/forms.md`
- `references/topics/tables-dense.md`
- `references/topics/components-states.md`
- `references/topics/accessibility.md`
- `references/weweb-limits.md`, always: its workarounds are mandatory on every screen.
- On demand: `references/topics/copy.md` for labels and messages,
  `references/topics/onboarding-retention.md` for first-use flows.

## Layout and visual

- Spacing on the 4/8 scale for the app, unless the project asks otherwise; the client scale
  applies to its marketing surfaces only (D40, C-01, C-18).
- One font family in the app (D3). An existing project keeps its font (D16).
- One primary button per screen; a second, quieter one only for a clearly different role (D4).
- Solid colors, no gradients (D8). Fixed gray codes in tokens, no transparencies (D7).
- Hover: a deeper tint of the same color; never lower the opacity or gray out (D6, D39).
- Motion restraint: no bounce, no scroll reveals, reduced motion honored (D5, D13, M-00).
- Statuses: one dictionary per object, distinct desaturated colors, always with a label,
  even under a mono-accent brand (D38, ST-30, AC-04).

## Forms

- Visible label above each field, error at the field, input kept on error (FO-01, FO-07, FO-12).
  A field with no visible label is P0; only the missing programmatic link is a platform limit
  (FO-39).
- Required fields: one convention per project, "(facultatif)" on short forms, asterisk with a
  legend on long admin forms (D26).
- Validation on submit with an error summary, then live revalidation of the fields in error (D27).
- Submit always enabled; disabled only during the request, with a submitting flag reset in
  every branch, error included (D28, FO-11).
- Map Supabase and PostgREST errors to field messages, for example a 23505 on a reference (FO-13).
- Decimal comma or point accepted, unit beside the field, HT or TTC stated (FO-14, FO-16).
- Popup up to about 6 fields, 480 to 640 px wide; past that, a page or a side panel (D31, FO-34).
- A popup holding an edited form never closes on outside click (D35): `overlayClickCloses`
  and `clickOutsideCloses` off. Its `escClose` stays off too; it closes through buttons that
  run the unsaved-changes warning (FO-29). Every other popup has `escClose` on.

## Tables and lists

- Paginate business tables; no infinite scroll on a work list (TB-18).
- Page, filters, sort and search in the URL query (TB-16).
- French formats: amounts with a narrow no-break space, dates dd/mm/yyyy (TB-04, TB-05).
- Empty cell: a muted dash in tables, "Non renseigné" in detail views (D32, TB-10).
- Default sort with a tie-breaker; dates and amounts descending (TB-11, D31).
- Search: debounce about 300 ms, on the server (D31, FO-23).
- At most two inline row actions, the rest in a menu (TB-22).
- Size columns with worst-case data before delivery (TB-37).

## States and feedback

- Eight states per data screen; no empty state before a successful load (ST-01, ST-02).
  WeWeb collections expose no error: fetch through a workflow with an error branch.
- Contain failures to the failed block, with retry and the last data (ST-08).
- Undo toast for reversible actions, at least 10 s, paused on hover and focus, keyboard
  operable; confirmation dialog for irreversible or financial actions (D17, D30).
- Action lexicon: Enregistrer, Valider, Annuler, Retour; never a bare Annuler for the
  business action (D29).
- At most 3 toasts at once; errors never only in a toast (D31, ST-20).

## Accessibility

- Target WCAG 2.2 AA in every spec (D33).
- Real buttons and links, visible focus style, 24 px targets (AC-08, AC-06, AC-18).
- Text tags set deliberately: one `h1`, ordered headings (AC-12).
- The platform limits and their workarounds are in `references/weweb-limits.md`.

## Product

- Onboarding short in B2B apps; forgiving, no loss pressure in work tools (D1, D2).
- Split view (list plus panel) from 1,280 px; 3 to 6 KPIs per dashboard (D31).
- Native mobile details are low priority (D20).
- Input classes at 16 px or more below the mobile breakpoint, so iOS does not zoom on focus
  (FO-41, D45).
