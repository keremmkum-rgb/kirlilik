import discord
from discord.ext import commands


bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı!")

@bot.command()
async def kirlilik(ctx):
    await ctx.send(" Çevre kirliliğini önlemek için neler yapabiliriz?")
    await ctx.send ("""1. Çevre konusunda bilgi edinin. 
2. Kirliliğe engel olun. Yerlere çöp atmayın. Bu alışkanlığı çocuklarınıza edindirin.
3. Atıklarınızı ayrıştırın, geri dönüşüme katkı sağlayın.
4. Naylon poşet kullanımını azaltın. Alışverişlerinizde bez çanta kullanın.
5. Kâğıt havlu kullanımını azaltın.
6. Dişinizi fırçalarken, banyo yaparken ve mutfakta çeşmeyi açık bırakmayın.
7. Enerji tasarruflu ampuller kullanın.
8. Atık pilleri çöpe değil, atık pil kutusuna atın.
9. Bitkisel atık yağları, çöpe ya da lavaboya dökmeyin. En yakın atık yağ toplama bidonuna atın.
10. Yazışmalarınızda çıktı almamaya dikkat edin, e-posta kullanın.
11. Tek kullanımlık tabak, bardak yerine, seramik tabaklar ve metal aletler kullanın.
12. Kişisel matara kullanarak, pet şişe kullanımını azaltın.
13. İşyerinizde kendinize ait kupa edinin.
14. Pikniğe gittiğinizde atıklarınızı biriktirerek eve dönüşte geri dönüşüm kutularına atın.
15. Yerel besinleri kullanmaya özen gösterin.
16. Bilinçli tüketin, tasarruflu davranın, çevre dostu olun.
17. Sık kullanılan cihazlar için şarj edilebilir piller satın alın.
18. Kullanmadığınız elektrikli aletleri fişten çekin.
19. Isınma için havayı kirletici yakıtlar kullanmaktan kaçının.
20. Binanızda düzenli baca temizliği yapılmasına önem verin.
21. Binanızda ısı yalıtımına önem verin.
22.. Kısa mesafelerde yürüyün ya da bisiklet kullanın. Bireysel araç kullanımı yerine toplu taşıma tercih edin.
23. Ormanları koruyun. Fotosentez dünyadaki tek oksijen kaynağıdır.""")
     
#def check(msg):
#    return msg.author == ctx.author and msg.channel == ctx.channel

bot.run(TOKEN)