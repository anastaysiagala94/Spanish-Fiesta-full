import confetti from 'canvas-confetti';
export function ConfettiCelebration() {
  React.useEffect(() => {
    confetti({ particleCount: 200, spread: 90, origin: { y: 0.6 } });
  }, []);
  return <div />;
}