const TelegramBot = require('node-telegram-bot-api');
const token = process.env.TELEGRAM_TOKEN;
const bot = new TelegramBot(token, { polling: true });

bot.onText(/\/start/, (msg) => {
  bot.sendMessage(msg.chat.id, `¡Bienvenido a la Fiesta! 🎉\nType /play to start a game or /learn for a Spanish tip.`);
});

bot.onText(/\/play/, (msg) => {
  bot.sendMessage(msg.chat.id, `🎮 Choose your game:\n1. /trivia\n2. /puzzle\n3. /arcade`);
});

bot.onText(/\/learn/, (msg) => {
  const tips = [
    "🌟 Spanish Tip: 'Ser' vs 'Estar' — both mean 'to be', but used differently!",
    "🌟 Spanish Tip: 'Por' vs 'Para' — tricky prepositions with purpose!",
    "🌟 Spanish Tip: 'Me gusta' means 'I like it' — literally 'It pleases me'."
  ];
  const tip = tips[Math.floor(Math.random() * tips.length)];
  bot.sendMessage(msg.chat.id, tip);
});