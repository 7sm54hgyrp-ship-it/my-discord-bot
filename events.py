import discord
from discord.ext import commands
import datetime

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = discord.utils.get(member.guild.channels, name="welcome")
        if not channel:
            channel = member.guild.system_channel
        if channel:
            embed = discord.Embed(
                title="🌟 عضو جديد انضم!",
                description=f"""
**السلام عليكم ورحمة الله وبركاته، أهلاً بك أخي/أختي الكريم/ة {member.mention} في خادمنا.**

يرجى التكرم بالاطلاع على القوانين والالتزام بها.
                """,
                color=0x2ecc71,
                timestamp=datetime.datetime.now()
            )
            embed.set_thumbnail(url=member.display_avatar.url)
            embed.set_footer(text=f"أنت العضو رقم {len(member.guild.members)} 🎉")
            await channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        channel = discord.utils.get(member.guild.channels, name="welcome")
        if not channel:
            channel = member.guild.system_channel
        if channel:
            await channel.send(f"😢 **{member.name}** غادر السيرفر.")

async def setup(bot):
    await bot.add_cog(Events(bot))