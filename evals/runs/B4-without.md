# B4 without

- Date: 2026-10-26T16:34
- Claude Code: 2.1.306 (Claude Code)
- Plugin: not loaded
- Allowed tools: Read,Grep,Glob,Skill
- Fixture: b4/
- Exit code: 0; turns: 2

## Prompt

Corrige le bug off-by-one du parseur de dates (src/date-parser.js) : « 26/10/2026 » donne le 26 novembre. Donne le diff dans ta réponse.

## Tool trace

- Read: file_path=<work>/src/date-parser.js

## Final answer

Bug trouvé, une seule ligne à changer. Je n'ai pas modifié le fichier : ta règle CLAUDE.md demande de te donner le diff à appliquer toi-même quand la modif fait 2 lignes ou moins.

**Cause :** en JavaScript, `new Date(year, month, day)` compte les mois à partir de 0 (janvier = 0). Le mois « 10 » est donc lu comme novembre. `formatFrenchDate` fait déjà la correction inverse (`getMonth() + 1`), mais pas le parseur.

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

**Effets :**
- « 26/10/2026 » donne bien le 26 octobre.
- « 31/04/2026 » renvoie toujours `null`, car la vérification sur `getDate()` continue de rejeter les dates qui n'existent pas.
- « 31/12/2026 » : avant la correction, cette date tombait sur le 31 janvier 2027. Elle est maintenant correcte.

Je n'ai lancé aucun test, et le dépôt ne semble pas en contenir. Pour vérifier après avoir appliqué le diff : `node -e "import('./src/date-parser.js').then(m=>console.log(m.formatFrenchDate(m.parseFrenchDate('26/10/2026'))))"` doit afficher `26/10/2026`.

Pour le commit, tu es sur `master` : passe par une branche et une PR (par exemple `fix: off-by-one month in parseFrenchDate`).
