# Reference libraries

The five free libraries the agency relies on (D36). Open one when a component pattern needs
a reference, then reword the rule for the client and the target (WeWeb or CSS). Never copy
their text or assets into a deliverable. Their own visual style does not override the
client identity (D37).

| Library | URL | Best for |
|---|---|---|
| IBM Carbon | https://www.carbondesignsystem.com/ | data tables: density, sorting, selection, batch actions, toolbars, pagination |
| GOV.UK Design System | https://design-system.service.gov.uk/ | forms and errors: one question per page, error summary, error message at the field, plain wording |
| Shopify Polaris | https://shopify.dev/docs/api/polaris | admin interfaces: resource lists, detail pages, settings, bulk actions, empty states |
| Atlassian Design System | https://atlassian.design/components | components: menus, modals, inline edit, flags and banners, lozenges for statuses |
| The Component Gallery | https://component.gallery/ | naming: how a component is called and built across many design systems |

## How to use them

- Pick the library by the question, not by habit: a table question goes to Carbon, a form
  or error question to GOV.UK, an admin screen to Polaris, a component behavior to
  Atlassian, a naming doubt to The Component Gallery.
- When two libraries disagree, the doctrine decides: `floor.md` first, then `defaults.md`.
  For example, a library modal that closes on outside click does not override D35.
- Cite the library and the page in a review finding when it shows the fix, next to the
  doctrine key.

Inspiration bookmarks and screenshot galleries are outside this skill.
