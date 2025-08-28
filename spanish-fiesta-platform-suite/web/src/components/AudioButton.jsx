import React from 'react';

function AudioButton({ audioUrl }) {
  return (
    <button onClick={() => new Audio(audioUrl).play()}>
      🔊 Hear Pronunciation
    </button>
  );
}

export default AudioButton;