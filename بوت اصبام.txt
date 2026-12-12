import asyncio
import os
import random
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

MAX_REPEAT = 10
DELAY_BETWEEN_MESSAGES = 0.8  # ثواني بين كل رسالة لتقليل الضغط على واجهة ديسكورد

RANDOM_GIBBERISH = [
    "بطاطا فضائية تطير فوق جبل من الجبن وتطلب باسورد الواي فاي! 🛸🧀",
    "تم استدعاء شبح الكيبورد بنجاح... النتيجة: كررررزززز 404 💀⌨️",
    "لو كانت القطط تفهم لغة البشر لتجاهلتنا أيضاً، بس بنبرة أرقى 🐱✨",
    "تحذير: مستوى التخريف وصل إلى 98.7% يرجى شرب كوب شاي فوراً ☕🌀",
]

ROAST_OR_JOKES = [
    "ليش البوت ما ينام؟ لأن القهوة عنده عبارة عن كهرباء و`async` ⚡🤖",
    "حظك اليوم: راح تنسى ليش دخلت الغرفة، بس راح تطلع ومعك شي غريب 😅",
    "أقوى خطة استراتيجية: افتح الملف، شوف الكود، سكر الملف، قول (بكرة أحلها) 📋😌",
]


def sanitize_text(text: str) -> str:
    """يمنع منشن @everyone و@here داخل النص."""
    return text.replace("@everyone", "@\u200beveryone").replace("@here", "@\u200bhere")


@bot.event
async def on_ready():
    print(f"البوت شغال باسم: {bot.user}")


@bot.command(name="خرف")
async def random_gibberish(ctx: commands.Context):
    """يرسل جملة عشوائية مرحة."""
    await ctx.send(random.choice(RANDOM_GIBBERISH))


@bot.command(name="نكتة")
async def tell_joke(ctx: commands.Context):
    """يرسل نكتة أو تعليقاً طريفاً."""
    await ctx.send(random.choice(ROAST_OR_JOKES))


@bot.command(name="نسبة")
async def chaos_meter(ctx: commands.Context, *, target: str = "السيرفر"):
    """يحسب نسبة عشوائية مرحة لأي شيء."""
    percentage = random.randint(0, 100)
    await ctx.send(f"📊 نسبة العشوائية لـ **{target}** هي: **{percentage}%**")


@bot.command(name="كرر")
async def repeat_custom(ctx: commands.Context, count: int = 1, *, text: str = ""):
    """يكرر النص حسب العدد المحدد من 1 إلى 10 مرات."""
    if not text.strip():
        await ctx.send(f"⚠️ اكتب العدد ثم النص، مثال: `!كرر 5 مرحباً` (الحد الأقصى {MAX_REPEAT}).")
        return

    if count < 1 or count > MAX_REPEAT:
        await ctx.send(f"⚠️ اختر رقماً بين **1** و **{MAX_REPEAT}** فقط.")
        return

    clean_text = sanitize_text(text.strip())

    for i in range(count):
        await ctx.send(clean_text)
        if i < count - 1:
            await asyncio.sleep(DELAY_BETWEEN_MESSAGES)


if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise ValueError("يرجى ضبط متغير البيئة DISCORD_TOKEN قبل تشغيل البوت.")
    bot.run(token)
