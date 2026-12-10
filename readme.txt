YouTube Downloader (до 720p)
Скрипт для скачивания видео с YouTube в качестве до 720p, написанный на Python с использованием yt-dlp. Для обхода ограничений YouTube (SABR, PO Token) используется Docker-контейнер bgutil-ytdlp-pot-provider.

Что установить
Docker Desktop (уже установлен)

Python 3.10+ (рекомендуется 3.14)

Firefox (желательно войти в аккаунт YouTube)

Deno (опционально, для решения JS-задач)

Запуск
1. Запустить контейнер с PO Token провайдером
Выполните в терминале:

bash
docker run -d --name bgutil-pot-provider -p 4416:4416 --init brainicism/bgutil-ytdlp-pot-provider
Если контейнер уже создан ранее, просто запустите его:

bash
docker start bgutil-pot-provider
2. Установить зависимости Python
В терминале PyCharm (с активированным .venv) выполните:

bash
pip install -U yt-dlp
pip install -U bgutil-ytdlp-pot-provider