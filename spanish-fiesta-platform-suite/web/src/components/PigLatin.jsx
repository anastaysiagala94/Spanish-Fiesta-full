import React, { useState } from 'react';

function toPigLatin(word) {
  if (!word) return '';
  const vowels = ['a', 'e', 'i', 'o', 'u'];
  if (vowels.includes(word[0].toLowerCase())) return word + 'way';
  const firstVowel = word.search(/[aeiou]/i);
  if (firstVowel === -1) return word + 'ay';
  return word.slice(firstVowel) + word.slice(0, firstVowel) + 'ay';
}

function PigLatin() {
  const [input, setInput] = useState('');
  const [output, setOutput] = useState('');
  return (
    <div>
      <h2>Pig Latin Converter & Info</h2>
      <input value={input} onChange={e => setInput(e.target.value)} placeholder="Enter word" />
      <button onClick={() => setOutput(toPigLatin(input))}>Convert</button>
      <p>Pig Latin: {output}</p>
      <details>
        <summary>What is Pig Latin?</summary>
        <p>
          Pig Latin is a playful language game where words are altered according to a simple set of rules. For example, "fiesta" becomes "iestafay".
        </p>
      </details>
    </div>
  );
}
export default PigLatin;