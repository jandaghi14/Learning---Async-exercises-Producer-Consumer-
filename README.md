# Async/Await Practice - Day 64-65

Learning asynchronous programming in Python with `asyncio`.

## Projects

### 1. GitHub User Fetcher
Fetches multiple GitHub users simultaneously using async HTTP requests.

**Performance:**
- Sequential: ~5 seconds (one after another)
- Async: ~0.87 seconds (all at once!)

**Key concepts:**
- `aiohttp.ClientSession()` for async HTTP requests
- `asyncio.gather()` to run multiple tasks concurrently
- `async with` for async context managers

### 2. Weather Checker
Fetches weather data for multiple cities simultaneously.

**Features:**
- Real-time weather from wttr.in API
- Concurrent requests for 5 cities
- ~1 second total execution time

### 3. Producer-Consumer Pattern
Demonstrates async task coordination without HTTP requests.

**Scenario:**
- 4 producers creating items at random speeds
- 3 consumers competing to process items
- Uses `asyncio.Queue()` for coordination

**Key concepts:**
- `asyncio.Queue()` - async queue
- `asyncio.create_task()` - start background tasks
- `queue.put()` / `queue.get()` - add/remove items
- `queue.task_done()` - mark item processed
- `queue.join()` - wait for all items processed
- Task cancellation with `task.cancel()`

## What I Learned

### Core Async Concepts
- `async def` - defines async function (can pause/wait)
- `await` - pauses function, lets other tasks run
- `asyncio.run()` - entry point for async code
- `asyncio.sleep()` - async sleep (doesn't block other tasks)

### Running Multiple Tasks
- `asyncio.gather(*tasks)` - run tasks concurrently, wait for all to finish
- `asyncio.create_task()` - start task in background, don't wait
- `*` operator - unpacks list into separate arguments

### Async HTTP Requests
- `aiohttp` - async version of `requests`
- `async with aiohttp.ClientSession()` - reusable connection
- `await response.json()` - parse JSON response
- `await response.text()` - get text response

### Task Coordination
- `asyncio.Queue()` - async-safe queue
- Producer-consumer pattern
- Manual task cancellation

## Key Differences

### `time.sleep()` vs `asyncio.sleep()`
```python
time.sleep(1)        # ❌ Blocks everything
await asyncio.sleep(1)  # ✅ Only pauses this task
```

### `gather()` vs `create_task()`
```python
# gather() - waits for all to finish
await asyncio.gather(task1, task2)

# create_task() - starts in background
task = asyncio.create_task(task1)  # Doesn't wait
```

### Sequential vs Concurrent
```python
# Sequential (slow)
await task1()  # Wait 1s
await task2()  # Wait 1s
# Total: 2s

# Concurrent (fast)
await asyncio.gather(task1(), task2())
# Total: 1s (both run together!)
```

## Usage
```python
# Run any async program
asyncio.run(main())
```

## Performance Gains

When tasks involve **waiting** (I/O, network, sleep):
- 5 tasks sequentially: 5 seconds
- 5 tasks with async: ~1 second (5x faster!)

## Files
- `github_fetcher.py` - Fetch multiple GitHub users
- `weather_checker.py` - Fetch weather for multiple cities
- `producer_consumer.py` - Task coordination with queues