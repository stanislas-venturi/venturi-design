# Mode: build

Default mode. Design or build a WeWeb screen, an HTML prototype, a site page or a visual.

## Before building

1. Confirm the surface and read the surface file (see SKILL.md, step 3).
2. Read `floor.md`, the client `DESIGN.md` at the repo root, and `defaults.md`.
3. List the client choices that touch a default or the floor. Overrides of a default need a
   written reason in the client `DESIGN.md`; conflicts with the floor go to the human (D37).
4. For a data screen, write the state table first: loading, empty first use, empty no results,
   partial, error, offline or stale, permission denied, success (ST-01). Write the WCAG 2.2 AA
   target in the spec (D33) and the primary device. When it is the phone, design at 390 px
   first and keep every field at 16 px or more (FO-41, D45).
5. Use the action lexicon in every label (D29, in `floor.md`): Enregistrer to edit, Valider for
   a legal state change, Annuler only to undo (toast), Retour or Garder to leave a dialog;
   never a bare Annuler for a business action (write Annuler la facture).

6. Walk every path before building and again before delivery, in the place of the real user
   (field work, one hand, in a hurry): first time, later times, nominal case, errors, permission
   refused, device without the capability, interruption, screen reader. Note what each path
   needs for input, reading, visibility and flow, and fix or report it.

## While building

- Take values from the client tokens first, then from the house values in `defaults.md`.
- Real data only: no invented figures, testimonials or logos (K-12, NM-11).
- Use real buttons and links for every action, with a visible focus style (AC-06, AC-08).
- Use worst-case data to size tables and cards: 9-digit amounts, 80-character names (TB-37).
- WeWeb: apply every workaround in `references/weweb-limits.md` without being asked.

## Pre-delivery self-review (K-15)

Re-read the deliverable against `floor.md` and the surface file before handing it over.
Then tell the user, in French, what you corrected during this pass, or state that nothing
needed correcting. A silent delivery is not acceptable.

Checklist for the pass:
- every field has a visible label, its error at the field, and keeps its input on error;
- every data screen has its eight states, and no empty state shows before a successful load;
- statuses carry a label, never color alone (D38);
- contrast 4.5:1 for text, 3:1 for controls and focus rings;
- keyboard path for every action, focus visible, targets of at least 24 px;
- no dialog holding an edited form closes on outside click (D35);
- reversible actions offer Undo, irreversible ones a confirmation in an app dialog, never the
  browser confirm() (D17, D30);
- no check blocks the user without a one-tap way out; only a legal, safety or data-integrity
  rule blocks, with its reason and fix (D56);
- platform limits handled with their native workaround and listed as known limits.

## Linter on HTML deliverables

For a prototype, a site page or any HTML or CSS file, run:

```
node <skill-dir>/scripts/lint-html.mjs <file...>
```

Output lines read `file:line rule-id message`. The linter never blocks. Fix each line, or
explain in the report why it stays (for example an existing client font kept under D16).

## Delivery report (M-21)

Every delivery ends with this report. Build only the items that apply, one at a time, then
report every item with one status. When the request is a list (a checklist, a set of UX
details, review findings), write one row per item of the list.

| Status | What to write |
|---|---|
| Built | what was done, where, how to see it |
| Already done | where it already exists |
| Skipped | why it does not apply, or which conflict blocks it |

Close every report with:
- the self-review corrections (K-15);
- the known platform limits on this deliverable;
- the conflicts reported to the human and still open;
- the defaults overridden, each with its reason, to record in the client `DESIGN.md`.
