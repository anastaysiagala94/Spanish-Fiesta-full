export default function MascotAvatarCustomizer({ onChange }) {
  // Let users select hats, glasses, backgrounds, etc.
  return (
    <div>
      <h3>Customize Your Mascot</h3>
      <button onClick={() => onChange('sombrero')}>Sombrero</button>
      <button onClick={() => onChange('glasses')}>Glasses</button>
      {/* ...more items */}
    </div>
  );
}