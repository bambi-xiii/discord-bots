import discord
from discord.ext import commands
import aiohttp
import asyncio
import random
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Bot configuration
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = int(os.getenv('GUILD_ID', 0))
XIVAPI_KEY = os.getenv('XIVAPI_KEY', '')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

class XIVAPIClient:
    """Client for interacting with XIVAPI"""
    
    def __init__(self):
        self.base_url = "https://xivapi.com"
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_random_mount(self):
        """Get a random mount from XIVAPI"""
        try:
            # Get list of mounts
            url = f"{self.base_url}/search"
            params = {
                'indexes': 'Mount',
                'limit': 200,  # Get a good selection
                'columns': 'ID,Name,Description,Icon'
            }
            if XIVAPI_KEY:
                params['private_key'] = XIVAPI_KEY
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    mounts = data.get('Results', [])
                    if mounts:
                        # Pick a random mount
                        mount = random.choice(mounts)
                        # Get detailed info
                        return await self.get_mount_details(mount['ID'])
                return None
        except Exception as e:
            print(f"Error fetching mounts: {e}")
            return None
    
    async def get_random_minion(self):
        """Get a random minion from XIVAPI"""
        try:
            # Get list of minions
            url = f"{self.base_url}/search"
            params = {
                'indexes': 'Companion',
                'limit': 200,  # Get a good selection
                'columns': 'ID,Name,Description,Icon'
            }
            if XIVAPI_KEY:
                params['private_key'] = XIVAPI_KEY
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    minions = data.get('Results', [])
                    if minions:
                        # Pick a random minion
                        minion = random.choice(minions)
                        # Get detailed info
                        return await self.get_minion_details(minion['ID'])
                return None
        except Exception as e:
            print(f"Error fetching minions: {e}")
            return None
    
    async def get_mount_details(self, mount_id):
        """Get detailed mount information"""
        try:
            url = f"{self.base_url}/Mount/{mount_id}"
            params = {'columns': 'ID,Name,Description,Icon,Tooltip'}
            if XIVAPI_KEY:
                params['private_key'] = XIVAPI_KEY
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                return None
        except Exception as e:
            print(f"Error fetching mount details: {e}")
            return None
    
    async def get_minion_details(self, minion_id):
        """Get detailed minion information"""
        try:
            url = f"{self.base_url}/Companion/{minion_id}"
            params = {'columns': 'ID,Name,Description,Icon,Tooltip'}
            if XIVAPI_KEY:
                params['private_key'] = XIVAPI_KEY
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                return None
        except Exception as e:
            print(f"Error fetching minion details: {e}")
            return None

def create_showcase_embed(item_data, item_type):
    """Create a Discord embed for showcasing mounts/minions"""
    if not item_data:
        return None
    
    # Create embed
    embed = discord.Embed(
        title=f"🎲 Random {item_type.title()} Showcase",
        color=0x00ff00 if item_type == "mount" else 0x0099ff
    )
    
    # Add basic info
    name = item_data.get('Name', 'Unknown')
    description = item_data.get('Description', 'No description available.')
    
    embed.add_field(name="Name", value=name, inline=True)
    embed.add_field(name="Type", value=item_type.title(), inline=True)
    embed.add_field(name="Description", value=description[:1024], inline=False)
    
    # Add image if available
    icon = item_data.get('Icon')
    if icon:
        embed.set_thumbnail(url=f"https://xivapi.com{icon}")
    
    # Add tooltip info (often contains acquisition method)
    tooltip = item_data.get('Tooltip', '')
    if tooltip:
        # Try to extract acquisition info from tooltip
        lines = tooltip.split('\n')
        acquisition_info = []
        for line in lines:
            if any(keyword in line.lower() for keyword in ['obtained', 'reward', 'purchase', 'exchange', 'quest', 'achievement']):
                acquisition_info.append(line.strip())
        
        if acquisition_info:
            embed.add_field(name="How to Obtain", value='\n'.join(acquisition_info[:3]), inline=False)
    
    embed.set_footer(text="Data from XIVAPI.com | Use /mount or /minion for more!")
    return embed

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    
    # Sync slash commands
    try:
        if GUILD_ID:
            guild = discord.Object(id=GUILD_ID)
            synced = await bot.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {GUILD_ID}')
        else:
            synced = await bot.tree.sync()
            print(f'Synced {len(synced)} commands globally')
    except Exception as e:
        print(f'Failed to sync commands: {e}')

@bot.tree.command(name='mount', description='Show a random FFXIV mount!')
async def random_mount(interaction: discord.Interaction):
    """Slash command to show a random mount"""
    await interaction.response.defer()
    
    async with XIVAPIClient() as client:
        mount_data = await client.get_random_mount()
        
        if mount_data:
            embed = create_showcase_embed(mount_data, "mount")
            await interaction.followup.send(embed=embed)
        else:
            await interaction.followup.send("❌ Sorry, I couldn't fetch a random mount right now. Try again!")

@bot.tree.command(name='minion', description='Show a random FFXIV minion!')
async def random_minion(interaction: discord.Interaction):
    """Slash command to show a random minion"""
    await interaction.response.defer()
    
    async with XIVAPIClient() as client:
        minion_data = await client.get_random_minion()
        
        if minion_data:
            embed = create_showcase_embed(minion_data, "minion")
            await interaction.followup.send(embed=embed)
        else:
            await interaction.followup.send("❌ Sorry, I couldn't fetch a random minion right now. Try again!")

@bot.tree.command(name='showcase', description='Show a random FFXIV mount or minion!')
async def random_showcase(interaction: discord.Interaction):
    """Slash command to show either a random mount or minion"""
    await interaction.response.defer()
    
    # Randomly choose between mount and minion
    item_type = random.choice(['mount', 'minion'])
    
    async with XIVAPIClient() as client:
        if item_type == 'mount':
            item_data = await client.get_random_mount()
        else:
            item_data = await client.get_random_minion()
        
        if item_data:
            embed = create_showcase_embed(item_data, item_type)
            await interaction.followup.send(embed=embed)
        else:
            await interaction.followup.send(f"❌ Sorry, I couldn't fetch a random {item_type} right now. Try again!")

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    print(f'Error: {error}')
    await ctx.send('❌ Something went wrong! Please try again.')

if __name__ == '__main__':
    if not TOKEN:
        print("❌ No Discord token found! Please set DISCORD_TOKEN in your .env file")
    else:
        bot.run(TOKEN)
