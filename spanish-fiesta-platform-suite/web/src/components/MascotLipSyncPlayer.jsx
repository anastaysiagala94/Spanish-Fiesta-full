import Lottie from "react-lottie-player";
import mascotAnim from "../assets/mascot_lip_sync_lottie.json";
import lipSyncData from "../assets/mascot_lip_sync_sequence.json";

export default function MascotLipSyncPlayer({ audioSrc }) {
  // Use lipSyncData to control Lottie frame/segment in sync with audioSrc playback
  // (Use requestAnimationFrame and audio.currentTime for real-time sync)
  return (
    <div>
      <Lottie animationData={mascotAnim} play loop />
      <audio controls src={audioSrc} />
    </div>
  );
}