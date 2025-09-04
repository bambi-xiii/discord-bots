# FFXIV Showcase Bot 🏔️✨

A Discord bot that showcases random FFXIV mounts and minions with images and acquisition information using XIVAPI.

## Features

- **`/mount`** - Display a random FFXIV mount with image and info
- **`/minion`** - Display a random FFXIV minion with image and info  
- **`/showcase`** - Surprise! Random mount OR minion
- Beautiful Discord embeds with images from XIVAPI
- Acquisition information when available
- Fast async API calls

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Discord Bot
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to "Bot" section and create a bot
4. Copy the bot token
5. Enable "Message Content Intent" if using message commands

### 3. Configure Environment
```bash
# Copy the template
copy .env.template .env

# Edit .env with your values:
DISCORD_TOKEN=your_bot_token_here
GUILD_ID=your_server_id_for_testing
```

### 4. Invite Bot to Server
Generate an invite link with these permissions:
- Send Messages
- Use Slash Commands
- Embed Links

Scopes: `bot` + `applications.commands`

### 5. Run the Bot
```bash
python bot.py
```

## Commands

### `/mount` 
Shows a random FFXIV mount with:
- Name and description
- Mount image thumbnail
- How to obtain (when available)
- Beautiful green embed

### `/minion`
Shows a random FFXIV minion with:
- Name and description  
- Minion image thumbnail
- How to obtain (when available)
- Beautiful blue embed

### `/showcase`
Randomly picks either a mount or minion to showcase - perfect for discovery!

## XIVAPI Integration

This bot uses [XIVAPI.com](https://xivapi.com) to fetch FFXIV data:
- Works without API key (with rate limits)
- Optional: Get a free private key for higher limits
- Automatically handles mount and minion data
- Extracts acquisition info from tooltips

## Example Output

```
🎲 Random Mount Showcase
Name: Sleipnir
Type: Mount
Description: An eight-legged horse of salvation, bearing his rider between the realm of the living and the realm of the dead.

How to Obtain:
- Reward from "The Minstrel's Ballad: Odin's Trial (Extreme)"
- Rare drop from Odin FATE

Data from XIVAPI.com | Use /mount or /minion for more!
```

## Customization

### Adding More Commands
You can easily add more slash commands by following the pattern:
```python
@bot.tree.command(name='yourcommand', description='Your description')
async def your_command(interaction: discord.Interaction):
    # Your code here
```

### Modifying Embeds
The `create_showcase_embed()` function can be customized to:
- Change colors
- Add more fields
- Modify the layout
- Add reactions

### Error Handling
The bot includes basic error handling and will gracefully handle:
- XIVAPI downtime
- Network issues
- Invalid responses
- Rate limiting

## Troubleshooting

**Bot not responding to slash commands?**
- Make sure the bot has been invited with `applications.commands` scope
- Check that slash commands have synced (check console output)
- Try syncing to your specific guild first using `GUILD_ID`

**XIVAPI errors?**
- Check your internet connection
- Verify XIVAPI.com is accessible
- Consider getting a private key for higher rate limits

**General issues?**
- Check the console for error messages
- Ensure all dependencies are installed
- Verify your `.env` file has the correct token

## Future Ideas

- Add achievement showcase
- Show glamour/cosmetic items
- Daily/weekly reset timers
- Search for specific mounts/minions
- Server statistics and leaderboards

---

Perfect for FFXIV gaming servers! 🎮
