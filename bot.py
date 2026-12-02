
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)


class Sala(discord.ui.View):
    def __init__(self, sala_id):
        super().__init__(timeout=None)
        self.sala_id = sala_id

    @discord.ui.button(label="Copiar ID", style=discord.ButtonStyle.primary)
    async def copiar(self, interaction, button):
        await interaction.response.send_message(
            f"ID da sala: `{self.sala_id}`",
            ephemeral=True
        )

    @discord.ui.button(label="Expulsar", style=discord.ButtonStyle.danger)
    async def expulsar(self, interaction, button):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message(
                "Somente administradores podem usar isso.",
                ephemeral=True
            )
        await interaction.response.send_message(
            "Use os controles do Free Fire para expulsar o jogador.",
            ephemeral=True
        )

    @discord.ui.button(label="Iniciar", style=discord.ButtonStyle.success)
    async def iniciar(self, interaction, button):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message(
                "Somente administradores podem iniciar.",
                ephemeral=True
            )
        await interaction.response.send_message(
            "Sala marcada como iniciada no Discord!",
            ephemeral=False
        )


async def criar_sala(ctx, dados, modo):
    partes = dados.rsplit(" ", 1)

    if len(partes) != 2:
        return await ctx.send(
            f'Use: .{modo} "NOME DA SALA" ID_DA_SALA'
        )

    nome = partes[0].strip('"')
    sala_id = partes[1]

    embed = discord.Embed(
        title="🎮 SALA FREE FIRE",
        description=f"**{nome}**\n\nID: `{sala_id}`",
        color=discord.Color.blue()
    )

    await ctx.send(embed=embed, view=Sala(sala_id))


@bot.command()
@commands.has_permissions(administrator=True)
async def cs(ctx, *, dados):
    await criar_sala(ctx, dados, "cs")


@bot.command()
@commands.has_permissions(administrator=True)
async def cs2(ctx, *, dados):
    await criar_sala(ctx, dados, "cs2")


@bot.command()
@commands.has_permissions(administrator=True)
async def cs3(ctx, *, dados):
    await criar_sala(ctx, dados, "cs3")


bot.run(os.getenv("MTU3NzUxMDI3NTYxODQ0MzI2NA.GEcQK9.p2WaWRqxFkhislPPVjbn0As0KClyTBXmvA7bpw"))
