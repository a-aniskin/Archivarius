import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()                                       # Загрузка переменных среды

intents = discord.Intents(                          # Описание намерений:
    messages=True,                                  # Работать с сообщениями
    message_content=True                            # Работать с содержимым сообщений
)
bot = commands.Bot(                                 # Экземпляр бота
    command_prefix=os.getenv("COMMAND_PREFIX"),     # Префикс команды. Пример: для команды !help префиксом является !
    intents=intents
)


@bot.command()
async def arch(context, *args):                     # Имя функции определяет имя команды
    request = await context.fetch_message(          # Получение по ID объекта прошения, на которое отвечают
        context.message.reference.message_id
    )
    archive = await context.guild.fetch_channel(    # Получение по ID объекта канала "архив". ID надо занести в .env
        int(os.getenv("ARCHIVE_CHANNEL_ID"))
    )

    request_author_id = request.author.id           # ID отправителя прошения
    request_content = request.content               # Текст прошения
    response = " ".join(args)                       # Ответ на прошение
    response_author_id = context.author.id          # ID отвечающего на прошение

    await context.message.delete()                  # Удаление прошения из канала прошений
    await request.delete()                          # Удаление вызова команды из канала прошений

    await archive.send(                             # Отправка в архив
        f"От: <@{request_author_id}>\n"
        f"```{request_content}```\n"
        f"Ответ:\n"
        f" {response}\n"
        f"Подпись: <@{response_author_id}>"
    )


bot.run(os.getenv("TOKEN"))                         # Запуск бота. Токен надо внести в .env
