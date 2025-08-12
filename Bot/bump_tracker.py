import re
from datetime import datetime, date
from storage import load_json, save_json
from config import DEFAULT_MESSAGES

class BumpTracker:
    def __init__(self, bot):
        self.bot = bot
        self.bump_data = load_json('data/bumptime.json', {})
        self.leaderboard = load_json('data/leaderboard.json', {})
        self.channel_ids = {}  # per guild

    def save_all(self):
        save_json('data/bumptime.json', self.bump_data)
        save_json('data/leaderboard.json', self.leaderboard)

    def format_message(self, template, user=None, count=None):
        result = template
        if user:
            result = result.replace("{user}", user.mention)
        if count is not None:
            result = result.replace("{count}", str(count))
        while "{role:" in result:
            start = result.index("{role:")
            end = result.index("}", start)
            role_id = int(result[start+6:end])
            role_mention = f"<@&{role_id}>"
            result = result[:start] + role_mention + result[end+1:]
        return result

    async def process_message(self, message):
        if message.author.id != 302050872383242240:
            return

        if not message.embeds:
            return

        embed = message.embeds[0]
        if not (embed.title and "Bump done!" in embed.title):
            return

        match = re.search(r"<@!?(\d+)>", embed.description or "")
        if not match:
            return

        bumper_id = int(match.group(1))
        bumper = message.guild.get_member(bumper_id)
        if not bumper:
            return

        guild_id = str(message.guild.id)
        today = date.today().isoformat()

        # Init guild data if missing
        if guild_id not in self.leaderboard:
            self.leaderboard[guild_id] = {
                "total": {},
                "daily": {},
                "last_date": today
            }

        # Reset daily if new day
        if self.leaderboard[guild_id]["last_date"] != today:
            self.leaderboard[guild_id]["daily"] = {}
            self.leaderboard[guild_id]["last_date"] = today

        # Update counts
        total_lb = self.leaderboard[guild_id]["total"]
        daily_lb = self.leaderboard[guild_id]["daily"]

        total_lb[str(bumper.id)] = total_lb.get(str(bumper.id), 0) + 1
        daily_lb[str(bumper.id)] = daily_lb.get(str(bumper.id), 0) + 1

        # Update bump time
        self.bump_data[guild_id] = {
            "lastbump": str(datetime.utcnow()),
            "thank_msg": self.bump_data.get(guild_id, {}).get("thank_msg", DEFAULT_MESSAGES["thank"]),
            "reminder_msg": self.bump_data.get(guild_id, {}).get("reminder_msg", DEFAULT_MESSAGES["reminder"])
        }

        self.save_all()

        # Send thank message
        channel_id = self.channel_ids.get(guild_id)
        if channel_id:
            channel = self.bot.get_channel(channel_id)
            if channel:
                await channel.send(self.format_message(
                    self.bump_data[guild_id]["thank_msg"], bumper, total_lb[str(bumper.id)]
                ))