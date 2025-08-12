import discord
import os

TOKEN = os.environ["TOKEN"]  # Set in secrets
INTENTS = discord.Intents.all()

DEFAULT_MESSAGES = {
    "thank": "{user} you bumped for the {count} time! Keep it up!",
    "reminder": "Time to </bump:947088344167366698> again {user}!"
}