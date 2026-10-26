#!/usr/bin/env node
// Non-blocking linter for HTML/CSS deliverables. No dependencies, regex only.
// CLI: node lint-html.mjs <file...>  ->  "file:line rule message", exit code 0.
import { readFileSync, realpathSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const EM_DASH = '\u2014';
const DEFAULT_FONTS = ['inter', 'geist', 'space grotesk'];
const UNCHECKED_INPUT_TYPES = ['hidden', 'submit', 'button'];

// Replace every non-newline character of a match with a space, so offsets
// and line numbers stay identical to the original source.
const blank = (text) => text.replace(/[^\n]/g, ' ');

const CSS_COMMENT = /\/\*[\s\S]*?\*\//g;

function stripComments(source, filename) {
  if (/\.css$/i.test(filename)) return source.replace(CSS_COMMENT, blank);
  return source
    .replace(/<!--[\s\S]*?-->/g, blank)
    .replace(/(<style\b[^>]*>)([\s\S]*?)(<\/style>)/gi, (_, open, css, close) =>
      open + css.replace(CSS_COMMENT, blank) + close);
}

function stripCodeBlocks(source) {
  return source.replace(/(<(style|script)\b[^>]*>)([\s\S]*?)(<\/\2>)/gi, (_, open, _n, body, close) =>
    open + blank(body) + close);
}

function attribute(attrs, name) {
  const re = new RegExp(`(?:^|\\s)${name}(?:\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s"'>]+)))?(?=\\s|/|$)`, 'i');
  const m = re.exec(attrs);
  if (!m) return undefined;
  return m[1] ?? m[2] ?? m[3] ?? '';
}

export function lint(source, filename = '') {
  const findings = [];
  const clean = stripComments(source, filename);
  const lineOf = (offset) => clean.slice(0, offset).split('\n').length;
  const add = (rule, offset, message) => findings.push({ rule, line: lineOf(offset), message });

  // font-default (D16): first family of a font-family declaration.
  const fontRe = /font-family\s*:\s*(?:"([^"]*)"|'([^']*)'|([^,;}"'\n]+))/gi;
  for (const m of clean.matchAll(fontRe)) {
    const family = (m[1] ?? m[2] ?? m[3]).trim().replace(/\s*!important$/i, '').toLowerCase();
    if (DEFAULT_FONTS.includes(family)) {
      add('font-default', m.index, `D16: "${family}" is a default font; use the client typeface or a deliberate choice`);
    }
  }

  // em-dash (K-01): text nodes only, not comments, style, script or attributes.
  const text = stripCodeBlocks(clean);
  for (const m of text.matchAll(/(?:^|>)([^<]*)/g)) {
    let at = m[1].indexOf(EM_DASH);
    const base = m.index + m[0].length - m[1].length;
    while (at !== -1) {
      add('em-dash', base + at, 'K-01: em dash in copy; use a comma, colon or full stop');
      at = m[1].indexOf(EM_DASH, at + 1);
    }
  }

  // focus-removed (AC-06): outline removed and no :focus-visible rule in the file.
  if (!/:focus-visible/i.test(clean)) {
    for (const m of clean.matchAll(/outline\s*:\s*(?:none|0)(?![\d.])/gi)) {
      add('focus-removed', m.index, 'AC-06: outline removed without a :focus-visible style');
    }
  }

  // gradient-text
  // One finding per declaration block (or element, for inline styles).
  const gradientBlocks = new Set();
  for (const m of clean.matchAll(/background-clip\s*:\s*text/gi)) {
    const before = clean.slice(0, m.index);
    const block = Math.max(before.lastIndexOf('{'), before.lastIndexOf('<'));
    if (gradientBlocks.has(block)) continue;
    gradientBlocks.add(block);
    add('gradient-text', m.index, 'gradient text (background-clip: text) is not allowed; use a solid colour');
  }

  // input-unlabelled (FO-01, FO-39)
  const labelledIds = new Set();
  for (const m of clean.matchAll(/<label\b([^>]*)>/gi)) {
    const target = attribute(m[1], 'for');
    if (target) labelledIds.add(target);
  }
  const labelSpans = [...clean.matchAll(/<label\b[^>]*>[\s\S]*?<\/label>/gi)]
    .map((l) => [l.index, l.index + l[0].length]);
  for (const m of clean.matchAll(/<(input|select|textarea)\b([^>]*)>/gi)) {
    if (labelSpans.some(([start, end]) => m.index > start && m.index < end)) continue;
    const attrs = m[2];
    const type = (attribute(attrs, 'type') ?? '').toLowerCase();
    if (m[1].toLowerCase() === 'input' && UNCHECKED_INPUT_TYPES.includes(type)) continue;
    const id = attribute(attrs, 'id');
    const named = attribute(attrs, 'aria-label') || attribute(attrs, 'aria-labelledby');
    if (named || (id && labelledIds.has(id))) continue;
    add('input-unlabelled', m.index, `FO-01/FO-39: <${m[1].toLowerCase()}> has no <label for> and no aria-label`);
  }

  // image-not-webp (NM-10)
  for (const m of clean.matchAll(/<img\b([^>]*)>/gi)) {
    const src = attribute(m[1], 'src');
    if (src && /\.(?:png|jpe?g)(?:[?#].*)?$/i.test(src)) {
      add('image-not-webp', m.index, `NM-10: "${src}" should be served as .webp`);
    }
  }

  // missing-lang (AC-14)
  for (const m of clean.matchAll(/<html\b([^>]*)>/gi)) {
    if (!attribute(m[1], 'lang')) add('missing-lang', m.index, 'AC-14: <html> has no lang attribute');
  }

  // login-autocomplete-off (AC-32)
  for (const m of clean.matchAll(/<form\b([^>]*)>([\s\S]*?)<\/form>/gi)) {
    const inputs = [...m[2].matchAll(/<input\b([^>]*)>/gi)].map((i) => i[1]);
    const password = inputs.filter((a) => (attribute(a, 'type') ?? '').toLowerCase() === 'password');
    if (password.length === 0) continue;
    const off = (a) => (attribute(a, 'autocomplete') ?? '').toLowerCase() === 'off';
    if (off(m[1]) || password.some(off)) {
      add('login-autocomplete-off', m.index, 'AC-32: password form disables autocomplete; use current-password or new-password');
    }
  }

  return findings.sort((a, b) => a.line - b.line);
}

function main(files) {
  for (const file of files) {
    let source;
    try {
      source = readFileSync(file, 'utf8');
    } catch (err) {
      console.error(`${file}: cannot read (${err.code ?? err.message})`);
      continue;
    }
    for (const f of lint(source, file)) console.log(`${file}:${f.line} ${f.rule} ${f.message}`);
  }
}

// Compare real paths so the CLI also runs through a symlink (as when the plugin is installed).
const isMain = () => {
  try {
    return realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url));
  } catch {
    return false;
  }
};

if (process.argv[1] && isMain()) {
  main(process.argv.slice(2));
}
