# Bot_memes.py
#Um Bot do Discord que envia memes sobre programação
import discord
import random
import os

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot conectado como {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content == "$meme":
        pasta_memes = "memes"

        arquivos = os.listdir(pasta_memes)
        meme_escolhido = random.choice(arquivos)
        caminho = os.path.join(pasta_memes, meme_escolhido)

        await message.channel.send(file=discord.File(caminho))

client.run("SEU TOKEN")
