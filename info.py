import discord
from discord import app_commands
from discord.ext import commands
import datetime

class Info(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="سيرفر", description="معلومات السيرفر")
    async def server(self, interaction: discord.Interaction):
        guild = interaction.guild
        embed = discord.Embed(title=f"📊 {guild.name}", color=0x3498db)
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.add_field(name="👑 المالك", value=guild.owner.mention if guild.owner else "غير معروف")
        embed.add_field(name="👥 الأعضاء", value=guild.member_count)
        embed.add_field(name="💬 القنوات", value=len(guild.channels))
        embed.add_field(name="🎭 الرتب", value=len(guild.roles))
        embed.add_field(name="📅 تاريخ الإنشاء", value=guild.created_at.strftime("%Y/%m/%d"))
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="مستخدم", description="معلومات عضو")
    @app_commands.describe(member="اختر العضو")
    async def user(self, interaction: discord.Interaction, member: discord.Member = None):
        if member is None:
            member = interaction.user
        embed = discord.Embed(title=f"👤 {member.display_name}", color=member.color)
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="🆔 ID", value=member.id)
        embed.add_field(name="📅 انضم للسيرفر", value=member.joined_at.strftime("%Y/%m/%d"))
        embed.add_field(name="📅 انضم لديسكورد", value=member.created_at.strftime("%Y/%m/%d"))
        embed.add_field(name="🎭 أعلى رتبة", value=member.top_role.mention)
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="افتار", description="صورة العضو")
    @app_commands.describe(member="اختر العضو")
    async def avatar(self, interaction: discord.Interaction, member: discord.Member = None):
        if member is None:
            member = interaction.user
        embed = discord.Embed(title=f"🖼️ {member.display_name}", color=0x9b59b6)
        embed.set_image(url=member.display_avatar.url)
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="البوت", description="معلومات عن البوت")
    async def botinfo(self, interaction: discord.Interaction):
        embed = discord.Embed(title=f"🤖 {self.bot.user.name}", color=0x3498db)
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        embed.add_field(name="📊 السيرفرات", value=len(self.bot.guilds))
        embed.add_field(name="🏓 البنق", value=f"{round(self.bot.latency * 1000)}ms")
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Info(bot))