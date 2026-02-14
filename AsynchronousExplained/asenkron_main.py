import asyncio

async def func1():
    print("func1 başladı.")
    await asyncio.sleep(5) #non blocking delay simülasyonu
    print("func1 bitti.")
    return 5

async def func2():
    print("func2 başladı.")
    await asyncio.sleep(5) #non blocking delay simülasyonu
    print("func2 bitti.")
    return 10

async def main():

    task1 = asyncio.create_task(func1())
    task2 = asyncio.create_task(func2())

    x = await task1
    y = await task2

    print(f"x is {x}")
    print(f"y is {y}")

if __name__ == "__main__":
    asyncio.run(main())