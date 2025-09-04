# Discord Bots

A collection of Discord bots built for various purposes and communities.

## 🤖 Project Structure

```
discord-bots/
├── ffxiv-bots/        # Final Fantasy XIV related bots
│   └── showcase-bot/  # Mount and minion showcase bot
└── README.md         # This file
```

## 🚀 Getting Started

### Prerequisites
- **Node.js** (v16.9.0 or higher)
- **npm** or **yarn** package manager
- **Discord Developer Account** and Bot Token
- **Git** for version control

### Development Environment Setup

1. **Install Node.js**: Download from [nodejs.org](https://nodejs.org/)
2. **Create Discord Application**: Visit [Discord Developer Portal](https://discord.com/developers/applications)
3. **Generate Bot Token**: Create a bot user and copy the token
4. **Set up environment variables**: Create `.env` files (never commit these!)

### Common Bot Libraries

#### JavaScript/Node.js
- **discord.js** - Most popular Discord library for Node.js
- **discord.io** - Alternative Discord library
- **eris** - Lightweight Discord library

#### Python
- **discord.py** - Popular Python Discord library
- **interactions.py** - For slash command focused bots

#### Other Languages
- **discord.rs** (Rust)
- **DSharpPlus** (C#)
- **discord-go** (Go)

## 📝 Bot Development Guidelines

### Security Best Practices
1. **Never commit tokens or secrets** to git
2. **Use environment variables** for sensitive data
3. **Validate all user input** to prevent exploits
4. **Implement rate limiting** to prevent spam
5. **Use proper permission checking** before executing commands

### Code Organization
- Keep command logic separated from main bot file
- Use consistent naming conventions
- Implement proper error handling and logging
- Add comments and documentation
- Follow the DRY (Don't Repeat Yourself) principle

### Testing
- Test bots in development servers before production
- Implement unit tests for complex logic
- Test edge cases and error conditions
- Verify permissions and rate limits

## 🛠️ Common Bot Features

### Basic Features
- **Slash Commands** - Modern Discord command system
- **Message Commands** - Traditional prefix-based commands
- **Event Handling** - Respond to Discord events
- **Permissions** - Role and permission-based access control

### Advanced Features
- **Database Integration** - Store persistent data
- **Web Dashboard** - Browser-based bot configuration
- **API Integration** - Connect to external services
- **Scheduled Tasks** - Automated recurring actions
- **Multi-Server Support** - Scale across multiple Discord servers

### Popular Bot Types
- **Moderation Bots** - Auto-mod, warnings, bans, mutes
- **Music Bots** - Play music in voice channels
- **Game Bots** - Mini-games, RPG systems, trivia
- **Utility Bots** - Server stats, reminders, polls
- **Custom Bots** - Tailored to specific community needs

## 📚 Resources

### Official Documentation
- [Discord Developer Portal](https://discord.com/developers/docs)
- [Discord.js Guide](https://discordjs.guide/)
- [Discord.py Documentation](https://discordpy.readthedocs.io/)

### Learning Resources
- [Discord Bot Tutorial](https://discord.com/developers/docs/getting-started)
- [Bot Development Best Practices](https://discord.com/developers/docs/topics/community-resources)
- Community forums and Discord servers for bot developers

### Tools and Services
- **Bot Hosting**: Heroku, Railway, VPS providers
- **Databases**: MongoDB, PostgreSQL, SQLite
- **Monitoring**: Bot analytics and uptime monitoring
- **Development**: VSCode extensions, debugging tools

## 🔧 Environment Setup Template

### .env Template (DO NOT COMMIT THIS FILE)
```env
# Discord Bot Configuration
DISCORD_TOKEN=your_bot_token_here
CLIENT_ID=your_client_id_here
GUILD_ID=your_test_server_id_here

# Database (if using)
DATABASE_URL=your_database_connection_string

# API Keys (if using external services)
YOUTUBE_API_KEY=your_youtube_api_key
WEATHER_API_KEY=your_weather_api_key

# Bot Configuration
PREFIX=!
OWNER_ID=your_discord_user_id
```

### package.json Template
```json
{
  "name": "discord-bot",
  "version": "1.0.0",
  "description": "A Discord bot",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "dev": "nodemon index.js",
    "test": "jest"
  },
  "dependencies": {
    "discord.js": "^14.14.1",
    "dotenv": "^16.3.1"
  },
  "devDependencies": {
    "nodemon": "^3.0.2",
    "jest": "^29.7.0"
  }
}
```

## 🤝 Contributing

When adding new bots to this collection:
1. Create a dedicated folder for each bot
2. Include a README with setup instructions
3. Add proper error handling and logging
4. Follow security best practices
5. Test thoroughly before committing
6. Document any external dependencies or API requirements

## 📄 License

Individual bots may have their own licenses. Check each bot's directory for specific licensing information.

## ⚠️ Important Notes

### Discord Terms of Service
- Always comply with Discord's Terms of Service and Developer Terms
- Respect rate limits to avoid getting banned
- Don't create spam or malicious bots
- Follow Discord's Community Guidelines

### Privacy and Data
- Be transparent about data collection
- Implement proper data retention policies
- Respect user privacy and GDPR if applicable
- Secure any stored user data

---

Happy bot development! 🤖✨
