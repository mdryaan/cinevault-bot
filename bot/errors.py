import discord
from discord import app_commands
from discord.ext import commands
from utils.embeds import EmbedBuilder


class ErrorHandler(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        bot.tree.on_error = self.on_app_command_error

    async def on_app_command_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError,
    ):
        if isinstance(error, app_commands.CommandOnCooldown):
            embed = EmbedBuilder.error(
                f"You're on cooldown! Try again in **{error.retry_after:.1f}s**."
            )
        elif isinstance(error, app_commands.MissingPermissions):
            embed = EmbedBuilder.error("You don't have permission to use this command.")
        elif isinstance(error, app_commands.BotMissingPermissions):
            embed = EmbedBuilder.error("I'm missing required permissions to run this command.")
        elif isinstance(error, app_commands.CommandNotFound):
            return
        else:
            embed = EmbedBuilder.error(
                "An unexpected error occurred. Please try again later."
            )
            print(f"[CineVault] Unhandled error in {interaction.command}: {error}")

        try:
            if interaction.response.is_done():
                await interaction.followup.send(embed=embed, ephemeral=True)
            else:
                await interaction.response.send_message(embed=embed, ephemeral=True)
        except discord.HTTPException:
            pass


async def setup(bot: commands.Bot):
    await bot.add_cog(ErrorHandler(bot))
