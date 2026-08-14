import discord
from logic import gen_pass

# ayricaliklar (intents) değişkeni botun ayrıcalıklarını depolayacak
intents = discord.Intents.default()
# Mesajları okuma ayrıcalığını etkinleştirelim
intents.message_content = True
# client (istemci) değişkeniyle bir bot oluşturalım ve ayrıcalıkları ona aktaralım
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} olarak giriş yaptık.')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$merhaba'):
        await message.channel.send("Selam!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith('$naber'):
        await message.channel.send("iyi senden naber")
    elif message.content.startswith("$password"):
        password = gen_pass(12)
        await message.channel.send(f"işde rastgele bir şifre:{password}")
    else:
        await message.channel.send(message.content)

client.run("Kendi Tokeninizi Giriniz/Insert Token Here")
