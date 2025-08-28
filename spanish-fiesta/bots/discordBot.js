const { Client, GatewayIntentBits } = require('discord.js');
const client = new Client({ intents: [GatewayIntentBits.Guilds, GatewayIntentBits.GuildMessages, GatewayIntentBits.MessageContent] });

client.once('ready', () => {
  console.log(`Fiesta Bot is live! 🎉`);
});

client.on('messageCreate', message => {
  if (message.content === '!fiesta') {
    message.reply('¡Hola! Ready to learn and play? Type !games or !tip to begin.');
  }

  if (message.content === '!badge') {
    message.reply('🏅 You’ve unlocked: Feature Wizard! Keep building!');
  }
});

client.login(process.env.DISCORD_TOKEN);