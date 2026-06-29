
import asyncio

from PIL import Image
import os
from pathlib import Path

from time import sleep

from src.tasks.celery_app import celery_instance
from src.utils.db_manager import DBManager
from src.database import session_maker_nullpull

@celery_instance.task
def test_task():
    sleep(5)
    print("IM done")

@celery_instance.task
def resize_image(image_path: str):

    output_dir: str = "src/static/images"
    sizes: list = [1000, 500, 300]
    # Создаём папку, если её нет
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Открываем изображение
    img = Image.open(image_path)
    
    # Получаем имя файла без расширения
    base_name = Path(image_path).stem
    ext = Path(image_path).suffix
    
    saved_paths = []
    
    for size in sizes:
        # Вычисляем новые размеры с сохранением пропорций
        ratio = size / img.width
        new_height = int(img.height * ratio)
        new_size = (size, new_height)
        
        # Изменяем размер
        resized_img = img.resize(new_size, Image.Resampling.LANCZOS)
        
        # Формируем имя файла
        filename = f"{base_name}_{size}px{ext}"
        filepath = Path(output_dir) / filename
        
        # Сохраняем с оптимизацией
        resized_img.save(filepath, optimize=True, quality=85)
        saved_paths.append(str(filepath))
        
        print(f"✅ Сохранено: {filepath} ({new_size[0]}x{new_size[1]}px)")
    
    # Закрываем изображение
    img.close()
    
    return saved_paths

async def get_bookings_with_today_checkin_helper():
    print("Я запускаюсь")
    async with DBManager(session_factory=session_maker_nullpull) as db:
        booking = await db.get_bookings_with_today_checkin()
    print(f'{booking}')

@celery_instance.task(name="booking_today_checkin")
def send_emails_to_users_with_today_checin():
    asyncio.run(get_bookings_with_today_checkin_helper())