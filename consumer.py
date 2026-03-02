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
            print(self.name, "got", type(task).__name__)

            try:
                if isinstance(task, PoisonPill):
                    return

                print(f"{self.name} start")
                task.execute()
                print(f"{self.name} finish")

            finally:
                self.queue.task_done()

