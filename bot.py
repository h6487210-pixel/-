import os
import asyncio
import random
import discord
from discord import app_commands
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

JOKES = [
    "😂🕰️ مرة واحد اشترى ساعة، لقاها واقفة جابلها كرسي!",
    "🤣📚 سألوا محشش: شو عكس تلميذات؟ قال: تلميذ مات!",
    "😆🧊 واحد فتح ثلاجة لقى الجلي يرجف، قاله: لا تخاف بشرب مي بس!",
    "😂⏳ أستاذ يسأل طالب: شنو الشي اللي يمشي وما عنده رجلين؟ قاله: الساعة!",
    "🤣🩺 واحد راح للدكتور يكله: دكتور كل ما أنام أحلم بقطط تلعب طوبة! كله: لا تنام اليوم حتى أكتبلك حبوب!",
    "😜🍕 مرة واحد طلب بيتزا، سألوه: نقطعها 6 قطع لو 12؟ قال: لا بس 6، 12 وايد ما أقدر آكلهم!",
    "😂📱 جوالي طاح على الأرض، قلتله: سلامات! طلع شاشته منكسرة وقال: الله يسلمك بس ما أقدر أشوفك!",
    "🤣🎒 واحد نسى اسمه من كثر ما يفكر، رجع للبيت يدق الباب ويقول: عفواً، فلان هنا؟",
    "😆💤 كسول دخل امتحان، كتب اسمه ونام، صحّوه وقالوا له: خلص الوقت! قال: عادي سلموها على الحساب!",
    "😂🎮 واحد يلعب كيم، خسر الجولة العاشرة وراح يسوي نفسه زعلان على الثلاجة!",
]

KHARAF_PHRASES = [
    "🐧✨ البطريق يطير بس يستحي قدام الكاميرات.",
    "📶😅 الواي فاي يفصل باللحظة اللي تقرر فيها تصير جاد.",
    "🔋📉 نسبة التركيز اليوم تشبه شحن الجوال 1%.",
    "🐠🪨 السمكة إذا زعلت تغير لونها وتسوي نفسها حجر.",
    "🌙😎 القمر اليوم مسوي إجازة من النور.",
    "🛸☕ الكائنات الفضائية نزلت الأرض بس شافت الأسعار ورجعت.",
]


class SpamButtonsView(discord.ui.View):
    def __init__(self, text: str, author_id: int):
        super().__init__(timeout=180)
        self.text = discord.utils.escape_mentions(text)
        self.author_id = author_id
        self.is_running = False

    async def run_spam(self, interaction: discord.Interaction, count: int):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message(
                "🔒 هاي الأزرار خاصة بالشخص اللي شغل الأمر فقط.",
                ephemeral=True,
            )
            return

        if self.is_running:
            await interaction.response.send_message(
                "⏳ التكرار شغال حالياً، انتظر يخلص.",
                ephemeral=True,
            )
            return

        self.is_running = True
        for child in self.children:
            child.disabled = True

        await interaction.response.edit_message(
            content=f"🚀 جاري إرسال **{self.text}** بعدد **{count}** مرات...",
            view=self,
        )

        for i in range(count):
            if i == 0:
                await interaction.followup.send(self.text)
            else:
                await asyncio.sleep(0.7)
                await interaction.followup.send(self.text)

        self.is_running = False
        for child in self.children:
            child.disabled = False

        await interaction.edit_original_response(
            content=f"✅ تم إرسال **{self.text}** بعدد **{count}** مرات. اختر رقم ثاني إذا تحب:",
            view=self,
        )

    @discord.ui.button(label="1", style=discord.ButtonStyle.secondary)
    async def btn_1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.run_spam(interaction, 1)

    @discord.ui.button(label="5", style=discord.ButtonStyle.primary)
    async def btn_5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.run_spam(interaction, 5)

    @discord.ui.button(label="10", style=discord.ButtonStyle.primary)
    async def btn_10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.run_spam(interaction, 10)

    @discord.ui.button(label="15", style=discord.ButtonStyle.danger)
    async def btn_15(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.run_spam(interaction, 15)

    @discord.ui.button(label="20", style=discord.ButtonStyle.danger)
    async def btn_20(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.run_spam(interaction, 20)


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"البوت شغال باسم: {bot.user} | تمت مزامنة {len(synced)} أمر سلاش")
    except Exception as e:
        print(f"خطأ في المزامنة: {e}")


# أمر /spam بالأزرار (1، 5، 10، 15، 20)
@bot.tree.command(name="spam", description="اختر النص واضغط زر التكرار (1، 5، 10، 15، 20)")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.describe(text="النص الذي تريد تكراره")
async def spam_slash(interaction: discord.Interaction, text: str):
    clean_text = discord.utils.escape_mentions(text)
    view = SpamButtonsView(text=clean_text, author_id=interaction.user.id)
    await interaction.response.send_message(
        f"✨ النص: **{clean_text}**\n👇 اختر عدد التكرار من الأزرار:",
        view=view,
    )


# أمر /نكتة
@bot.tree.command(name="نكتة", description="يعطيك نكتة حلوة مع إيموجيات")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def joke_slash(interaction: discord.Interaction):
    await interaction.response.send_message(f"🎭 **نكتة اليوم:**\n{random.choice(JOKES)}")


# أمر /خرف
@bot.tree.command(name="خرف", description="يعطيك جملة خرافية مضحكة")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def kharaf_slash(interaction: discord.Interaction):
    await interaction.response.send_message(f"🌀 **خرافة سريعة:**\n{random.choice(KHARAF_PHRASES)}")


# أمر /نسبة
@bot.tree.command(name="نسبة", description="يحسب نسبة مئوية لأي شيء تكتبه")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.describe(thing="الشيء أو الموضوع الذي تريد حساب نسبته")
async def rate_slash(interaction: discord.Interaction, thing: str = "الحظ"):
    percent = random.randint(0, 100)
    clean_thing = discord.utils.escape_mentions(thing)
    await interaction.response.send_message(f"📊 نسبة **{clean_thing}** هي: **{percent}%** ✨")


# أوامر البادئة القديمة (!) للسيرفرات
@bot.command(name="نكتة", aliases=["نكته", "نكهه"])
async def joke_cmd(ctx):
    await ctx.send(f"🎭 **نكتة اليوم:**\n{random.choice(JOKES)}")


@bot.command(name="خرف")
async def kharaf_cmd(ctx):
    await ctx.send(f"🌀 **خرافة سريعة:**\n{random.choice(KHARAF_PHRASES)}")


@bot.command(name="نسبة")
async def rate_cmd(ctx, *, thing: str = "الحظ"):
    percent = random.randint(0, 100)
    await ctx.send(f"📊 نسبة **{discord.utils.escape_mentions(thing)}** هي: **{percent}%** ✨")


@bot.command(name="كرر")
async def repeat_cmd(ctx, count: int, *, text: str):
    if count < 1 or count > 20:
        await ctx.send("⚠️ اختر رقماً من 1 إلى 20 فقط.")
        return
    clean_text = discord.utils.escape_mentions(text)
    for _ in range(count):
        await ctx.send(clean_text)
        await asyncio.sleep(0.7)


bot.run(os.environ["DISCORD_TOKEN"])
