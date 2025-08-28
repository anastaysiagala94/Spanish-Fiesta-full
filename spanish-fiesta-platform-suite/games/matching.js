// Matching pairs logic
export function generateMatchingPairs(enWords, esWords) {
  return enWords.map((en, i) => ({en, es: esWords[i]}));
}