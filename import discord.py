import discord
from discord.ext import commands
import asyncio

# === KONFIGURATION ===
TOKEN = "Dein token"  # <-- Deinen Bot-Token hier einfügen!
PREFIX = "?"  # Dein Befehl beginnt also mit ?giverole
# ======================

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot ist online als {bot.user}")

@bot.command(name="giverole")
@commands.has_permissions(manage_roles=True)
async def giverole(ctx, role: discord.Role):
    """Gibt allen Mitgliedern auf dem Server die angegebene Rolle."""
    await ctx.send(f"Starte Rollenzuweisung für **{role.name}**...")

    added = 0
    skipped = 0
    failed = 0

    for member in ctx.guild.members:
        if member.bot:
            skipped += 1
            continue
        if role in member.roles:
            skipped += 1
            continue
        try:
            await member.add_roles(role, reason=f"Mass assign by {ctx.author}")
            added += 1
            await asyncio.sleep(1)  # kleine Pause, um Rate Limits zu vermeiden
        except discord.Forbidden:
            failed += 1
            print(f"❌ Keine Berechtigung für {member}")
        except Exception as e:
            failed += 1
            print(f"⚠️ Fehler bei {member}: {e}")

    await ctx.send(f"✅ Fertig! {added} Mitglieder haben die Rolle **{role.name}** bekommen.\n"
                   f"Übersprungen: {skipped} | Fehler: {failed}")

@giverole.error
async def giverole_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Du brauchst die Berechtigung **Manage Roles**, um diesen Befehl zu nutzen.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Bitte verwende den Befehl so: `?giverole @Rolle`")
    else:
        await ctx.send(f"⚠️ Fehler: {error}")

bot.run(TOKEN)
