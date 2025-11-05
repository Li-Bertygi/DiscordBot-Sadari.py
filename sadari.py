import os
import random
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user}')
    try:
        synced = await bot.tree.sync()
        print(f"📌 Slash commands synced: {len(synced)}개")
    except Exception as e:
        print(f"❌ Slash command sync failed: {e}")

@bot.tree.command(name="팀")
async def team(interaction: discord.Interaction, players: str):
    player_list = players.split()

    if len(player_list) < 2:
        await interaction.response.send_message("팀을 짜기 위해서는 친구가 필요합니다.\n2명 이상 입력해주세요!", ephemeral=True)
        return

    shuffled = player_list[:]
    random.shuffle(shuffled)

    mid = len(shuffled) // 2
    if len(shuffled) % 2 == 1:
        mid += random.choice([0, 1])

    team1 = shuffled[:mid]
    team2 = shuffled[mid:]

    team1_str = ", ".join(team1)
    team2_str = ", ".join(team2)

    result = "🎯 팀 결과 🎯\n"
    result += f"🟥 1팀: {team1_str}\n"
    result += f"🟦 2팀: {team2_str}"
    await interaction.response.send_message(result)


@bot.tree.command(name="33")
async def 삼대삼(interaction: discord.Interaction):
    players = ["홍", "렁", "웅", "승", "찬", "현"]
    shuffled = players[:]
    random.shuffle(shuffled)

    mid = len(shuffled) // 2
    if len(shuffled) % 2 == 1:
        mid += random.choice([0, 1])

    team1 = shuffled[:mid]
    team2 = shuffled[mid:]

    team1_str = ", ".join(team1)
    team2_str = ", ".join(team2)

    result = "🎯 팀 결과 🎯\n"
    result += f"🟥 1팀: {team1_str}\n"
    result += f"🟦 2팀: {team2_str}"
    await interaction.response.send_message(result)

token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("DISCORD_TOKEN env is missing")
bot.run(token)