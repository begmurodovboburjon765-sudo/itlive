from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="IT live o'quv markazi haqida")],
    [KeyboardButton(text="📗Kurslar"),KeyboardButton(text="👨‍🏫Mentlar")],
    [KeyboardButton(text="📞Nomer qoldirish",request_contact=True),KeyboardButton(text="Lakatsiyamiz")],
],resize_keyboard=True)

kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Foundation"),KeyboardButton(text="Frontend")],
    [KeyboardButton(text="Bachkend"),KeyboardButton(text="Kiberxavfsizlik")],
    [KeyboardButton(text="Robototexnika"),KeyboardButton(text="K.Savodxonlik")],
    [KeyboardButton(text="🔙ortqaga")]
],resize_keyboard=True)