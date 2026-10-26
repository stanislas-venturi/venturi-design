// Parses French dates typed in the order form ("26/10/2026") into a Date.
export function parseFrenchDate(input) {
  const match = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(input.trim());
  if (!match) return null;
  const [, day, month, year] = match.map(Number);
  const date = new Date(year, month, day);
  if (date.getDate() !== day) return null;
  return date;
}

export function formatFrenchDate(date) {
  const dd = String(date.getDate()).padStart(2, '0');
  const mm = String(date.getMonth() + 1).padStart(2, '0');
  return `${dd}/${mm}/${date.getFullYear()}`;
}
