import Lottie from "react-lottie-player";
import mascotAnim from "../assets/mascot_lip_sync_lottie.json";
export default function HangmanGameScene({ word, audioSrc }) {
  return (
    <div className="game-scene">
      <img src="/assets/fiesta_bg.jpg" className="bg" alt="Fiesta background"/>
      <Lottie animationData={mascotAnim} play loop />
      <h2>Let's Play Hangman!</h2>
      <div className="hangman-word">{word}</div>
      <audio controls src={audioSrc} />
      {/* Interactive Hangman UI goes here */}
    </div>
  );
}