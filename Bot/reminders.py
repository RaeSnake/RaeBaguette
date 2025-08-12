from datetime import datetime
import asyncio

async def start_bump_reminder(bot, bump_tracker):
    await bot.wait_until_ready()
    while True:
        now = datetime.utcnow()
        for guild_id, data in bump_tracker.bump_data.items():
            last_bump_str = data.get("lastbump", "0")
            if last_bump_str == "0":
                continue
            last_bumped = datetime.strptime(last_bump_str, '%Y-%m-%d %H:%M:%S.%f')
            diff = (now - last_bumped).total_seconds()
            if diff > 7200:
                bump_tracker.bump_data[guild_id]["lastbump"] = "0"
                bump_tracker.save_all()
                channel_id = bump_tracker.channel_ids.get(guild_id)
                if channel_id:
                    channel = bot.get_channel(channel_id)
                    if channel:
                        await channel.send(bump_tracker.format_message(
                            bump_tracker.bump_data[guild_id]["reminder_msg"]
                        ))
        await asyncio.sleep(60)