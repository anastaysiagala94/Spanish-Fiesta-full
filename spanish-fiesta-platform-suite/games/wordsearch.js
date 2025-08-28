// Sample wordsearch generator
export function generateWordsearch(words, size=10) {
  // TODO: Implement real wordsearch logic
  return Array(size).fill().map(() => Array(size).fill('.'));
}