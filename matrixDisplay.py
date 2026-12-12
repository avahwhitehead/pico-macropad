import neopixel

def display_grid(grid):
    for row in grid:
        print('', end='|')
        for col in row:
            print("{0:2d}".format(col), end='|')
        print()
    print()
    print()

def build_pixel_grid(min_pixel, width, height, is_reversed):
    pixels = []

    if is_reversed:
        for row in reversed(range(height)):
            current_row = []
            pixels.append(current_row)

            for col in reversed(range(width)):
                pixel_index = min_pixel + (row * width + col)
                current_row.append(pixel_index)
    else:
        for row in range(height):
            current_row = []
            pixels.append(current_row)

            for col in range(width):
                pixel_index = min_pixel + (row * width + col)
                current_row.append(pixel_index)

    return pixels

class NeoPixelMatrix:
    pixels = None
    transformation_matrix = None

    PANEL_COUNT = 4
    PANEL_PIXEL_ROWS = 8
    PANEL_PIXEL_COLS = 8

    def __init__(self, txPin):
        self.pixels = neopixel.NeoPixel(txPin, self.PANEL_PIXEL_ROWS * self.PANEL_PIXEL_COLS * self.PANEL_COUNT, auto_write = False)

        panel_rows = [
            [
                build_pixel_grid(0, self.PANEL_PIXEL_COLS, self.PANEL_PIXEL_ROWS, False),
                build_pixel_grid(192, self.PANEL_PIXEL_COLS, self.PANEL_PIXEL_ROWS, True),
            ],
            [
                build_pixel_grid(64, self.PANEL_PIXEL_COLS, self.PANEL_PIXEL_ROWS, False),
                build_pixel_grid(128, self.PANEL_PIXEL_COLS, self.PANEL_PIXEL_ROWS, True),
            ],
        ]

        result = []
        for adjacent_panels in panel_rows:
            row_offset = len(result)

            for panel in adjacent_panels:
                for row in range(len(panel)):
                    if len(result) <= row_offset + row:
                        result.append([])
                    result[row_offset + row] += panel[row]

        self.transformation_matrix = result
        self.transformation_matrix = sum(result, [])

        # display_grid(result)

    def display(self, frame):
        for i in range(len(frame)):
            self.pixels[self.transformation_matrix[i]] = frame[i]
        self.pixels.write()

if __name__ == "__main__":
    NeoPixelMatrix()