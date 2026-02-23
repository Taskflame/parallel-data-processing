import argparse
from queue import Queue
from PIL import Image

from consumer import Consumer
from producer import Producer


def parse_args():
    p = argparse.ArgumentParser("image processor")
    p.add_argument("--input", "-i", required=True)
    p.add_argument("--output", "-o", required=True)
    p.add_argument("--threads", "-t", type=int, default=4)
    p.add_argument("--queue", "-q", type=int, default=10)
    p.add_argument("--task", "-s", type=int, default=50)
    p.add_argument("--mode", "-m", choices=["invert", "blur"], default="invert")
    return p.parse_args()


def main():
    args = parse_args()

    if args.threads <= 0 or args.queue <= 0 or args.task <= 0:
        raise ValueError("threads/queue/task must be > 0")

    print("open input", flush=True)
    input_image = Image.open(args.input).convert("RGB")
    w, h = input_image.size

    print("make output", flush=True)
    output_image = Image.new("RGB", (w, h))

    print("make queue", flush=True)
    q = Queue(maxsize=args.queue)

    print("start consumers", flush=True)
    consumers = [Consumer(q) for _ in range(args.threads)]
    for i, c in enumerate(consumers, 1):
        c.name = f"consumer-{i}"
        print("start", c.name, flush=True)
        c.start()

    print("start producer", flush=True)
    producer = Producer(
        queue=q,
        input_pixels=input_image.load(),
        output_pixels=output_image.load(),
        width=w,
        height=h,
        chunk_size=args.task,
        consumers_count=args.threads,
        mode=args.mode,
    )
    producer.name = "producer"
    producer.start()

    print("wait producer", flush=True)
    producer.join()

    print("wait queue", flush=True)
    q.join()

    print("wait consumers", flush=True)
    for c in consumers:
        c.join()

    print("save output", flush=True)
    output_image.save(args.output)

    print("done", flush=True)


if __name__ == "__main__":
    main()