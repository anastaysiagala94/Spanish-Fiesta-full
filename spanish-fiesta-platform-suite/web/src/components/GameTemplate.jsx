import Lottie from "react-lottie-player";
import mascotAnim from "../assets/mascot_lip_sync_lottie.json";
export default function GameTemplate({ gameType, prompt, onAnswer }) {
  return (
    <div className="game-template">
      <Lottie animationData={mascotAnim} play loop />
      <h2>{gameType}</h2>
      <div className="game-prompt">{prompt}</div>
      {/* Game interaction UI */}
      <button onClick={() => onAnswer('A')}>A</button>
      <button onClick={() => onAnswer('B')}>B</button>
    </div>
  );
}