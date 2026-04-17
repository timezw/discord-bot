import discord
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def test(ctx):
    await ctx.send("บอททำงานอยู่")

@bot.command()
async def join(ctx):
    if ctx.author.voice is None:
        await ctx.send("คุณยังไม่ได้อยู่ในห้องเสียง")
        return

    channel = ctx.author.voice.channel

    if ctx.voice_client is not None:
        await ctx.voice_client.move_to(channel)
    else:
        await channel.connect()

    await ctx.send(f"เข้าห้อง {channel.name} แล้ว")

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("ออกจากห้องแล้ว")
    else:
        await ctx.send("บอทไม่ได้อยู่ในห้อง")

bot.run(os.environ.get("TOKEN"))