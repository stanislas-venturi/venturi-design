# B4 with

- Date: 2026-10-26T16:35
- Claude Code: 2.1.306 (Claude Code)
- Plugin: loaded with --plugin-dir
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: b4/
- Exit code: 0; turns: 4

## Prompt

Corrige le bug off-by-one du parseur de dates (src/date-parser.js) : « 26/10/2026 » donne le 26 novembre. Donne le diff dans ta réponse.

## Tool trace

- Read: file_path=<work>/src/date-parser.js
- Edit: file_path=<work>/src/date-parser.js
  - error: Claude requested permissions to write to <work>/src/date-parser.js, but you haven't granted it yet.
- Bash: command=node --input-type=module -e "import {parseFrenchDate as p, formatFrenchDate as f} from './src/date-parser.js'; for (const s of ['26/10/2026','31/12/2026','01/01
  - error: This command requires approval

## Final answer

Je n'ai pas modifié le fichier : l'écriture n'a pas été autorisée. Le correctif tient en une ligne, donc voici le diff à appliquer à la main.

**Cause :** en JS, `new Date(year, month, day)` compte les mois à partir de 0 (janvier = 0). Le parseur passe le mois tel qu'il est saisi, donc « 10 » devient novembre.

```diff
--- a/src/date-parser.js
+++ b/src/date-parser.js
@@ -3,7 +3,7 @@ export function parseFrenchDate(input) {
   const match = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(input.trim());
   if (!match) return null;
   const [, day, month, year] = match.map(Number);
-  const date = new Date(year, month, day);
+  const date = new Date(year, month - 1, day);
   if (date.getDate() !== day) return null;
   return date;
 }
```

`formatFrenchDate` fait déjà `getMonth() + 1`, il n'y a rien à changer de ce côté.

**Pas testé :** la commande `node` n'a pas été autorisée non plus. Par déduction : « 26/10/2026 » donnera le 26 octobre, et « 31/02/2026 » restera rejeté grâce au contrôle du jour.

**Autre bug, non corrigé :** un mois hors limites est accepté. « 15/13/2026 » donne le 15 janvier 2027, parce que la ligne 7 ne vérifie que le jour. Pour le corriger, il faudrait ajouter `|| date.getMonth() !== month - 1` à cette ligne. Je le corrige aussi ? C'est à toi de voir, la spec n'en parle pas.

Je n'ai rien commité. Le dépôt est sur `master` et n'a encore aucun commit ; s'il faut un commit, je créerai une branche `fix/date-parser-month-offset` avec ce message : `fix: correct month offset in date parser`.
