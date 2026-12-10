import os
import re
import sys
import time

try:
    import yt_dlp
except ImportError:
    print("❌ Библиотека yt-dlp не установлена.")
    print("Установите её командой: pip install yt-dlp")
    sys.exit(1)


def normalize_youtube_url(url: str) -> str:
    patterns = [
        r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/|youtube\.com/shorts/)([a-zA-Z0-9_-]{11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            video_id = match.group(1)
            return f"https://youtu.be/{video_id}"
    return url


def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '?%').strip()
        speed = d.get('_speed_str', 'N/A').strip()
        eta = d.get('_eta_str', 'N/A').strip()
        print(f"\r⏳ Скачано: {percent} | Скорость: {speed} | Осталось: {eta}    ",
              end='', flush=True)
    elif d['status'] == 'finished':
        print("\r✅ Загрузка завершена, идёт сохранение файла...            ")


def download_video(video_url: str, output_path: str) -> bool:
    try:
        os.makedirs(output_path, exist_ok=True)
    except OSError as e:
        print(f"❌ Не удалось создать папку '{output_path}': {e}")
        return False

    normalized_url = normalize_youtube_url(video_url)
    if normalized_url != video_url:
        print(f"🔗 Ссылка преобразована в короткий формат: {normalized_url}")

    ydl_opts = {
        'format': 'best[height<=720]/best',
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'progress_hooks': [progress_hook],
        'quiet': True,
        'no_warnings': True,
        'restrictfilenames': False,
        'socket_timeout': 30,
        'cookiesfrombrowser': ('firefox',),
        'extractor_args': {'youtube': {'player_client': ['mweb', 'tv', 'web_safari']}},
        'remote_components': ['ejs:github'],
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-us,en;q=0.5',
        },
    }

    try:
        print(f"\n🔍 Получаю информацию о видео: {normalized_url}")
        print("⏳ Это может занять несколько секунд...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(normalized_url, download=False)

            if 'entries' in info:
                info = info['entries'][0]

            title = info.get('title', 'без названия')
            duration = info.get('duration')
            dur_str = f"{duration // 60}:{duration % 60:02d}" if duration else "N/A"

            print(f"🎬 Название: {title}")
            print(f"⏱️  Длительность: {dur_str}")
            print("⬇️  Начинаю скачивание...\n")

            ydl.download([normalized_url])

        print(f"\n📁 Файл сохранён в: {os.path.abspath(output_path)}")
        return True

    except yt_dlp.utils.DownloadError as e:
        msg = str(e)
        print("\n--- ДЕТАЛИ ОШИБКИ ---")
        print(msg)
        print("---------------------")

        if "Requested format is not available" in msg or "Only images are available" in msg:
            print("\n❌ Для этого видео YouTube отдаёт только миниатюры (SABR).")
            print("💡 Скопируйте ссылку через кнопку «Поделиться» под видео —")
            print("   короткие ссылки youtu.be работают стабильнее.")
        elif "Private video" in msg:
            print("\n❌ Это приватное видео — доступ запрещён.")
        elif "age" in msg.lower() or "sign in" in msg.lower():
            print("\n❌ Видео имеет возрастное ограничение или требует входа.")
        elif "not available" in msg.lower() or "unavailable" in msg.lower():
            print("\n❌ Видео недоступно (удалено или заблокировано по региону).")
        elif "is not a valid URL" in msg:
            print("\n❌ Некорректный URL. Проверьте ссылку.")
        elif "timed out" in msg.lower():
            print("\n❌ Превышено время ожидания.")
        else:
            print("\n❌ Ошибка скачивания. Смотрите детали выше.")
        return False

    except Exception as e:
        print(f"\n❌ Непредвиденная ошибка: {e}")
        return False


def main():
    print("=" * 55)
    print("  YouTube Downloader (до 720p)")
    print("=" * 55)

    while True:
        url = input("\n🔗 Введите URL видео YouTube: ").strip()
        if not url:
            print("⚠️  URL не может быть пустым. Попробуйте снова.")
            continue

        folder = input("📂 Введите путь к папке для сохранения (Enter — текущая): ").strip()
        if not folder:
            folder = "."

        success = download_video(url, folder)

        if success:
            print("\n🎉 Видео успешно скачано!")
        else:
            print("\n😕 Скачать не удалось.")

        again = input("\n🔄 Скачать ещё одно видео? (y/n): ").strip().lower()
        if again not in ('y', 'yes', 'д', 'да'):
            print("\n👋 До свидания!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⛔ Прервано пользователем.")
        sys.exit(0)