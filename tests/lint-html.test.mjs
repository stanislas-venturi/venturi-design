import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync, symlinkSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { lint } from '../plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs';

const fixture = (name) =>
  readFileSync(fileURLToPath(new URL(`./fixtures/lint/${name}`, import.meta.url)), 'utf8');

const bad = lint(fixture('bad.html'), 'bad.html');
const lines = (findings, rule) => findings.filter((f) => f.rule === rule).map((f) => f.line);

test('font-default flags Inter as first family', () => {
  assert.deepEqual(lines(bad, 'font-default'), [7]);
});

test('em-dash flags the dash in a text node', () => {
  assert.deepEqual(lines(bad, 'em-dash'), [14]);
});

test('focus-removed flags outline:none without :focus-visible', () => {
  assert.deepEqual(lines(bad, 'focus-removed'), [9]);
});

test('gradient-text flags background-clip:text', () => {
  assert.deepEqual(lines(bad, 'gradient-text'), [8]);
});

test('input-unlabelled flags only the unlabelled visible input', () => {
  assert.deepEqual(lines(bad, 'input-unlabelled'), [18]);
});

test('image-not-webp flags a png src', () => {
  assert.deepEqual(lines(bad, 'image-not-webp'), [15]);
});

test('missing-lang flags <html> without lang', () => {
  assert.deepEqual(lines(bad, 'missing-lang'), [2]);
});

test('login-autocomplete-off flags a password form with autocomplete off', () => {
  assert.deepEqual(lines(bad, 'login-autocomplete-off'), [20]);
  const finding = bad.find((f) => f.rule === 'login-autocomplete-off');
  assert.match(finding.message, /^AC-32: /);
});

test('login-autocomplete-off flags autocomplete off as the last form attribute', () => {
  const html = '<form action="/login" autocomplete="off">\n<input type="password" aria-label="Mot de passe">\n</form>';
  assert.deepEqual(lines(lint(html), 'login-autocomplete-off'), [1]);
});

test('findings carry rule, line and message, sorted by line', () => {
  for (const f of bad) {
    assert.equal(typeof f.rule, 'string');
    assert.equal(Number.isInteger(f.line), true);
    assert.equal(typeof f.message, 'string');
  }
  const sorted = [...bad].sort((a, b) => a.line - b.line);
  assert.deepEqual(bad.map((f) => f.line), sorted.map((f) => f.line));
});

test('good.html yields no finding', () => {
  assert.deepEqual(lint(fixture('good.html'), 'good.html'), []);
});

test('a :focus-visible rule anywhere in the file allows outline:none', () => {
  const src = '<style>a { outline: none; } a:focus-visible { outline: 2px solid red; }</style>';
  assert.deepEqual(lint(src, 'x.html'), []);
});

test('tags spanning several lines are still analysed', () => {
  const src = '<input\n  type="text"\n  name="q">';
  assert.deepEqual(lint(src, 'x.html'), [
    { rule: 'input-unlabelled', line: 1, message: lint(src, 'x.html')[0].message },
  ]);
});

test('em dash inside a comment, style or attribute is ignored', () => {
  const src = '<!-- a — b -->\n<style>/* — */ p { color: red; }</style>\n<p title="a — b">ok</p>';
  assert.deepEqual(lines(lint(src, 'x.html'), 'em-dash'), []);
});

test('the first family decides font-default', () => {
  assert.deepEqual(lines(lint('<style>p { font-family: Montserrat, Inter, sans-serif; }</style>', 'x.html'), 'font-default'), []);
  assert.deepEqual(lines(lint("<p style=\"font-family: 'Space Grotesk', sans-serif\">x</p>", 'x.html'), 'font-default'), [1]);
});

test('a control wrapped in its label is labelled', () => {
  assert.deepEqual(lint('<label>Nom <input type="text" name="n"></label>', 'x.html'), []);
  assert.deepEqual(lint('<label>\n  Pays\n  <select name="c"><option>FR</option></select>\n</label>', 'x.html'), []);
});

test('a control after a closed label is still flagged', () => {
  assert.deepEqual(lines(lint('<label>Nom</label><input type="text" name="n">', 'x.html'), 'input-unlabelled'), [1]);
});

test('gradient-text is reported once per declaration block', () => {
  const src = '<style>\n.a { -webkit-background-clip: text;\n  background-clip: text; }\n.b { background-clip: text; }\n</style>';
  assert.deepEqual(lines(lint(src, 'x.html'), 'gradient-text'), [2, 4]);
});

test('comments in a .css file are ignored', () => {
  const css = 'a { color: red; }\n/* a { outline: none; }\n   p { font-family: Inter; } */\n.b { background-clip: text; }';
  assert.deepEqual(lint(css, 'styles.css').map((f) => [f.rule, f.line]), [['gradient-text', 4]]);
  assert.deepEqual(lint('p { font-family: Inter; }', 'styles.css').map((f) => f.rule), ['font-default']);
});

test('commented-out declarations inside <style> are ignored', () => {
  const src = '<style>/* a { outline: none; } p { font-family: Inter; } */</style>';
  assert.deepEqual(lint(src, 'x.html'), []);
});

test('the CLI runs through a symlinked path', () => {
  const script = fileURLToPath(new URL('../plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs', import.meta.url));
  const dir = mkdtempSync(join(tmpdir(), 'lint-cli-'));
  try {
    const link = join(dir, 'lint-html.mjs');
    symlinkSync(script, link);
    const out = execFileSync(process.execPath, [link, fileURLToPath(new URL('./fixtures/lint/bad.html', import.meta.url))], { encoding: 'utf8' });
    assert.match(out, /bad\.html:18 input-unlabelled /);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
