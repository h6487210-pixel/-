import os
import asyncio
import random
import discord
from discord import app_commands
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"البوت شغال باسم: {bot.user} | تمت مزامنة {len(synced)} أمر سلاش")
    except Exception as e:
        print(f"خطأ في المزامنة: {e}")

# أمر سلاش يعمل مع السيرفرات ومع التثبيت على الحساب الشخصي (User Install)
@bot.tree.command(name="spam", description="يكرر النص الذي تكتبه")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.describe(text="النص الذي تريد تكراره", count="عدد التكرار من 1 إلى 5")
async def spam_slash(interaction: discord.Interaction, text: str, count: app_commands.Range[int, 1, 5] = 3):
    clean_text = discord.utils.escape_mentions(text)
    await interaction.response.send_message(clean_text)
    for _ in range(count - 1):
        await asyncio.sleep(0.8)
        await interaction.followup.send(clean_text)

# أوامر البادئة السابقة (!) للسيرفرات
@bot.command(name="نكتة", aliases=["نكته", "نكهه"])
async def joke(ctx):
    jokes = [
        "مرة واحد اشترى ساعة، لقاها واقفة جابلها كرسي!",
        "سألوا محشش: شو عكس تلميذات؟ قال: تلميذ مات!",
        "واحد فتح ثلاجة لقى الجلي يرجف، قاله: لا تخاف بشرب مي بس!"
    ]
    await ctx.send(random.choice(jokes))

@bot.command(name="خرف")
async def kharaf(ctx):
    phrases = [
        "البطريق يطير بس يستحي قدام الكاميرات.",
        "الواي فاي يفصل باللحظة اللي تقرر فيها تصير جاد.",
        "نسبة التركيز اليوم تشبه شحن الجوال 1%."
    ]
    await ctx.send(random.choice(phrases))

@bot.command(name="نسبة")
async def rate(ctx, *, thing: str = "الحظ"):
    percent = random.randint(0, 100)
    await ctx.send(f"نسبة **{discord.utils.escape_mentions(thing)}** هي: **{percent}%**")

@bot.command(name="كرر")
async def repeat_cmd(ctx, count: int, *, text: str):
    if count < 1 or count > 10:
        await ctx.send("اختر رقماً من 1 إلى 10 فقط.")
        return
    clean_text = discord.utils.escape_mentions(text)
    for _ in range(count):
        await ctx.send(clean_text)
        await asyncio.sleep(0.8)

bot.run(os.environ["DISCORD_TOKEN"])
