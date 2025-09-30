import os
from aiogram import Bot, Dispatcher, types, executor

TOKEN = os.environ["7986831283:AAGmR_wVNfl2Mthd6MZd03XWFRHAHBzBOT4"]  # токен из BotFather

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.reply("Привет! Я твой бот.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
