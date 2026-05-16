import discord
from discord import app_commands
from discord.ext import commands
import datetime

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="clear", description="مسح رسائل")
    @app_commands.describe(amount="عدد الرسائل")
    @app_commands.default_permissions(manage_messages=True)
    async def clear(self, interaction: discord.Interaction, amount: int = 10):
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=amount)
        await interaction.followup.send(f"✅ مسح {len(deleted)} رسالة", ephemeral=True)

    @app_commands.command(name="kick", description="طرد عضو")
    @app_commands.describe(member="العضو", reason="السبب")
    @app_commands.default_permissions(kick_members=True)
    async def kick(self, interaction: discord.Interaction, member: discord.Member, reason: str = "بدون سبب"):
        if member.top_role >= interaction.user.top_role and interaction.user.id != interaction.guild.owner_id:
            return await interaction.response.send_message("❌ لا صلاحية", ephemeral=True)
        await member.kick(reason=reason)
        embed = discord.Embed(title="🚫 طرد", description=f"{member.mention} طُرد", color=0xe74c3c)
        await interaction.response.send_message(embed=embed)

    # ... باقي الأوامر (ban, unban, warn, timeout, untimeout) تنسخ كما سبق

async def setup(bot):
    await bot.add_cog(Moderation(bot))