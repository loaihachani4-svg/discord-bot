import discord
from discord.ext import commands
from discord import app_commands

TOKEN = ""

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

    print(f"Logged in as {bot.user}")

@bot.tree.command(
    name="myid",
    description="Register your UID"
)
@app_commands.describe(
    uid="Enter your UID"
)
async def myid(interaction: discord.Interaction, uid: str):

    embed = discord.Embed(
        title="BLUESTACK UID",
        description="UID Successfully Added",
        color=0x00ff00
    )

    embed.add_field(
        name="STATUS",
        value="✅ Activated 3 Days",
        inline=False
    )

    embed.add_field(
        name="UID",
        value=f"`{uid}`",
        inline=False
    )

    embed.set_footer(
        text="UID BYPASS BOT"
    )

    await interaction.response.send_message(
        embed=embed
    )

bot.run(TOKEN)
