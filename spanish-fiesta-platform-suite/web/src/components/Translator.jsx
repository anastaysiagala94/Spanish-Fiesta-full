import React, { useState } from 'react';

function Translator() {
  const [input, setInput] = useState('');
  const [output, setOutput] = useState('');
  const [direction, setDirection] = useState('es-en');

  const translate = async () => {
    // TODO: Replace with real translation API
    if (direction === 'es-en') {
      setOutput(`ENGLISH: [${input}]`);
    } else {
      setOutput(`SPANISH: [${input}]`);
    }
  };

  return (
    <div>
      <h2>Translator</h2>
      <select value={direction} onChange={e => setDirection(e.target.value)}>
        <option value="es-en">Spanish → English</option>
        <option value="en-es">English → Spanish</option>
      </select>
      <input value={input} onChange={e => setInput(e.target.value)} placeholder="Enter text" />
      <button onClick={translate}>Translate</button>
      <p>{output}</p>
    </div>
  );
}
export default Translator;