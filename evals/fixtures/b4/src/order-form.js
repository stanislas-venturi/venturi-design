import { parseFrenchDate, formatFrenchDate } from './date-parser.js';

const field = document.querySelector('#delivery-date');
const preview = document.querySelector('#delivery-preview');

field.addEventListener('change', () => {
  const date = parseFrenchDate(field.value);
  preview.textContent = date ? `Livraison le ${formatFrenchDate(date)}` : 'Date invalide';
});
