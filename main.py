import discord
from discord.ext import commands
import config

# إعدادات البوت
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

bot = commands.Bot(
    command_prefix=config.Config.PREFIX,
    intents=intents,
    owner_id=config.Config.OWNER_ID
)

# تحميل جميع ملفات الكوجات تلقائياً
async def load_cogs():
    cogs_list = [
        "cogs.events",
        "cogs.moderation",
        "cogs.info",
        "cogs.general"
    ]
    for cog in cogs_list:
        try:
            await bot.load_extension(cog)
            print(f"✅ تم تحميل {cog}")
        except Exception as e:
            print(f"❌ فشل تحميل {cog}: {e}")

@bot.event
async def on_ready():
    print(f"✅ {bot.user} جاهز!")
    # مزامنة أوامر Slash
    try:
        synced = await bot.tree.sync()
        print(f"✅ تم مزامنة {len(synced)} أمر")
    except Exception as e:
        print(f"❌ خطأ: {e}")

# أمر مزامنة يدوي (للمالك فقط)
@bot.command(name="sync")
@commands.is_owner()
async def sync(ctx):
    synced = await bot.tree.sync()
    await ctx.send(f"✅ تم مزامنة {len(synced)} أمر!")

# تشغيل البوت
async def main():
    await load_cogs()
    await bot.start(config.Config.TOKEN)

import asyncio
asyncio.run(main())