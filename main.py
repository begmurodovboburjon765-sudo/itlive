import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot,Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import menu, kurslar
load_dotenv()

TOKEN=getenv("BOT_TOKEN")
dp=Dispatcher()

@dp.message(Command("start"))
async def command_start(msg:Message):
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name}",reply_markup=menu)

@dp.message(F.text=="IT live o'quv markazi haqida")
async def info(msg:Message):
    await msg.answer("""Biz haqimizda
    IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
    IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish 
    IT sohasida xizmatlarini yetkazib berish dan iborat. Bizning akademiyamiz axborot texnologiyalarining 
    barcha tendensiyalari bilan yaqindan tanishtiradi. Shinam o‘quv binosi va zamonaviy texnologiyalarga 
    asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📗Kurslar")
async def courses(msg:Message):
    await msg.answer("Kurslardan birini tanlang.",reply_markup=kurslar)

@dp.message(F.text=="Foundation")
async def courses(msg:Message):
    await msg.answer("Ranglar fontlar Box model margin, padding, border Flexbox 1 qator joylashuv "
                     "Grid murakkab layout Responsive design telefon uchun moslashuv")

@dp.message(F.text=="Frontend")
async def courses(msg:Message):
    await msg.answer("Sayt dizaynini real sahifaga aylantirish Foydalanuvchi bilan qulay ishlaydigan interfeys qilish"
                     "Tugmalar va elementlarni ishlaydigan qilish Saytni telefon va kompyuterga moslash")

@dp.message(F.text=="Bachkend")
async def courses(msg:Message):
    await msg.answer("Backend bu sayt yoki ilovaning ichki qismi bo‘lib, foydalanuvchi ko‘rmaydigan barcha jarayonlarni "
                     "bajaradi, masalan ma’lumotlarni saqlash, server bilan ishlash va frontenddan kelgan so‘rovlarni qayta "
                     "ishlash; backendda "
                     "asosan Python, JavaScript, Java kabi tillar va Django, Node.js kabi texnologiyalar "
                     "ishlatiladi va u katta tizimlar uchun juda muhim hisoblanadi chunki hamma logika shu yerda yuradi")


@dp.message(F.text=="Kiberxavfsizlik")
async def courses(msg:Message):
    await msg.answer("Kiberxavfsizlik bu kompyuter tizimlari, saytlar va ma’lumotlarni xakerlar hujumidan, viruslardan "
                     "va o‘g‘irlanishdan himoya qilish sohasi bo‘lib, unda zaifliklarni topish, tizimni tekshirish va "
                     "xavfsizlikni kuchaytirish ishlari bajariladi, bu yo‘nalishda pentester, security analyst kabi kasblar "
                     "mavjud va u juda talabgir"
                     " hamda yuqori daromadli soha hisoblanadi lekin o‘rganish uchun sabr va kuchli bilim kerak bo‘ladi")


@dp.message(F.text=="Robototexnika")
async def courses(msg:Message):
    await msg.answer("Robototexnika bu robotlar yaratish va ularni boshqarish sohasi bo‘lib, u elektronika, mexanika "
                     "va dasturlashni birlashtiradi va Arduino hamda Raspberry Pi kabi qurilmalar yordamida robotlar, "
                     "dronlar va aqlli tizimlar yaratiladi, bu yo‘nalish juda qiziqarli va kreativ lekin texnik "
                     "bilimlar ko‘p va jihozlar ham kerak bo‘ladi")

@dp.message(F.text=="K.Savodxonlik")
async def courses(msg:Message):
    await msg.answer("Kompyuter savodxonligi bu IT ning eng asosiy bosqichi bo‘lib, kompyuterdan to‘g‘ri foydalanish, "
                     "internetda ishlash, Word, Excel, PowerPoint kabi dasturlarni bilish va fayllar bilan ishlashni "
                     "o‘z ichiga oladi va bu barcha IT yo‘nalishlarining poydevori hisoblanadi hamda har bir odamga kerak "
                     "bo‘ladigan eng oddiy va muhim bilimdir")


@dp.message(F.text=="🔙ortqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=menu)

@dp.message(F.text=="Lakatsiyamiz")
async def location(msg:Message):
    await msg.answer("Bizning lokatsiyamiz.")
    await msg.answer_location(40.497476325473386, 68.76732952360514)

@dp.message(F.text=="👨‍🏫Mentlar")
async def location(msg:Message):
    await msg.answer("Isroilov Ravshanbek"
                     " Omonqulov Jasurbek"
                     " Anorboyev Asilbek"
                     " Egashev Abdulla")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


