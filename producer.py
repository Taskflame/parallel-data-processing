import threading
from queue import Queue

from poison_pill import PoisonPill
from image_task import ImageTask


class Producer(threading.Thread):
    def __init__(
        self,
        queue: Queue,
        input_pixels,
        output_pixels,
        width: int,
        height: int,
        chunk_size: int,
        consumers_count: int = 1,
        mode: str = "invert",
    ):
        super().__init__()
        self.queue = queue
        self.input_pixels = input_pixels
        self.output_pixels = output_pixels
        self.width = width
        self.height = height
        self.chunk_size = chunk_size
        self.consumers_count = consumers_count
        self.mode = mode

    def run(self):
        print("prosucer started", flush=True)

        for y_start in range(0, self.height, self.chunk_size):
            y_end = min(y_start + self.chunk_size, self.height)

            task = ImageTask(
                mode=self.mode,
                input_pixels=self.input_pixels,
                output_pixels=self.output_pixels,
                width=self.width,
                height=self.height,
                y_start=y_start,
                y_end=y_end,
            )

            self.queue.put(task)
            print(f"producer add task: rows {y_start}-{y_end - 1}", flush=True)

        for i in range(self.consumers_count):
            self.queue.put(PoisonPill())
            print(f"producer add poisonpill {i + 1} from {self.consumers_count}", flush=True)
        print("prosucer finished", flush=True)