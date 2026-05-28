import queue
import random
import threading
import time


class Task:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def execute(self):
        number = random.randint(1, 100)

        print(
            f"Executing {self.name} "
            f"with number {number}"
        )

        time.sleep(random.uniform(0.5, 1.5))

        return number * 2

    def __lt__(self, other):
        return self.priority < other.priority


def producer(task_queue, producer_id, priority):
    for i in range(5):
        task = Task(
            name=f"Task-{producer_id}-{i}",
            priority=priority,
        )

        task_queue.put(task)

        print(
            f"Producer {producer_id} "
            f"created {task.name}"
        )

        time.sleep(random.uniform(0.2, 0.5))


def consumer(task_queue, consumer_id):
    while True:
        try:
            task = task_queue.get(timeout=2)

        except queue.Empty:
            print(
                f"Consumer {consumer_id} finished"
            )
            break

        result = task.execute()

        print(
            f"Consumer {consumer_id} "
            f"completed {task.name} "
            f"result={result}"
        )

        task_queue.task_done()


def main():
    task_queue = queue.PriorityQueue()

    producers = []
    consumers = []

    producer_configs = [
        (1, 1),
        (2, 2),
        (3, 3),
    ]

    for producer_id, priority in producer_configs:
        thread = threading.Thread(
            target=producer,
            args=(
                task_queue,
                producer_id,
                priority,
            ),
        )

        producers.append(thread)
        thread.start()

    for consumer_id in range(2):
        thread = threading.Thread(
            target=consumer,
            args=(
                task_queue,
                consumer_id,
            ),
        )

        consumers.append(thread)
        thread.start()

    for thread in producers:
        thread.join()

    task_queue.join()

    for thread in consumers:
        thread.join()

    print("\nAll tasks completed")


if __name__ == "__main__":
    main()
