import Lottie from "react-lottie-player";
import mascotLipSyncAnim from "../assets/mascot_lip_sync_lottie.json";
export default function MascotClassroom({ audioSrc, text }) {
  // Integrate lipsync.js for dynamic mouth animation from audioSrc
  return (
    <div className="classroom-scene">
      <img src="/assets/classroom_bg.jpg" className="bg" alt="Classroom background"/>
      <Lottie animationData={mascotLipSyncAnim} play loop />
      <div className="speech-bubble">
        <span>{text}</span>
      </div>
      <audio controls src={audioSrc} />
    </div>
  );
}