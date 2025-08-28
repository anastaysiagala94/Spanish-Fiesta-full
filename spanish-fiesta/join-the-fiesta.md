
---

## 🏅 Badge-Unlock System for Contributors

```js
// badgeSystem.js

const badgeLevels = {
  "first-pr": "🌟 First Pull Request",
  "bug-squasher": "🔧 Bug Fixer",
  "feature-wizard": "✨ Feature Creator",
  "localization-hero": "🌍 Translator",
  "qa-master": "🧪 QA Champion",
  "fiesta-legend": "🏆 Legendary Contributor"
};

function unlockBadge(username, badgeKey) {
  const badge = badgeLevels[badgeKey];
  if (!badge) return `Badge not found.`;

  return `🎉 ${username} unlocked: ${badge}!`;
}

// Example usage:
console.log(unlockBadge("anastaysia", "feature-wizard"));