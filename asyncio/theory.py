from random import randint
import time
import asyncio




def odds(start: int, stop: int):
    for odd in range(start, stop+1,2):
        yield odd

async def squareodds(start: int, stop: int):
    for odd in odds(start, stop):
        await asyncio.sleep(randint(1,3))
        yield odd ** 2


async def randn():
    await asyncio.sleep(3)
    return randint(1,100)

async def main():
    odd_values = [ x for x in odds(1, 151)]
    odds2 = tuple(odds(1, 15))
    print(odds2)
    start = time.perf_counter()
    r = await randn()
    elapsed = time.perf_counter() - start
    print(f"r: {r} in {elapsed:0.2f} seconds")

    async for x in squareodds(1, 5):
        elapsed = time.perf_counter() - start
        print('square odd ', x, ' in ', elapsed, ' seconds')
    start = time.perf_counter()
    r =  await asyncio.gather(*(randn() for _ in range(100)))
    elapsed = time.perf_counter() - start
    print(f"r: {r} in {elapsed:0.2f} seconds")
if __name__ == "__main__":
    asyncio.run(main())