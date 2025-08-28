export function getHangmanWord(words) {
  return words[Math.floor(Math.random() * words.length)];
}