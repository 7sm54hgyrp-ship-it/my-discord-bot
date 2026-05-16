import discord
from discord import app_commands
from discord.ext import commands

class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="سرعة اتصال البوت")
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"🏓 `{round(self.bot.latency * 1000)}ms`")

    @app_commands.command(name="دعوة", description="رابط دعوة البوت")
    async def invite(self, interaction: discord.Interaction):
        link = f"https://discord.com/oauth2/authorize?client_id={self.bot.user.id}&permissions=8&scope=bot%20applications.commands"
        await interaction.response.send_message(f"🔗 {link}")

async def setup(bot):
    await bot.add_cog(General(bot))