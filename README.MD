P.S. тоже хочется скачать свой плейлист понравившихся песен из яндекс музыки?)

## Инструкция
#### Клонирование репозитория
```bash
git clone https://github.com/mrfix1033/yandex-music-track-list-downloader
cd yandex-music-track-list-downloader
```
#### Создание и активация окружения (необязательно)
```bash
# windows
python -m venv .venv
.venv\Scripts\activate
# linux
python3 -m venv .venv
source .venv/bin/activate
```
#### Установка зависимостей
```bash
pip install -U yandex-music
```
#### Запуск
```bash
python main.py
```
Дальше следуйте инструкциям программы, файл tracklist.txt будет в папке со скриптом