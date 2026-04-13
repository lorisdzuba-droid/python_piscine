# noqa
import random
import time
import sys
from typing import Any


def _events(count: int = 50) -> list[dict[str, Any]]:
    """Generate a list of random game events.

    This version stores all events in memory at once.

    Args:
        count (int): Number of events to generate.

    Returns:
        list[dict[str, any]]: List of event dictionaries.
    """
    players = [
        'bob',
        'alice',
        'charlie']
    event_types = [
        'login',
        'logout',
        'kill',
        'death',
        'level_up',
        'item_found']
    events = []

    for event_id in range(1, count + 1):
        event = {
            'id': event_id,
            'player': random.choice(players),
            'event_type': random.choice(event_types),
            'data': {
                'level': random.randint(1, 50),
            }
        }
        events.append(event)

    return events


def _events_for_stream(count, batch_size: int = 1):
    """Generate game events as a stream.

    This version yields events in batches to save memory.

    Args:
        count: Number of events to generate.
        batch_size (int): Size of each batch.

    Yields:
        list: Batch of event dictionaries.
    """
    batch = []
    players = [
        'bob',
        'alice',
        'charlie']
    event_types = [
        'login',
        'logout',
        'kill',
        'death',
        'level_up',
        'item_found']

    for event_id in range(1, count + 1):
        event = {
            'id': event_id,
            'player': random.choice(players),
            'event_type': random.choice(event_types),
            'data': {
                'level': random.randint(1, 50),
            }
        }
        batch.append(event)
        if len(batch) >= batch_size or event_id == count:
            yield batch
            batch = []


def fibonaci(count, batch_size: int = 50):
    """Generate Fibonacci numbers in batches.

    Args:
        count: Number of Fibonacci numbers to generate.
        batch_size (int): Size of each batch.

    Yields:
        list: Batch of Fibonacci numbers.
    """
    a, b = 0, 1
    batch = []
    for i in range(1, count + 1):
        batch.append(a)
        a, b = b, a + b
        if len(batch) >= batch_size or i == count:
            yield batch
            batch = []


def prime():
    """Generate prime numbers indefinitely.

    Yields:
        int: Next prime number.
    """
    yield 2
    a = 3

    while True:
        is_prime = True
        div = 2
        while div * div <= a:
            if a % div == 0:
                is_prime = False
                break
            div += 1
        if is_prime:
            yield a
        a += 2


start_time = time.time()
n = 100
treasure = 0
level = 0
high_level = 0
batch_id = 0
events = _events(n)
print("=== Game Data Stream Processor ===\n")
print(f"=== processing {n} games events with 'store everything' ===\n")

for event in events:
    print(f"Event {event['id']}: Player {event['player'] }\
 (level {event['data']['level']}) {event['event_type']}")

list_memory = sys.getsizeof(events)
list_time = time.time() - start_time

print(f"    Temps: {list_time}s")
print(f"    Mémoire: {list_memory:,} octets")

print("\n         === VS ===          \n\n"
      f"=== processing {n} games events with 'stream everything' ===\n")

start_time = time.time()

events_flow = _events_for_stream(n, 2)
it = iter(events)
print(it)
it_mem = sys.getsizeof(it)
print(f"{it_mem:,}")
print(events_flow)
gen_time = time.time() - start_time
gen_mem = sys.getsizeof(events_flow)
for batch in events_flow:
    batch_id += 1
    for event in batch:
        print(f"{batch_id} Event {event['id']}: Player {event['player'] }\
(level {event['data']['level']}) {event['event_type']} ")
        if event['event_type'] == 'item_found':
            treasure += 1
        if event['event_type'] == 'level_up':
            level += 1
        if event['data']['level'] <= 10:
            high_level += 1

print(f"    Temps: {gen_time}s")
print(f"    Mémoire: {gen_mem:,} octets\n")

print("=== Stream Analytics ===")
print(f"Total events processed: {n}")
print(f"High-level players (10+): {high_level}")
print(f"Treasure events: {treasure}")
print(f"Level-up events: {level}")

print("\n=== Generator Demonstration ===")
count = 10
batch = 3
gen_fibo = fibonaci(count, batch)
print(f"Fibonacci sequence (first {count}):", end=" ")
for batch in gen_fibo:
    for num in batch:
        print(f"{num}", end=" ")

n = 5
i = prime()
print(f"\nPrime numbers (first {n}): ", end="")
for j in range(1, n + 1):
    print(next(i), end=" ")
