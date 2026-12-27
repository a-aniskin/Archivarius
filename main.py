from discord import Intents
from os import getenv
from yaml import safe_load
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()                                           # Загрузка пееменных среды
with (open("config.yaml", encoding="utf-8")             # Чтение данных из config.yaml
      as config_file):
    config = safe_load(config_file)

intents = Intents(                                      # Описание намерений:
    messages=True,                                      # Работать с сообщениями
    message_content=True,                               # Работать с содержимым сообщений
    guilds=True                                         # Работать с дискорд-серверами. Нужно для проверки ролей
)
bot = commands.Bot(                                     # Экземпляр бота
    command_prefix=config["bot"]["command_prefix"],     # Префикс команды. Пример: для команды !help префикс - !
    intents=intents
)


@bot.command()
@commands.has_any_role(*config["access"])               # Проверка доступа
async def arch(context, *args):                         # Имя функции определяет имя команды
    request = await context.fetch_message(              # Получение по ID объекта прошения, на которое отвечают
        context.message.reference.message_id
    )
    archive = await context.guild.fetch_channel(        # Получение по ID объекта канала "архив"
        config["bot"]["archive_channel_id"]
    )

    request_author_id = request.author.id               # ID отправителя прошения
    request_content = request.content                   # Текст прошения
    if len(args) > 0:
        response = " ".join(args)                       # Ответ на прошение
    else:
        response = "Архив"                              # Ответ на прошение, если команда вызвана без параметров.
    response_author_id = context.author.id              # ID отвечающего на прошение

    await context.message.delete()                      # Удаление прошения из канала прошений
    await request.delete()                              # Удаление вызова команды из канала прошений

    await archive.send(                                 # Отправка в архив
        f"От: <@{request_author_id}>\n"
        f"```{request_content}```\n"
        f"Ответ:\n"
        f" {response}\n"
        f"Подпись: <@{response_author_id}>"
    )


bot.run(getenv("ARCHIVARIUS_SECRET_KEY"))               # Запуск бота. Токен надо внести в .env
