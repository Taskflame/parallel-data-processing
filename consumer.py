import threading
from queue import Queue
from poison_pill import PoisonPill

class Consumer(threading.Thread):
    def __init__(self, queue: Queue):
        super().__init__()
        self.queue = queue

    def run(self):
        while True:
            task = self.queue.get()  # блокируется, если очередь пустая
            print(f"{self.name}  {type(task).__name__}", flush=True)

            try:
                if isinstance(task, PoisonPill):
                    return

                print(f"{self.name} start", flush=True)
                task.execute()
                print(f"{self.name} finish", flush=True)

            finally:
                self.queue.task_done()