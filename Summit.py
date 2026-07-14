import aiohttp
import discord
from discord.ext import commands, tasks


# =========================
# CONFIG
# =========================

# PUT YOUR DISCORD BOT TOKEN HERE
DISCORD_TOKEN = "MTUyNjAyMjUyNDc4ODQxMjQzNg.GF4KBO._KNhZoefkAg03DLRPKViAmS9gwFIik8-nAQ-X8"

# PUT YOUR ER:LC SERVER KEY HERE
ERLC_SERVER_KEY = "NXGOMWWDAOADYCZrrHsq-haVbGfMwtNMbLWTPhVMMSCnFfnOIxHwukxWuiVjS"

# PUT YOUR DISCORD SERVER ID HERE
GUILD_ID = 1500215565501988984
GUILD_OBJECT = discord.Object(id=GUILD_ID)

# =========================
# BOT SETUP
# =========================

GUILD = discord.Object(
    id=GUILD_ID
)


intents = discord.Intents.default()
intents.members = True
intents.message_content = True


bot = commands.Bot(
    command_prefix=["!", ".", "?"],
    intents=intents
)



# =========================
# BOT READY
# =========================

@bot.event
async def on_ready():

    print("=========================")
    print(f"Logged in as {bot.user}")
    print("Summit Roleplay Bot Online")
    print("=========================")


    if not serverinfo_loop.is_running():
        serverinfo_loop.start()


# =========================
# TEST COMMAND
# =========================

@bot.tree.command(
    name="ping",
    description="Test bot",
    guild=GUILD
)
async def ping(
    interaction: discord.Interaction
):

    await interaction.response.send_message(
        "🏓 Pong!"
    )


# =========================
# ER:LC API
# =========================


async def send_erlc_command(command):

    url = "https://api.erlc.gg/v1/server/command"


    headers = {
        "server-key": ERLC_SERVER_KEY,
        "Content-Type": "application/json"
    }


    payload = {
        "command": command
    }


    async with aiohttp.ClientSession() as session:

        async with session.post(
            url,
            headers=headers,
            json=payload
        ) as response:

            return response.status, await response.text()



# =========================
# /run COMMAND
# =========================


@bot.tree.command(
    name="run",
    description="Run an ER:LC command",
    guild=GUILD
)
async def run(
    interaction: discord.Interaction,
    command: str
):

    status, response = await send_erlc_command(
        command
    )


    if status in [200, 201, 204]:

        await interaction.response.send_message(
            f"✅ Command sent:\n`{command}`"
        )


    else:

        await interaction.response.send_message(
            f"❌ Failed\nStatus: `{status}`\n{response}",
            ephemeral=True
        )
        # =========================
# PREFIX RUN COMMAND
# =========================

async def send_erlc_command(command):

    url = "https://api.erlc.gg/v1/server/command"

    headers = {
        "server-key": ERLC_SERVER_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "command": command
    }


    async with aiohttp.ClientSession() as session:

        async with session.post(
            url,
            headers=headers,
            json=payload
        ) as response:

            return response.status, await response.text()



@bot.command(name="run")
async def prefix_run(
    ctx,
    *,
    command: str
):

    status, response = await send_erlc_command(
        command
    )


    if status in [200, 201, 204]:

        embed = discord.Embed(
            title="✅ ER:LC Command Sent",
            description=(
                f"Command:\n"
                f"```\n{command}\n```"
            ),
            color=discord.Color.green()
        )

        embed.set_footer(
            text=f"Executed by {ctx.author}"
        )

        await ctx.send(
            embed=embed
        )


    else:

        await ctx.send(
            f"❌ Failed to send command\n"
            f"Status: `{status}`\n"
            f"{response}"
        )
 
    

        color=discord.Color.blue()



    embed.timestamp = datetime.datetime.now()

    embed.set_footer(
        text="Summit State Roleplay"
    )

    return embed

# =========================
# SUMMIT STATE ROLEPLAY SERVER INFO
# =========================

import datetime


SERVERINFO_CHANNEL_ID = 1518416297963032678

serverinfo_message = None
update_counter = 0

staff_on_shift = set()


# =========================
# STAFF SHIFT
# =========================

@bot.tree.command(
    name="shift",
    description="Go on staff shift",
    guild=GUILD_OBJECT
)
async def shift(interaction: discord.Interaction):

    staff_on_shift.add(interaction.user.id)

    await interaction.response.send_message(
        "🟢 You are now on shift.",
        ephemeral=True
    )


@bot.tree.command(
    name="shiftoff",
    description="Leave staff shift",
    guild=GUILD_OBJECT
)
async def shiftoff(interaction: discord.Interaction):

    staff_on_shift.discard(interaction.user.id)

    await interaction.response.send_message(
        "🔴 You are now off shift.",
        ephemeral=True
    )



# =========================
# EMBED CREATOR
# =========================

def create_server_embed():

    global update_counter

    embed = discord.Embed(
        title="Welcome to Summit State Roleplay Session Information!",
        color=discord.Color.blue()
    )


    embed.description = (
        "You can find server information below!\n\n"

        "> **Server Information**\n\n"

        "> **Server Name**\n"
        "```\n"
        "Summit State Roleplay\n"
        "```\n\n"

        "> **Server Code**\n"
        "```\n"
        "ssrpp\n"
        "```\n\n"

        "> **Server Owner**\n"
        "```\n"
        "1221dumtruck\n"
        "```\n\n"

        "**Session Information**\n\n"

        "> **Players**\n"
        "```\n"
        "0/50\n"
        "```\n\n"

        "> **Queue**\n"
        "```\n"
        "0\n"
        "```\n\n"

        "> **Currently Moderating**\n"
        "```\n"
        f"{len(staff_on_shift)}\n"
        "```\n\n"

        "> **Updated**\n"
        "```\n"
        f"{update_counter}\n"
        "```"
    )


    embed.timestamp = datetime.datetime.now()

    embed.set_footer(
        text="Summit State Roleplay"
    )


    return embed



# =========================
# SERVER INFO COMMAND
# =========================

@bot.tree.command(
    name="serverinfo",
    description="Create Summit State Roleplay server information",
    guild=GUILD_OBJECT
)
async def serverinfo(interaction: discord.Interaction):

    global serverinfo_message
    global update_counter


    update_counter = 1


    embed = create_server_embed()


    channel = bot.get_channel(
        SERVERINFO_CHANNEL_ID
    )


    if channel is None:

        await interaction.response.send_message(
            "❌ Server info channel not found.",
            ephemeral=True
        )

        return


    serverinfo_message = await channel.send(
        embed=embed
    )


    await interaction.response.send_message(
        "✅ Server info panel created.",
        ephemeral=True
    )



# =========================
# AUTO UPDATE
# =========================

@tasks.loop(seconds=1)
async def serverinfo_loop():

    global update_counter
    global serverinfo_message


    if serverinfo_message is None:
        return


    update_counter += 1


    if update_counter > 10:
        update_counter = 1


    embed = create_server_embed()


    try:
        await serverinfo_message.edit(
            embed=embed
        )

        print(
            f"Server info updated: {update_counter}"
        )

    except Exception as e:
        print(
            "Server info update error:",
            e
        )



@serverinfo_loop.before_loop
async def before_serverinfo_loop():

    await bot.wait_until_ready()
 # =========================
# SUMMIT SESSION SYSTEM
# =========================

SESSION_CHANNEL_ID = 1518416297963032678  # Mets ici ton channel d'annonce


@bot.tree.command(
    name="session-start",
    description="Start Summit session",
    guild=GUILD
)
async def sessionstart(
    interaction: discord.Interaction
):

    channel = bot.get_channel(SESSION_CHANNEL_ID)

    if channel is None:
        await interaction.response.send_message(
            "❌ Session channel not found.",
            ephemeral=True
        )
        return


    embed = discord.Embed(
        title="🟢 Server Start Up",
        description=(
            "Our session has begun, so jump in and join the roleplay whenever "
            "you're ready!\n\n"

            "> **Server Information:**\n"
            "> **Code:** `ssrpp`\n"
            "> **Server Name:** `Summit State Roleplay`\n"
            "> **Server Owner:** `1221`\n\n"

            "If you voted, you are required to join. Please make sure to "
            "read our in-game rules before participating!"
        ),
        color=discord.Color.green()
    )


    embed.set_footer(
        text="Summit State Roleplay"
    )


    await channel.send(
        content="@everyone",
        embed=embed,
        allowed_mentions=discord.AllowedMentions(
            everyone=True
        )
    )


    await interaction.response.send_message(
        "✅ Session started.",
        ephemeral=True
    )



@bot.tree.command(
    name="session-end",
    description="Shutdown Summit session",
    guild=GUILD
)
async def sessionend(
    interaction: discord.Interaction
):

    channel = bot.get_channel(SESSION_CHANNEL_ID)

    if channel is None:
        await interaction.response.send_message(
            "❌ Session channel not found.",
            ephemeral=True
        )
        return


    embed = discord.Embed(
        title="🔴 Server Shutdown",
        description=(
            "> The **Summit State Roleplay** management has decided to shut "
            "down the server. Joining while a session is not active **WILL** "
            "get you moderated.\n\n"

            "> If you were not kicked automatically, please leave the server. "
            "Thanks for playing and roleplaying.\n\n"

            "**Session duration:**\n"
            "```\n"
            "Unknown\n"
            "```\n\n"

            "**Session ended by:**\n"
            f"{interaction.user.mention}"
        ),
        color=discord.Color.red()
    )


    embed.set_footer(
        text="Summit State Roleplay"
    )


    await channel.send(
        content="@everyone",
        embed=embed,
        allowed_mentions=discord.AllowedMentions(
            everyone=True
        )
    )


    await interaction.response.send_message(
        "✅ Session shutdown sent.",
        ephemeral=True
    )



@bot.tree.command(
    name="session-vote",
    description="Start Summit session vote",
    guild=GUILD
)
async def sessionvote(
    interaction: discord.Interaction
):

    channel = bot.get_channel(SESSION_CHANNEL_ID)

    if channel is None:
        await interaction.response.send_message(
            "❌ Session channel not found.",
            ephemeral=True
        )
        return


    embed = discord.Embed(
        title="📊 Session Vote!",
        description=(
            "**Summit State Roleplay** Management has decided to host a "
            "session vote to kick off our in-game server!\n\n"

            "By placing your vote below, you agree to join. "
            "Failure to do so will result in moderation."
        ),
        color=discord.Color.blue()
    )


    embed.set_footer(
        text="Summit State Roleplay"
    )


    message = await channel.send(
        content="@everyone",
        embed=embed,
        allowed_mentions=discord.AllowedMentions(
            everyone=True
        )
    )


    await message.add_reaction("✅")
    await message.add_reaction("❌")


    await interaction.response.send_message(
        "✅ Session vote sent.",
        ephemeral=True
    )
# =========================
# START
# =========================

bot.run(DISCORD_TOKEN)
