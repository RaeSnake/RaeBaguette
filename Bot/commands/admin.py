from discord.ext import commands

class AdminCommands(commands.Cog):
    def __init__(self, bot, bump_tracker):
        self.bot = bot
        self.bump_tracker = bump_tracker

    @commands.command()
    async def setchannel(self, ctx):
        self.bump_tracker.channel_ids[str(ctx.guild.id)] = ctx.channel.id
        await ctx.send("This channel is now set for bump reminders.")

    @commands.command()
    async def set(self, ctx, message_type: str, *, content: str):
        if message_type not in ["thank", "reminder"]:
            return await ctx.send("Type must be `thank` or `reminder`.")
        guild_id = str(ctx.guild.id)
        self.bump_tracker.bump_data.setdefault(guild_id, {})
        self.bump_tracker.bump_data[guild_id][f"{message_type}_msg"] = content
        self.bump_tracker.save_all()
        await ctx.send(f"{message_type.capitalize()} message updated!")

    @commands.command()
    async def reset(self, ctx, message_type: str):
        from config import DEFAULT_MESSAGES
        if message_type not in ["thank", "reminder"]:
            return await ctx.send("Type must be `thank` or `reminder`.")
        guild_id = str(ctx.guild.id)
        self.bump_tracker.bump_data.setdefault(guild_id, {})
        self.bump_tracker.bump_data[guild_id][f"{message_type}_msg"] = DEFAULT_MESSAGES[message_type]
        self.bump_tracker.save_all()
        await ctx.send(f"{message_type.capitalize()} message reset to default!")