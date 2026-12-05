import discord
from discord.ext import commands

TOKEN = "FAKE-TOKEN-for-practice-only-7Q2"
PREFIX = "!"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def ping(ctx):
    await ctx.send("pong!")


@bot.command()
async def hello(ctx, name: str = "friend"):
    await ctx.send(f"Hello, {name}!")


bot.run(TOKEN)
