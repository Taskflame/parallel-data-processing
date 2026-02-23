from task import Task

class ImageTask(Task):
    def __init__(self, mode, input_pixels, output_pixels, width: int, height: int, y_start: int, y_end: int):
        self.mode = mode
        self.input_pixels = input_pixels
        self.output_pixels = output_pixels
        self.width = width
        self.height = height
        self.y_start = y_start
        self.y_end = y_end

    def invert(self):
        for y in range(self.y_start, self.y_end):
            for x in range(self.width):
                r, g, b = self.input_pixels[x, y]
                self.output_pixels[x, y] = (255 - r, 255 - g, 255 - b)

    def blur(self):
        for y in range(self.y_start, self.y_end):
            for x in range(self.width):
                r_sum = 0
                g_sum = 0
                b_sum = 0
                count = 0

                for dy in (-1, 0, 1):
                    ny = y + dy
                    if ny < 0 or ny >= self.height:
                        continue

                    for dx in (-1, 0, 1):
                        nx = x + dx
                        if nx < 0 or nx >= self.width:
                            continue

                        r, g, b = self.input_pixels[nx, ny]
                        r_sum += r
                        g_sum += g
                        b_sum += b
                        count += 1

                self.output_pixels[x, y] = (
                    r_sum // count,
                    g_sum // count,
                    b_sum // count,
                )

    def execute(self):
        if self.mode == "invert":
            self.invert()
            return

        if self.mode == "blur":
            self.blur()
            return

        raise ValueError(f"Unsupported mode: {self.mode}")