# 🎥 Инструкция по запуску YouTube Downloader (с Docker)

Скрипт для скачивания видео с YouTube в качестве до 720p, написанный на Python с использованием `yt-dlp`. Для обхода ограничений YouTube (SABR, PO Token) используется Docker-контейнер `bgutil-ytdlp-pot-provider`.

## 📋 Пошаговая инструкция запуска

### Шаг 1. Подготовка Docker Desktop

Если Docker ещё не установлен:
1. Скачайте **Docker Desktop** с официального сайта: [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
2. Установите и запустите. Дождитесь, пока в трее появится значок «Docker is running».

### Шаг 2. Запустите контейнер с PO Token провайдером

Откройте **PowerShell** (или терминал PyCharm) и выполните команду:

```bash
docker run -d --name bgutil-pot-provider -p 4416:4416 --init brainicism/bgutil-ytdlp-pot-provider
```
Проверка, что контейнер запущен:  
```bash
docker ps
```

Вы должны увидеть строку с именем bgutil-pot-provider и статусом Up.

⚠️ Если контейнер уже был создан ранее (например, после перезагрузки компьютера), просто запустите его:  

```bash
docker start bgutil-pot-provider
```

### Шаг 3. Откройте проект в PyCharm
Откройте ваш проект youtube_download.

Убедитесь, что внизу справа выбран интерпретатор .venv (Python 3.14).

### Шаг 4. Установите зависимости
В терминале PyCharm (с активированным .venv) выполните:  

```bash
pip install -U yt-dlp
pip install -U bgutil-ytdlp-pot-provider
```

Deno, который вы установили ранее, тоже пригодится — yt-dlp использует его для решения JS-задач.

### Шаг 5. Войдите в YouTube в Firefox
Откройте Firefox.

Залогиньтесь в свой аккаунт YouTube (или хотя бы откройте youtube.com как гость).

Не закрывайте Firefox — скрипт будет брать оттуда cookies.

### Шаг 6. Сохраните финальный код
Создайте (или замените) файл download_youtube.py в проекте. Скопируйте туда код из раздела ниже.

Запустите download_youtube.py  
Укажите ссылку на видео и путь для сохранения файла
