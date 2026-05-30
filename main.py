import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# ВСТАВЬТЕ СЮДА ВАШ ТОКЕН ОТ BOTFATHER
BOT_TOKEN = '8857909274:AAHrgz7zPnRgP7IDLOy8QJdOszGX_7hktRw'

# Настройка логирования (чтобы видеть ошибки в терминале)
logging.basicConfig(level=logging.INFO)

# Создаем объекты бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я твой финансовый помощник.")

# Основная функция запуска
async def main():
    # Запускаем процесс долгого опроса (поллинга)
    await dp.start_polling(bot)

if __name__ == "__main__":
    # Запускаем асинхронную функцию main
    asyncio.run(main())