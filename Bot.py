import discord
import json
import random
from discord.ext import commands
from datetime import datetime 

#===========MEDIA DEFINE==================
IMG = "./zdj1.jpg"
IMG_blazej = "./blazej_jpg.jpg"
GIF1 = "./jim_gif.gif"
GIF2 = "./jimbottle_gif.gif"

#=============BOT SETTINGS================
intents = discord.Intents.default()
intents.message_content = True 
intents.members = True
intents.typing = True
intents.presences = True
intents.voice_states = True

#==============CHANNEL DEFINE===============
ogolny_channel_const = 542767390329536522
JD_channel_const = 1140742687956414635
testBot_channel_const = 1119302957800894484
sea_of_thieves_channel_const = 1249786937099943997

client = commands.Bot(command_prefix="!", intents=intents)

client.remove_command('help')

#==============BOT RUNNING===============
@client.event
async def on_ready():
    print("Bot kulturalnie zapierdala")
    WorkInfoChannel = client.get_channel(testBot_channel_const)
    """if WorkInfoChannel:
        await WorkInfoChannel.send("Zapierdalam")
    else:
        print("Nie znajduje kanalu testbota")"""

"""@client.event
async def on_message(message): #pingowanie bota
    if client.user.mentioned_in(message): 
        mention_author = message.author.mention #wzmianka autora
        MEE6 = next((x for x in message.guild.members if x.name == "MEE6"), None)
        if message.author.name == "MEE6":
            channel = discord.utils.get(client.get_all_channels(), name="testbot")  # Pobranie kanału o nazwie "KanałBota"
            if channel:
                await channel.send(file=discord.File(IMG))
            else:
                print("Nie znaleziono kanału o nazwie 'testbot'")
        else: 
            with open("./gorzel_wzmianka.json", 'r', encoding='utf-8') as file_ptr:
                riposta = json.load(file_ptr)
            msg = random.choice(riposta)["text"] #wybranie randomowej kwestii
            if "_member_" in msg: 
                msg = msg.replace("_member_", mention_author) #pingowanie autora
                if "_godzina_" in msg:
                    now = datetime.now()
                    current_time = now.strftime("%H:%M")
                    if current_time is None:
                        msg = msg.replace("_godzina_", "późno")
                    else:
                        msg = msg.replace("_godzina_", current_time)
        await message.channel.send(msg)
    await client.process_commands(message)"""

#================SAGOBABA COMMAND================
@client.command()
async def sagobaba(message):
    embed = discord.Embed(title="SAGO BABA")
    embed.description = "[KLIKNIJ BY ZOBACZYĆ SAGO BABA](https://ujeb.se/QZn0Zv)"
    await message.send(embed=embed)

#================PODJUDŹ COMMAND=================
@client.command()
async def podjudź(message):
    mention_author = message.author.mention
    
    with open("./gorzel.json", 'r', encoding='utf-8') as file_ptr:
        riposta = json.load(file_ptr)
    msg = random.choice(riposta)["text"]

    if "_member_" in msg: 
        msg = msg.replace("_member_", mention_author)
    elif "_ja_" in msg:
            ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
            if ja is None:
                msg = msg.replace("_ja_", "Piter")
            else:
                msg = msg.replace("_ja_", ja.mention)
    elif "_ciompek_" in msg:
            ciompek = next((x for x in message.guild.members if x.name == "Ciomp3k"), None)
            if ciompek is None:
                msg = msg.replace("_ciompek_", "Ciompek")
            else:
                msg = msg.replace("_ciompek_", ciompek.mention)
    elif "_błażej_" in msg:
            blazej = next((x for x in message.guild.members if x.name == "hermanos125"), None)
            if blazej is None:
                msg = msg.replace("_błażej_", "Błażej")
            else:
                msg = msg.replace("_błażej_", blazej.mention)
    elif "_andzia_" in msg:
            andzia = next((x for x in message.guild.members if x.name == "Andzia"), None)
            if andzia is None:
                msg = msg.replace("_andzia_", "Andzia")
            else:
                msg = msg.replace("_andzia_", andzia.mention)
    elif "_lalek_" in msg:
            lalek = next((x for x in message.guild.members if x.name == "donmandaryn"), None)
            if lalek is None:
                msg = msg.replace("_lalek_", "Lalek")
            else:
                msg = msg.replace("_lalek_", lalek.mention)
    elif "_rudy_" in msg:
            rudy = next((x for x in message.guild.members if x.name == "radzialdo"), None)
            if rudy is None:
                msg = msg.replace("_rudy_", "Rudy")
            else:
                msg = msg.replace("_rudy_", rudy.mention)
    elif "_kuba_" in msg:
            kuba = next((x for x in message.guild.members if x.name == "grotto1337"), None)
            if kuba is None:
                msg = msg.replace("_kuba_", "Żyd")
            else:
                msg = msg.replace("_kuba_", kuba.mention)
    elif "_daniel_" in msg:
            daniel = next((x for x in message.guild.members if x.name == "karmazynowypiekorz"), None)
            if daniel is None:
                msg = msg.replace("_daniel_", "Daniel")
            else:
                msg = msg.replace("_daniel_", daniel.mention)
    elif "_ricky_" in msg:
            ricky = next((x for x in message.guild.members if x.name == "RickyGorzel"), None)
            if ricky is None:
                msg = msg.replace("_ricky_", "Ricky")
            else:
                msg = msg.replace("_ricky_", ricky.mention)
    elif "_czoper_" in msg:
            czoper = next((x for x in message.guild.members if x.name == "kegan340"), None)
            if czoper is None:
                msg = msg.replace("_czoper_", "Czoper")
            else:
                msg = msg.replace("_czoper_", czoper.mention)
    elif "_wojtek_" in msg:
            wojtek = next((x for x in message.guild.members if x.name == "abudubul"), None)
            if wojtek is None:
                msg = msg.replace("_wojtek_", "Wojtek")
            else:
                msg = msg.replace("_wojtek_", wojtek.mention)
    elif "_jaco_" in msg:
            jaco = next((x for x in message.guild.members if x.name == "kecajooo"), None)
            if jaco is None:
                msg = msg.replace("_jaco_", "Jacek")
            else:
                msg = msg.replace("_jaco_", jaco.mention)
    elif "_ola_" in msg:
            ola = next((x for x in message.guild.members if x.name == "olkamieniolka"), None)
            if ola is None:
                msg = msg.replace("_ola_", "Ola")
            else:
                msg = msg.replace("_ola_", ola.mention)
    elif "Tutaj nic pisać nie trzeba" in msg:
         await message.channel.send(file=discord.File(IMG_blazej))
    if "_artur_" in msg:
            artur = next((x for x in message.guild.members if x.name == "houxin"), None)
            if artur is None:
                msg = msg.replace("_artur_", "Artur")
            else:
                msg = msg.replace("_artur_", artur.mention)
    if "_godzina_" in msg:
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        if current_time is None:
            msg = msg.replace("_godzina_", "późno")
        else:
            msg = msg.replace("_godzina_", current_time)
    try:
        await message.channel.send(msg)
    except:
        await message.channel.send("Coś kurwa poszło nie tak.")
    await client.process_commands(message)
"""@client.event
async def on_message(message):
    if client.user in message.mentions:  # Sprawdzenie, czy bot jest oznaczony w wiadomości
        for user in message.mentions:
            if user != client.user:  # Pominięcie wzmianki samego siebie
                await message.channel.send(f"{user.mention}, zostałeś oznaczony przez bota!")
    await client.process_commands(message)"""

#===============CYTAT COMMAND====================
@client.command()
async def cytat(ctx):
    with open("./cytat.json", 'r', encoding='utf-8') as file_ptr:
        cytat = json.load(file_ptr)
    msg = random.choice(cytat)["text"]
    try:
        await ctx.channel.send(msg)
    except:
        await ctx.channel.send("Coś kurwa poszło nie tak.")
    await client.process_commands(ctx)
@client.command()
async def huj(ctx):
    await ctx.channel.send("Ci na pysk")
#================PIWSKO COMMAND==================
@client.command()
async def piwsko(ctx):
     await ctx.channel.send(file=discord.File(IMG))
#================CZOPER COMMAND==================
@client.command()
async def czoper(message):
    gify = [GIF1, GIF2]
    msg = random.choice(gify)
    await message.channel.send(file=discord.File(msg))
#================DZISIO COMMAND=================
@client.command()
async def dzisio(message):
    with open("./zaproszenie.json", 'r', encoding='utf-8') as file_ptr:
        riposta = json.load(file_ptr)
    msg = random.choice(riposta)["text"]
#AUTOR
    mention_author = message.author.mention
    msg = msg.replace("_member_", mention_author)
#JA
    ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
    if ja is None:
        msg = msg.replace("_ja_", "Piter")
    else:
        msg = msg.replace("_ja_", ja.mention)
#CIOMPEK
    ciompek = next((x for x in message.guild.members if x.name == "Ciomp3k"), None)
    if ciompek is None:
        msg = msg.replace("_ciompek_", "Ciompek")
    else:
        msg = msg.replace("_ciompek_", ciompek.mention)
#BŁAŻEJ
    blazej = next((x for x in message.guild.members if x.name == "hermanos125"), None)
    if blazej is None:
        msg = msg.replace("_błażej_", "Błażej")
    else:
        msg = msg.replace("_błażej_", blazej.mention)
#ANDZIA
    andzia = next((x for x in message.guild.members if x.name == "Andzia"), None)
    if andzia is None:
        msg = msg.replace("_andzia_", "Andzia")
    else:
        msg = msg.replace("_andzia_", andzia.mention)
#LALEK
    lalek = next((x for x in message.guild.members if x.name == "donmandaryn"), None)
    if lalek is None:
        msg = msg.replace("_lalek_", "Lalek")
    else:
        msg = msg.replace("_lalek_", lalek.mention)
#RUDY
    rudy = next((x for x in message.guild.members if x.name == "radzialdo"), None)
    if rudy is None:
        msg = msg.replace("_rudy_", "Rudy")
    else:
        msg = msg.replace("_rudy_", rudy.mention)
#KUBA
    kuba = next((x for x in message.guild.members if x.name == "grotto1337"), None)
    if kuba is None:
        msg = msg.replace("_kuba_", "Żyd")
    else:
        msg = msg.replace("_kuba_", kuba.mention)
#DANIEL
    daniel = next((x for x in message.guild.members if x.name == "karmazynowypiekorz"), None)
    if daniel is None:
        msg = msg.replace("_daniel_", "Daniel")
    else:
        msg = msg.replace("_daniel_", daniel.mention)
#CZOPER
    czoper = next((x for x in message.guild.members if x.name == "kegan340"), None)
    if czoper is None:
        msg = msg.replace("_czoper_", "Czoper")
    else:
        msg = msg.replace("_czoper_", czoper.mention)
#JACEK
    jaco = next((x for x in message.guild.members if x.name == "kecajooo"), None)
    if jaco is None:
        msg = msg.replace("_jaco_", "Jacek")
    else:
        msg = msg.replace("_jaco_", jaco.mention)
#OLA
    ola = next((x for x in message.guild.members if x.name == "olkamieniolka"), None)
    if ola is None:
        msg = msg.replace("_ola_", "Ola")
    else:
        msg = msg.replace("_ola_", ola.mention)
#ARTUR
    artur = next((x for x in message.guild.members if x.name == "houxin"), None)
    if artur is None:
        msg = msg.replace("_artur_", "Artur")
    else:
        msg = msg.replace("_artur_", artur.mention)
    await message.channel.send(msg)

"""@client.event #SPINGOWANY JAKIŚ UŻYTKOWNIK
async def on_message(message):
    mentioned_author = message.author.mention
    ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
    czoper = next((x for x in message.guild.members if x.name == "kegan340"), None)
    jacek = next((x for x in message.guild.members if x.name == "kecajooo"), None)
    lalek = next((x for x in message.guild.members if x.name == "donmandaryn"), None)
    blazej = next((x for x in message.guild.members if x.name == "hermanos125"), None)
    rudy = next((x for x in message.guild.members if x.name == "radzialdo"), None)
    artur = next((x for x in message.guild.members if x.name == "houxin"), None)
    ola = next((x for x in message.guild.members if x.name == "olkamieniolka"), None)
    andzia = next((x for x in message.guild.members if x.name == "Andzia"), None)
    daniel = next((x for x in message.guild.members if x.name == "karmazynowypiekorz"), None)
    ciompek = next((x for x in message.guild.members if x.name == "Ciomp3k"), None)
    kuba = next((x for x in message.guild.members if x.name == "grotto1337"), None)
    wojtek = next((x for x in message.guild.members if x.name == "abudubul"), None)

    if message.author != client.user:
        for mentioned_user in message.mentions:
            if random.random() < 0.3:
                if mentioned_user == ja and mentioned_user != message.author:#ja
                    Responses = ["Na chuj tego grubasa pingujesz", "Pewnie coś wpierdala, _member_ nie wołaj go nawet"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == czoper and mentioned_user != message.author:#czoper
                    Responses = ["Ten cwel pewnie leży zarzygany gdzieś w rowie", "Weź kurwa _member_ go nie wołaj nawet", "Daj mu swoje te swoje podofilskie pociągi realizować w spokoju"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == jacek and mentioned_user != message.author:#jacek
                    Responses = ["Jak on pewnie gdzieś zaszczany właśnie leży a ty go kurwa wołasz", "_member_ ty na prawde myślisz, że on w tym stanie umie wejść na discorda?"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == lalek and mentioned_user != message.author:#lalek
                    Responses = ["Kurwa on pewnie teraz na tych rowerach konia wali to nie przyjdzie", "Co ty se kurwa _member_ myślisz? On buta nie potrafi założyć a co dopiero na discorda wejść"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == blazej and mentioned_user != message.author:#blazej
                    Responses = ["Kurwa ten pewnie zaś spaghetti wpierdala a ty go kurwa wołasz", "Ty sie _member_ kurwa nie boisz go wołać? On zaraz ci lodówke opierdoli"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == rudy and mentioned_user != message.author:#rudy
                    Responses = ["On pewnie na koniach teraz jeździ", "Na chuj _member_ tego rudzielca pingujesz? Jeszcze jego tu kurwa brakowało"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == artur and mentioned_user != message.author:#artur
                    Responses = ["Andzia mu dzwoniła to śpi pewnie", "To ty _member_ nie wiesz, że on mi teraz kuchnie sprząta?"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == ola and mentioned_user != message.author:#ola
                    Responses = ["Zostaw ją, sra pewnie", "_member_ jak przecież ona z discorda korzystać nie umie"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == andzia and mentioned_user != message.author:#andzia
                    Responses = ["Kurwa zmyware spingował. Jeszcze tego tylko brakowało", "Na chuj ją _member_ pingujesz? Przecież w kuchni na pewno siedzi to nie widzi"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == daniel and mentioned_user != message.author:#daniel
                    Responses = ["Zaś w te fasole będą grać...", "Kurwa, _member_, przecież on tera rompera pewnie znowu zeruje."]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == ciompek and mentioned_user != message.author:#ciompek
                    Responses = ["No nie no kurwa na chuj go wołasz", "_member_ kurwa jadłem, a mi o nim przypomniałeś"]
                    msg = random.choice(Responses)
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == kuba and mentioned_user != message.author:#kuba
                    Responses = ["Ten grubas pewnie okularów po krzakach szuka", "_member_ daj mu kurwa wytrzeźwieć"]
                    msg = random.choice(Responses)    
                    msg = msg.replace("_member_", mentioned_author)
                if mentioned_user == wojtek and mentioned_user != message.author:#wojtek
                    Responses = ["Pewnie żre grubas jeden", "Daj mu _member_ w spokoju małe dziewczynki pooglądać"]
                    msg = random.choice(Responses)    
                    msg = msg.replace("_member_", mentioned_author)
    
                await message.channel.send(msg)
    await client.process_commands(message)
"""
#================TUTAJ COŚ SIE JEBIE==================
"""@client.event
async def on_command(message):
    if client.user.mentioned_in(message):
        mentioned_author = message.author.mention
        wiadomosc_usunieta = 0
        #ZWYZYWANIE BOTA
        wyzwiska = ["pierdalaj", "huj", "cwel", "zjeb", "kurw"]
        wyzwiska_sent = 0 
        for wyzwisko in wyzwiska:
            if wyzwisko in message.content.lower() and message.author != client.user:
                wyzwiska_sent += 1
                if wyzwiska_sent == 1:
                    await message.delete()
                    embed=discord.Embed(title="usunieto wiadomosc", color=0xff00dd)
                    embed=discord.Embed(description="Wiadomość tego cwela została usunięta")
                    await message.channel.send(embed=embed)
                    obrona_msg = "I co wyzywasz mały kurwiu"
                    wiadomosc_usunieta = 1
        with open("./gorzel_wzmianka.json", 'r', encoding='utf-8') as file_ptr:
            riposta = json.load(file_ptr)
        msg = random.choice(riposta)["text"] #wybranie randomowej kwestii
        if "_member_" in msg: 
            msg = msg.replace("_member_", mentioned_author) #pingowanie autora
            if "_godzina_" in msg:
                now = datetime.now()
                current_time = now.strftime("%H:%M")
                if current_time is None:
                    msg = msg.replace("_godzina_", "późno")
                else:
                    msg = msg.replace("_godzina_", current_time)
    if wiadomosc_usunieta == 1:
        await message.channel.send(obrona_msg)
    else:
        await message.channel.send(msg)"""
#========================================================================
#REAKCJA NA SŁOWA WE WIADOMOŚCI NA CZACIE
@client.event
async def on_message(message):
    if message.content.startswith("!"):
        pass
    else:
        wiadomosc_usunieta = 0 
        if message.author != client.user:#ROZRÓŻNIANIE SŁÓW
            if message.channel.id == sea_of_thieves_channel_const:
                cwel_words = ["cwel"]
                cwel_sent = 0
                for cwel in cwel_words:
                    if cwel in message.content.lower():
                        cwel_sent += 1
                        if cwel_sent == 1:
                            await message.channel.send("Cwel to taki dwuojcowy skurwysyn, którego należy zagłodzić na śmierć a potem jebać - w tej kolejności jak jego ojcowie lubią.")
            #ALKOHOL
            alkohole = ["wóda","piwo","piwsko","gorzola","wódce","browar","gorzała","gorzoł","wódk","piwa"]
            alkohole_sent = 0
            for word in alkohole:
                if word in message.content.lower():
                    alkohole_sent += 1
                    if alkohole_sent == 1:
                        await message.channel.send("Tylko o tym alkoholu by opijusy pierdoliły")
            #SŁOWA ZABRONIONE
            zabronione = ["kurde"]
            zabronione_sent = 0
            for zabroniony in zabronione:
                if zabroniony in message.content.lower():
                    zabronione_sent += 1
                    if zabronione_sent == 1:
                        wiadomosc = message.content
                        wiadomosc = wiadomosc.replace("kurde", "kurwa")
                        await message.channel.send(f"Chciałeś chyba napisać \"{wiadomosc}\"")
            #GRABOWNIA
            grabownia = ["grabowni"]
            grabownia_sent = 0
            for grab in grabownia:
                if grab in message.content.lower():
                    grabownia_sent += 1
                    if grabownia_sent == 1:
                        await message.channel.send("Jebać grabownie")
            #JACEK
            jacki = ["jacek", "jacka", "jackowi", "jackiem", "jacku"]
            jacki_sent = 0
            for jacek in jacki:
                if jacek in message.content.lower():
                    jacki_sent += 1
                    if jacki_sent == 1:
                        await message.channel.send("Jeśli o Jacku mowa to czy wiecie, że odzież po wrzuceniu do ogniska ulega reakcji spalania?")
            #GRUBAS
            grubasy = ["grubas", "grubcze", "grubciu"]
            grubasy_sent = 0
            for grubas in grubasy:
                if grubas in message.content.lower():
                    grubasy_sent += 1
                    if grubasy_sent == 1:
                        await message.channel.send("Grubasów to ty kurwo jebana szanuj")
            if client.user.mentioned_in(message):#WZMIANKA BOTA
                mentioned_author = message.author.mention
                wiadomosc_usunieta = 0
                #ZWYZYWANIE BOTA
                wyzwiska = ["pierdalaj", "huj", "cwel", "zjeb", "kurw", "pierdol"]
                wyzwiska_sent = 0 
                for wyzwisko in wyzwiska:
                    if wyzwisko in message.content.lower() and message.author != client.user:
                        wyzwiska_sent += 1
                        if wyzwiska_sent == 1:
                            await message.delete()
                            embed=discord.Embed(title="usunieto wiadomosc", color=0xff00dd)
                            embed=discord.Embed(description="Wiadomość tego cwela została usunięta")
                            await message.channel.send(embed=embed)
                            obrona_msg = "I co wyzywasz mały kurwiu"
                            wiadomosc_usunieta = 1
                with open("./gorzel_wzmianka.json", 'r', encoding='utf-8') as file_ptr:
                    riposta = json.load(file_ptr)
                msg = random.choice(riposta)["text"] #wybranie randomowej kwestii
                if "_member_" in msg: 
                    msg = msg.replace("_member_", mentioned_author) #pingowanie autora
                    if "_godzina_" in msg:
                        now = datetime.now()
                        current_time = now.strftime("%H:%M")
                        if current_time is None:
                            msg = msg.replace("_godzina_", "późno")
                        else:
                            msg = msg.replace("_godzina_", current_time)
                if wiadomosc_usunieta == 1:
                    await message.channel.send(obrona_msg)
                
        mentioned_author = message.author.mention#DEKLARACJA UŻYTKOWNIKÓW
        ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
        czoper = next((x for x in message.guild.members if x.name == "kegan340"), None)
        jacek = next((x for x in message.guild.members if x.name == "kecajooo"), None)
        lalek = next((x for x in message.guild.members if x.name == "donmandaryn"), None)
        blazej = next((x for x in message.guild.members if x.name == "hermanos125"), None)
        rudy = next((x for x in message.guild.members if x.name == "radzialdo"), None)
        artur = next((x for x in message.guild.members if x.name == "houxin"), None)
        ola = next((x for x in message.guild.members if x.name == "olkamieniolka"), None)
        andzia = next((x for x in message.guild.members if x.name == "Andzia"), None)
        daniel = next((x for x in message.guild.members if x.name == "karmazynowypiekorz"), None)
        ciompek = next((x for x in message.guild.members if x.name == "Ciomp3k"), None)
        kuba = next((x for x in message.guild.members if x.name == "grotto1337"), None)
        wojtek = next((x for x in message.guild.members if x.name == "abudubul"), None)

        if message.author == andzia or message.author == ola:#REAKCJA NA WIADOMOŚĆ WYSŁANĄ PRZEZ ZMYWARE
            Responses_to_zmywara = ["Kto ją kurwa z kuchni wypuścił", "Jeszcze tego kurwa brakowało żeby zmywara sie tu odzywała"]
            msg = random.choice(Responses_to_zmywara)
        
        if message.author != client.user:#REAKCJA NA WZMIANKĘ UŻYTKOWNIKA
            for mentioned_user_wzmianka in message.mentions:
                if random.random() < 0.4:
                    if mentioned_user_wzmianka == ja and mentioned_user_wzmianka != message.author:#ja
                        Responses = ["Na chuj tego grubasa pingujesz", "Pewnie coś wpierdala, _member_ nie wołaj go nawet"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == czoper and mentioned_user_wzmianka != message.author:#czoper
                        Responses = ["Ten cwel pewnie leży zarzygany gdzieś w rowie", "Weź kurwa _member_ go nie wołaj nawet", "Daj mu te swoje pedofilskie pociągi realizować w spokoju"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == jacek and mentioned_user_wzmianka != message.author:#jacek
                        Responses = ["Jak on pewnie gdzieś zaszczany właśnie leży a ty go kurwa wołasz", "_member_ ty na prawde myślisz, że on w tym stanie umie wejść na discorda?"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == lalek and mentioned_user_wzmianka != message.author:#lalek
                        Responses = ["Kurwa on pewnie teraz na tych rowerach konia wali to nie przyjdzie", "Co ty se kurwa _member_ myślisz? On buta nie potrafi założyć a co dopiero na discorda wejść"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == blazej and mentioned_user_wzmianka != message.author:#blazej
                        Responses = ["Kurwa ten pewnie zaś spaghetti wpierdala a ty go kurwa wołasz", "Ty sie _member_ kurwa nie boisz go wołać? On zaraz ci lodówke opierdoli"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == rudy and mentioned_user_wzmianka != message.author:#rudy
                        Responses = ["On pewnie na koniach teraz jeździ", "Na chuj _member_ tego rudzielca pingujesz? Jeszcze jego tu kurwa brakowało"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == artur and mentioned_user_wzmianka != message.author:#artur
                        Responses = ["Andzia mu dzwoniła to śpi pewnie", "To ty _member_ nie wiesz, że on mi teraz kuchnie sprząta?"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == ola and mentioned_user_wzmianka != message.author:#ola
                        Responses = ["Zostaw ją, sra pewnie", "_member_ jak przecież ona z discorda korzystać nie umie"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == andzia and mentioned_user_wzmianka != message.author:#andzia
                        Responses = ["Kurwa zmyware spingował. Jeszcze tego tylko brakowało", "Na chuj ją _member_ pingujesz? Przecież w kuchni na pewno siedzi to nie widzi"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == daniel and mentioned_user_wzmianka != message.author:#daniel
                        Responses = ["Zaś w te fasole będą grać...", "Kurwa, _member_, przecież on tera rompera pewnie znowu zeruje."]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == ciompek and mentioned_user_wzmianka != message.author:#ciompek
                        Responses = ["No nie no kurwa na chuj go wołasz", "_member_ kurwa jadłem, a mi o nim przypomniałeś"]
                        msg = random.choice(Responses)
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == kuba and mentioned_user_wzmianka != message.author:#kuba
                        Responses = ["Ten grubas pewnie okularów po krzakach szuka", "_member_ daj mu kurwa wytrzeźwieć"]
                        msg = random.choice(Responses)    
                        msg = msg.replace("_member_", mentioned_author)
                    if mentioned_user_wzmianka == wojtek and mentioned_user_wzmianka != message.author:#wojtek
                        Responses = ["Pewnie żre grubas jeden", "Daj mu _member_ w spokoju małe dziewczynki pooglądać"]
                        msg = random.choice(Responses)    
                        msg = msg.replace("_member_", mentioned_author)
        if wiadomosc_usunieta != 1:
            await message.channel.send(msg)
        await client.process_commands(message)  
    await client.process_commands(message)

#===============DOŁĄCZANIE UŻYTKOWNIKA=======================
@client.event
async def on_member_join(member):
    try:
        general_channel = client.get_channel(ogolny_channel_const)  # Pobranie kanału o nazwie "ogólny"
    except:
        print("Nie znaleziono takiego kanału")
        return

    mention_member = member.mention
    
    with open("./powitania.json", 'r', encoding='utf-8') as file_ptr:
        powitanie = json.load(file_ptr)

    msg = random.choice(powitanie)["text"]

    if "_member_" in msg:
        msg = msg.replace("_member_", mention_member)
    if general_channel:
        await general_channel.send(msg)
    else:
        print("Nie znaleziono kanału o nazwie 'ogólny'")

#=================GIGAGORZEL COMMAND=================
@client.command()
async def gigagorzel(ctx):
    embed=discord.Embed(title="GigaGorzel Komendy", color=0xff0000)
    embed=discord.Embed(description="Pamiętaj by jebać disa, a żubrówkę zerować")
    embed.add_field(name="@wzmianka", value="Nawet nie próbuj", inline=False)
    embed.add_field(name="!podjudź", value="Podjudź cwela", inline=False)
    embed.add_field(name="!huj", value="Mateusz Ziębakowski", inline=False)
    embed.add_field(name="!piwsko", value="Nie żałuj sobie królu", inline=False)
    #embed.add_field(name="!sagobaba", value="Obejrz se sago baba", inline=False)
    embed.add_field(name="!czoper", value="Degrengolada", inline=False)
    embed.add_field(name="!cytat", value="Historia pisze sie sama", inline=False)
    embed.add_field(name="!bandera", value="Tylko dla piratów!", inline=False)
    embed.add_field(name="!dzisio", value="Zaproszenie wszystkich do siebie, UŻYWAJ Z ROZWAGĄ", inline=False)

    await ctx.send(embed=embed)

#=================AKT COMMAND=====================
@client.command()
async def akt(message):
     ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
     if message.author == ja:
        embed=discord.Embed(title="GigaGorzel Update", color=0xff00dd)
        embed=discord.Embed(description="GIGAGORZEL został zauktualizowany!")
        embed.add_field(name="!bandera", value="Dodana komenda tylko dla piratów", inline=False)
        embed.set_footer(text="v2.137")
        await message.send(embed=embed)

#==================RST COMMAND===============
@client.command()
async def rst(message):
     ja = next((x for x in message.guild.members if x.name == "duvvelsheyss"), None)
     if message.author == ja:
        embed=discord.Embed(title="GigaGorzel RESET", color=0xff00dd)
        embed=discord.Embed(description="GIGAGORZEL jest OFFLINE!")
        await message.send(embed=embed)

#==============PIRACI COMMANDS================

@client.command()
async def bandera(ctx):
    piraciChannel = client.get_channel(sea_of_thieves_channel_const)  # Pobranie kanału o ID
    piraci_role = discord.utils.get(ctx.guild.roles, name="Pirat morza złodziei")
    bandery = ["Poszukiwacze skarbów", "Zakon dusz", "Gildia kupiecka", "Zew łowcy", "Atena"]
    if piraciChannel:
        #msg = ["Arr kurba, proponuję zagranie frakcją _frakcja_. Bodajby tylko dwuojcowych cweli na sesji nie wylosowało.", "Wybieram wam frakcję do grania - CWELE! Kurwa żartuję, zagracie frakcją _frakcja_."]
        try:
            with open("./wybor_bandery_sot_msg.json", 'r', encoding='utf-8') as file_ptr:
                bandera_respond = json.load(file_ptr)
        except:
            print("jsonchuj")
        bandera = random.choice(bandery)
        msg = random.choice(bandera_respond)["text"]
        if "_frakcja_" in msg:
            try:
                msg = msg.replace("_frakcja_", bandera)
                if piraci_role:
                    msg = msg.replace("_role_", piraci_role.mention)
                else:
                    msg = msg.replace("_role_", "Piraci")
                await piraciChannel.send(msg)
            except:
                print("nie działo")

#=============TEST CODE===================
"""@client.event
async def on_message(message):
    if message.channel.id == sea_of_thieves_channel_const:
        if message.content.startswith("!"):
            pass
        else:
            if message.author != client.user:#ROZRÓŻNIANIE SŁÓW
                cwel_words = ["cwel"]
                cwel_sent = 0
                for cwel in cwel_words:
                    if cwel in message.content.lower():
                        cwel_sent += 1
                        if cwel_sent == 1:
                            await message.channel.send("Cwel to taki dwuojcowy skurwysyn, którego należy zagłodzić na śmierć a potem jebać - w tej kolejności jak jego ojcowie lubią.")
"""
"""@client.event
async def on_voice_state_update(member, before, after):
    # Sprawdzamy, czy użytkownik dołączył do kanału głosowego
    if before.channel is None and after.channel is not None:
        JD_channel = client.get_channel(1140742687956414635)  # Pobranie kanału o ID
        if not JD_channel:
            print("Nie znaleziono kanału o ID 1140742687956414635")
            return

        mention_member = member.mention
        with open("./jdjoin.json", 'r', encoding='utf-8') as file_ptr:
            JD1join = json.load(file_ptr)

        msg = random.choice(JD1join)["text"]

        if "_member_" in msg:
            msg = msg.replace("_member_", mention_member)
        else:
            msg = msg.replace("_member_", "chuj")

        try:
            await JD_channel.send(msg)
        except Exception as e:
            print(f"Błąd wysyłania wiadomości: {e}")"""
#============ENDTESTCODE===============

client.run("MTEyODY0Mjg4NTEwMTgyNjA0OQ.Gk1p2N.wPUwGVgTuiBsWbRNq_MB640ZtfRGAMFU7gpywE")
