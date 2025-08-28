export function pigLatinGame(word) {
  // Returns pig latin version
  if (!word) return '';
  const vowels = ['a', 'e', 'i', 'o', 'u'];
  if (vowels.includes(word[0].toLowerCase())) return word + 'way';
  const firstVowel = word.search(/[aeiou]/i);
  if (firstVowel === -1) return word + 'ay';
  return word.slice(firstVowel) + word.slice(0, firstVowel) + 'ay';
}