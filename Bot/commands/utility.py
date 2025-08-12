import discord
from discord.ext import commands

class UtilityCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ping(self, ctx):
        latency = round(self.bot.latency * 1000)
        await ctx.send(f"Pong! `{latency}ms`")

    @commands.command(name="help")
    async def help_command(self, ctx):
        embed = discord.Embed(title="Available Commands", color=discord.Color.dark_red())
        for cmd in self.bot.commands:
            embed.add_field(name=f".{cmd.name}", value=cmd.help or "No description", inline=False)
        await ctx.send(embed=embed)