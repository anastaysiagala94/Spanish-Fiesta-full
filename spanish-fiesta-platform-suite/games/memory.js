// Simple memory game logic
export function generateMemoryPairs(words) {
  // Returns shuffled pairs of words
  let pairs = [...words, ...words];
  for (let i = pairs.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [pairs[i], pairs[j]] = [pairs[j], pairs[i]];
  }
  return pairs;
}