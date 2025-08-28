import React from 'react';
function SpeakButton({ text, lang }) {
  const speak = () => {
    const msg = new window.SpeechSynthesisUtterance(text);
    msg.lang = lang;
    window.speechSynthesis.speak(msg);
  };
  return <button onClick={speak}>🗣️ Speak</button>;
}
export default SpeakButton;