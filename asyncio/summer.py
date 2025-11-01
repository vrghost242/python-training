import json
import aiohttp
import asyncio
import time


URL="https://qrng.anu.edu.au/API/jsonI.php"


async def worker(name: str, n: int, session: aiohttp.ClientSession):
    print(f'{name} started')
    response = await session.request(method='GET', url=f'{URL}?length={n}&type=uint16')
    print(f'{name} got response')
    value = await response.text()
    json_value = json.loads(value)
    print(json.dumps(json_value, indent=4))
    return json_value['data']

async def main():
    async with aiohttp.ClientSession() as session:
        ranndlist = await worker('ranndlist', 10, session)
        print(ranndlist)
    pass


if __name__ == "__main__":
    start = time.perf_counter()
    asyncio.run(main())
    elapsed = time.perf_counter() - start
    print(f"This took  {elapsed:0.2f} seconds")