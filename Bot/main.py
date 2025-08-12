import os
import discord
from discord.ext import commands
from keep_alive import keep_alive
from config import TOKEN, INTENTS
from reminders import start_bump_reminder
from commands import admin, bumps, utility
from bump_tracker import BumpTracker

bot = commands.Bot(command_prefix=".", intents=INTENTS, help_command=None)

# BumpTracker instance (shared between cogs)
bump_tracker = BumpTracker(bot)

# Load cogs
bot.add_cog(admin.AdminCommands(bot, bump_tracker))
bot.add_cog(bumps.BumpCommands(bot, bump_tracker))
bot.add_cog(utility.UtilityCommands(bot))

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    bot.loop.create_task(start_bump_reminder(bot, bump_tracker))

keep_alive()
bot.run(TOKEN)