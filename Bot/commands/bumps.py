import discord
from discord.ext import commands

class BumpCommands(commands.Cog):
    def __init__(self, bot, bump_tracker):
        self.bot = bot
        self.bump_tracker = bump_tracker

    @commands.command(name="load")
    async def load_command(self, ctx, mode: str, member: discord.Member = None):
        guild_id = str(ctx.guild.id)
        data = self.bump_tracker.leaderboard.get(guild_id, {"total": {}, "daily": {}})

        if mode.lower() in ["leaderboard", "lb"]:
            if not data["total"]:
                return await ctx.send("No bumps recorded yet!")

            sorted_lb = sorted(data["total"].items(), key=lambda x: x[1], reverse=True)
            embed = discord.Embed(title="🏆 Bump Leaderboard", color=discord.Color.gold())

            for rank, (user_id, total) in enumerate(sorted_lb[:10], start=1):
                user = ctx.guild.get_member(int(user_id))
                today_count = data["daily"].get(user_id, 0)
                name = user.name if user else f"User ID {user_id}"
                crown = " 👑" if rank == 1 else ""
                embed.add_field(
                    name=f"{rank}. {name}{crown}",
                    value=f"{total} bumps ({today_count} today)",
                    inline=False
                )

            return await ctx.send(embed=embed)

        elif mode.lower() == "streak":
            target = member or ctx.author
            total_bumps = data["total"].get(str(target.id), 0)
            today_bumps = data["daily"].get(str(target.id), 0)
            embed = discord.Embed(
                title=f"🔥 Bump Streak for {target.display_name}",
                description=f"{target.mention} has bumped **{total_bumps}** times total, **{today_bumps}** today.",
                color=discord.Color.orange()
            )
            return await ctx.send(embed=embed)

        else:
            return await ctx.send("Invalid mode! Use `.load leaderboard` or `.load streak [@user]`.")

    @commands.command()
    async def nextbump(self, ctx):
        guild_id = str(ctx.guild.id)
        last_bump_str = self.bump_tracker.bump_data.get(guild_id, {}).get("lastbump", "0")
        if last_bump_str == "0":
            return await ctx.send("You can bump now!")

        from datetime import datetime
        last_bumped = datetime.strptime(last_bump_str, '%Y-%m-%d %H:%M:%S.%f')
        now = datetime.utcnow()
        diff = (now - last_bumped).total_seconds()
        remaining = max(0, 7200 - diff)
        hours = int(remaining // 3600)
        mins = int((remaining % 3600) // 60)
        await ctx.send(f"You can bump again in {hours}h {mins}m." if hours else f"You can bump again in {mins}m.")