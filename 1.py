import time
import asyncio
from functools import wraps

def async_timer(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = asyncio.get_event_loop().time()
        result = await func(*args, **kwargs)
        stop = asyncio.get_event_loop().time()
        print(f'{func.__name__ } выполнилась за {stop - start:.2f} секунд')
        return result
    return wrapper

    
@async_timer
async def get_data_from_database(query: str):
    print(f"Получен запрос {query}")
    if query == "Сочи":
        await asyncio.sleep(4)
    if query == 'Дубай':
        await asyncio.sleep(4)
    print(f"Данные получены {query}")


async def main():
    result_sochi, result_dubai = await asyncio.gather(
    get_data_from_database('Сочи'),
    get_data_from_database('Дубай'),
)
    
if __name__ == '__main__':
    asyncio.run(main())



