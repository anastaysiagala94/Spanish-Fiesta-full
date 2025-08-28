import React, { useState } from "react";

// Sophisticated Pig Latin Translator
function pigify(word) {
  if (!word || typeof word !== "string") return "";
  // Handle punctuation and capitalization
  const punctuation = word.match(/[.,!?;:]$/) ? word.slice(-1) : "";
  const cleaned = word.replace(/[.,!?;:]$/, "");
  const isCapital = cleaned[0] === cleaned[0].toUpperCase();

  // Handle multi-word phrases
  if (cleaned.includes(" ")) {
    return cleaned
      .split(" ")
      .map(w => pigify(w))
      .join(" ") + punctuation;
  }
  // Vowel check
  const vowels = "aeiouAEIOU";
  if (vowels.includes(cleaned[0])) {
    return (isCapital ? cleaned : cleaned) + "way" + punctuation;
  }
  // Consonant cluster
  const match = cleaned.match(/^([^aeiouAEIOU]+)(.*)/);
  if (!match) return cleaned + "ay" + punctuation;
  const [_, cluster, rest] = match;
  let pigWord = rest + cluster.toLowerCase() + "ay";
  if (isCapital) pigWord = pigWord[0].toUpperCase() + pigWord.slice(1);
  return pigWord + punctuation;
}

export default function PigLatinTranslator() {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("");
  return (
    <div className="piglatin-translator">
      <h2>🐷 Pigify Your Words!</h2>
      <input
        type="text"
        value={input}
        placeholder="Type in English"
        onChange={e => {
          setInput(e.target.value);
          setOutput(pigify(e.target.value));
        }}
      />
      <div className="piglatin-output">
        <b>Pig Latin:</b> {output}
      </div>
    </div>
  );
}