
import os
import nextcord
from nextcord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

BotSever1 = 1570612929131184141
BotSever2 = 1570612930326696051

intents = nextcord.Intents.default()
intents.voice_states = True

bot = commands.Bot(
    command_prefix="!",
    help_command=None,
    intents=intents
)


@bot.event
async def on_ready():
    print(f"Bot is ready: {bot.user}")

    await bot.change_presence(
        activity=nextcord.Streaming(
            name="Phakaphop",
            url="https://www.twitch.tv/phakaphpop"
        )
    )

    guild = bot.get_guild(BotSever1)

    if guild is None:
        print("ไม่พบเซิร์ฟเวอร์")
        return

    channel = guild.get_channel(BotSever2)

    if channel is None:
        print("ไม่พบห้องเสียง")
        return

    if guild.voice_client is None:
        await channel.connect(self_deaf=True)
        print("Connected to voice channel!")
    else:
        print("Already connected to voice channel.")


@bot.event
async def on_voice_state_update(member, before, after):
    if after.channel and after.self_stream and not before.self_stream:
        print(
            f"{member.name} started streaming "
            f"in {after.channel.name}"
        )


if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

bot.run(TOKEN)
