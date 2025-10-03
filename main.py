import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

import discord
import random
from discord.ext import commands

# Configuração de intents (habilitando mensagens e membros)
intents = discord.Intents.all()
intents.message_content = True
intents.members = True

# Criando o bot com prefixo "!"
bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------- EVENTOS --------------------

# Quando o bot entra online
@bot.event
async def on_ready():
    print(f"🤖 Bot conectado como {bot.user}")



# Quando alguém manda uma mensagem
@bot.event
async def on_message(message):
    # Evita o bot responder a si mesmo
    if message.author == bot.user:
        return

    # Se alguém escrever "oi bot", ele responde
    if message.content.lower() == 'oi bot':
        await message.channel.send(f"Oi {message.author.mention}! 👋, só o filé?")

    #ei calma.
    shit_words = ['vai tomar no cu', 'vsf', 'vtnc', 'vai se fuder',
                    'puta que pariu', 'pqp', 'fodase', 'fds' ]   
    shit_content = message.content.lower().split()

    for shit in shit_words:
        if shit in shit_content:
            await message.reply('ei calma')


    # Quando alguém pergunta a chance de acontecer
    if "qual a chance" in message.content.lower():
        dado = int(10)
        lado_dado = random.randint(1, dado)
        await message.channel.send(f'A chance em 1d10🎲 é: {lado_dado}')

    # Mantém os comandos funcionando (!oi, etc.)
    await bot.process_commands(message)

# Quando alguém entra no servidor
@bot.event
async def on_member_join(member):
    canal = member.guild.system_channel  # Canal padrão de boas-vindas
    if canal is not None:
        await canal.send(f"🎉 Bem-vindo(a) {member.mention} ao servidor!")

# Quando alguém sai do servidor
@bot.event
async def on_member_remove(member):
    canal = member.guild.system_channel
    if canal is not None:
        await canal.send(f"👋 {member.name} saiu do servidor.")
        
# -------------------- COMANDOS --------------------

#oi
@bot.command()
async def oi(msg):
    await msg.send(f"Olá {msg.author.mention}, tudo bem?")

#ajuda
@bot.command()
async def ajuda(ctx):
    await ctx.send(f'--LISTA DE COMANDOS--\n!oi\n!bomdia\n!jenio\n{ctx.author.mention} ve se tu aprende')   


#jenio
@bot.command()
async def jenio(ctx):
    jenio_magico = [
        "Sim.",
        "Não.",
        "Talvez.",
        "Com certeza!",
        "Definitivamente não.",
        "Pergunte de novo mais tarde.",
        "Não posso dizer agora.",
        "As chances são boas.",
        "As chances são ruins.",
        "Acredito que sim.",
        "Melhor não contar agora...",
        "Não enche o saco",
        "Cala boca crl"
    ]
    res_jenio_magico = random.choice(jenio_magico)
    await ctx.send(f'Olha {ctx.author.mention}.... {res_jenio_magico}')

#bomdia
@bot.command()
async def bomdia(ctx):
    meu_painel = discord.Embed()
    meu_painel.title = "☀️BOM DIA☀️"
    meu_painel.description = "BORA ACORDAR"

    bomdias = [
        discord.File('assets/bomdia1.jpg', filename='bomdia1.jpg'),
        discord.File('assets/bomdia2.jpg', filename='bomdia2.jpg'),
        discord.File('assets/bomdia3.jpg', filename='bomdia3.jpg'),
        discord.File('assets/bomdia4.jpg', filename='bomdia4.jpg'),
        discord.File('assets/bomdia5.jpg', filename='bomdia5.jpg'),
        discord.File('assets/bomdia6.jpg', filename='bomdia6.jpg')
    ]

    roleta_bom_dia = random.choice(bomdias)
    
    meu_painel.set_image(url="attachment://roleta_bom_dia")

    await ctx.send(embed=meu_painel, file=roleta_bom_dia)




# -------------------- INICIAR BOT --------------------
bot.run(TOKEN)
