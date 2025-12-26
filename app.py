import asyncio
import random


async def producer(queue , producer):
    for i in range(5):
        item = f"Producer-{producer}-Item-{i}"
        await asyncio.sleep(random.uniform(0.1, 0.5))
        await queue.put(item)
        print(f"✅ Produced: {item}")
    print(f"{producer}'s job is fonished")
    
async def consumer(queue , consumer):
    while True:
        item = await queue.get()
        await asyncio.sleep(random.uniform(0.1, 0.5))
        print(f"🔵 Consumer-{consumer} got: {item}")
        queue.task_done()

async def main():
    queue=asyncio.Queue()
    consumers = [
        asyncio.create_task(consumer(queue , "B1")),
        asyncio.create_task(consumer(queue , "B2")),
        asyncio.create_task(consumer(queue , "B3"))
        
    ]
    
    await asyncio.gather(
        producer(queue , "A1"),
        producer(queue , "A2"),
        producer(queue , "A3"),
        producer(queue , "A4"),
        
    )
    
    await queue.join()
    
    for c in consumers:
        c.cancel()
        
asyncio.run(main())
    
    