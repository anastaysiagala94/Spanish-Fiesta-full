import React, { useState } from 'react';
const cards = [
  { en: 'Hello', es: 'Hola' },
  { en: 'Goodbye', es: 'Adiós' },
  { en: 'Thank you', es: 'Gracias' },
  { en: 'Fiesta', es: 'Fiesta' },
];
function Flashcards() {
  const [idx, setIdx] = useState(0);
  const [showEs, setShowEs] = useState(false);
  return (
    <div>
      <h2>Flashcards</h2>
      <div>
        <span>{showEs ? cards[idx].es : cards[idx].en}</span>
        <button onClick={() => setShowEs(!showEs)}>Flip</button>
        <button onClick={() => setIdx((idx+1)%cards.length)}>Next</button>
      </div>
    </div>
  );
}
export default Flashcards;