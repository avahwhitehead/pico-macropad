import random
import time

class Colours:
    OFF = (0, 0, 0)
    LIT = (53, 132, 228)
    LIT_BLUE = (53, 132, 228)
    LIT_PINK = (220, 138, 221)
    LIT_WHITE = (255, 255, 255)

    YELLOW = (255, 193, 7)
    ORANGE = (229, 173, 6)
    RED = (183, 28, 28)
    GREEN = (36, 100, 39)
    BROWN = (92, 64, 51)

    def scale(brightness):
        Colours.OFF = (0, 0, 0)
        Colours.LIT = (53 * brightness, 132 * brightness, 228 * brightness)
        Colours.LIT_BLUE = (53 * brightness, 132 * brightness, 228 * brightness)
        Colours.LIT_PINK = (220 * brightness, 138 * brightness, 221 * brightness)
        Colours.LIT_WHITE = (255 * brightness, 255 * brightness, 255 * brightness)


        Colours.YELLOW = (255 * brightness, 193 * brightness, 7 * brightness)
        Colours.ORANGE = (229 * brightness, 173 * brightness, 6 * brightness)
        Colours.RED = (183 * brightness, 28 * brightness, 28 * brightness)
        Colours.GREEN = (36 * brightness, 100 * brightness, 39 * brightness)
        Colours.BROWN = (92 * brightness, 64 * brightness, 51 * brightness)

class Renderer():
    _dirty = False

    maximum_brightness = 1

    def mark_dirty(self):
        self._dirty = True

    def flatten(self, lst):
        return sum(lst, [])

    def clear(self):
        pass


class Display_Trans(Renderer):
    flag = None

    def __init__(self):
        self.maximum_brightness = 0.5
        pass

    def build_flag(self):
        self.flag = self.flatten([
            [Colours.LIT_BLUE] * 16,
            [Colours.LIT_BLUE] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_WHITE] * 16,
            [Colours.LIT_WHITE] * 16,
            [Colours.LIT_WHITE] * 16,
            [Colours.LIT_WHITE] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_PINK] * 16,
            [Colours.LIT_BLUE] * 16,
            [Colours.LIT_BLUE] * 16,
        ])

    def next_frame(self):
        if self.flag is None or self._dirty:
            self.build_flag()
            self._dirty = False

        return [self.flag, 10_000]


class Display_Smiley(Renderer):
    open_eyes_layout = [
        "0000000000000000",
        "0000000000000000",
        "0001100000011000",
        "0001100000011000",
        "0110011001100110",
        "0110011001100110",
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
        "0011000000001100",
        "0011000000001100",
        "0000111111110000",
        "0000111111110000",
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
    ]

    closed_eyes_layout = [
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
        "0111111001111110",
        "0111111001111110",
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
        "0011000000001100",
        "0011000000001100",
        "0000111111110000",
        "0000111111110000",
        "0000000000000000",
        "0000000000000000",
        "0000000000000000",
    ]

    last_state = 'open'

    def build_displays(self):
        open_matrix = [[Colours.LIT if col == "1" else Colours.OFF for col in row] for row in self.open_eyes_layout]
        closed_matrix = [[Colours.LIT if col == "1" else Colours.OFF for col in row] for row in self.closed_eyes_layout]

        self.open_eyes = self.flatten(open_matrix)
        self.closed_eyes = self.flatten(closed_matrix)

    def __init__(self):
        self._dirty = True

    def next_frame(self):
        if self._dirty:
            self.build_displays()
            self._dirty = False

        if self.last_state == 'open':
            self.last_state = 'closed'
            return [self.closed_eyes, 160]

        self.last_state = 'open'
        return [self.open_eyes, random.randrange(4000, 10_000)]


class Display_Rain(Renderer):
    rain_rows = None

    def __init__(self):
        self.num_rows = 16
        self.num_cols = 16

        self.clear()

    def next_frame(self):
        self.rain_rows = [ [Colours.OFF] * self.num_cols ] + self.rain_rows[:-1]

        if self._dirty:
            for row in range(len(self.rain_rows)):
                for col in range(len(self.rain_rows[row])):
                    if self.rain_rows[row][col] == Colours.OFF:
                        continue
                    self.rain_rows[row][col] = Colours.LIT
            self._dirty = False


        # Add random drops to the head row
        new_head = self.rain_rows[0]
        for col in range(self.num_cols):
            if random.random() < 0.13:
                new_head[col] = Colours.LIT

        frame = self.flatten(self.rain_rows)

        return [frame, 150]

    def clear(self):
        self.rain_rows = [ [Colours.OFF] * self.num_cols ] * self.num_rows


class Display_Christmas_Tree(Renderer):
    tree = None

    def __init__(self):
        self.maximum_brightness = 0.5
        pass

    def build_tree(self):
        tree = self.flatten([
            [' ', ' ', ' ', ' ', ' ', ' ', 'Y', ' ', ' ', 'Y', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', 'Y', 'Y', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', 'Y', 'G', 'G', 'Y', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', 'O', 'O', 'O', 'G', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', 'G', 'R', 'O', 'O', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', 'G', 'G', 'G', 'G', 'G', 'G', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', 'O', 'O', 'G', 'G', 'G', 'G', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', 'G', 'R', 'O', 'O', 'O', 'R', 'G', 'G', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', 'G', 'G', 'G', 'R', 'O', 'O', 'O', 'O', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', 'O', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', ' ', ' ', ' '],
            [' ', ' ', ' ', 'O', 'O', 'O', 'O', 'G', 'G', 'G', 'G', 'G', 'G', ' ', ' ', ' '],
            [' ', ' ', 'G', 'G', 'R', 'G', 'O', 'O', 'O', 'O', 'R', 'G', 'G', 'G', ' ', ' '],
            [' ', ' ', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'O', 'O', 'O', 'O', 'O', ' ', ' '],
            [' ', 'G', 'G', 'G', 'G', 'G', 'G', 'R', 'G', 'G', 'G', 'G', 'R', 'G', 'G', ' '],
            [' ', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', 'B', 'B', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
        ])

        for i in range(len(tree)):
            tree[i] = {
                ' ': Colours.OFF,
                'Y': Colours.YELLOW,
                'O': Colours.ORANGE,
                'R': Colours.RED,
                'G': Colours.GREEN,
                'B': Colours.BROWN,
            }[tree[i]]

        self.tree = tree

    def next_frame(self):
        if self.tree is None or self._dirty:
            self.build_tree()
            self._dirty = False

        return [self.tree, 10_000]



class Display_Diagnostic_Blinker(Renderer):
    def __init__(self):
        self.row_size = 16
        self.col_size = 16

        self.current_index = 0
        self.old_index = 0

        self.display_grid = [Colours.OFF for _ in range(self.row_size * self.col_size)]

    def next_frame(self):
        self.display_grid[self.old_index] = Colours.OFF
        self.display_grid[self.current_index] = Colours.LIT

        self.old_index = self.current_index
        self.current_index = (self.current_index + 1) % (self.row_size * self.col_size)

        return [self.display_grid, 0]


class RenderController:
    renderer_index = None
    renderers = None

    brightness_index = None
    brightness_steps = None

    pixel_matrix = None

    require_redraw = False
    next_frame_time = 0

    def __init__(self, pixel_matrix, renderers, brightness_steps):
        self.pixel_matrix = pixel_matrix

        self.renderers = renderers
        self.renderer_index = 0

        self.brightness_steps = brightness_steps
        self.brightness_index = 1

        Colours.scale(self.brightness_steps[self.brightness_index])


    def next_brightness(self):
        self.brightness_index = (self.brightness_index + 1) % len(self.brightness_steps)
        new_brightness = self.brightness_steps[self.brightness_index]

        renderer = self.renderers[self.renderer_index]
        if new_brightness > renderer.maximum_brightness:
            self.brightness_index = 0
            new_brightness = self.brightness_steps[self.brightness_index]

        Colours.scale(new_brightness)

        self.require_redraw = True
        renderer.mark_dirty()


    def next_renderer(self):
        self.renderers[self.renderer_index].clear()
        self.renderer_index = (self.renderer_index + 1) % len(self.renderers)

        self.require_redraw = True
        self.renderers[self.renderer_index].mark_dirty()


    def next_frame(self):
        renderer = self.renderers[self.renderer_index]
        brightness = self.brightness_steps[self.brightness_index]

        current_frame, frame_delay = renderer.next_frame()

        return (current_frame, frame_delay)


    def display_next_frame_if_required(self):
        current_time = time.monotonic() * 1000.
        if not (self.require_redraw or current_time >= self.next_frame_time):
            return

        self.require_redraw = False

        current_frame, frame_delay = self.next_frame()

        self.pixel_matrix.display(current_frame)
        self.next_frame_time = current_time + frame_delay



