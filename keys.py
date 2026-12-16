import time

class KeyWrapper:
    _currentState = None
    name = None

    event_onKeyDown = None
    event_onKeyUp = None

    def __init__(self, name):
        self.name = name
        self._currentState = False
        self.event_onKeyDown = []
        self.event_onKeyUp = []

    def update_state(self, isPressed):
        if self._currentState == isPressed:
            return

        self._currentState = isPressed

        if isPressed:
            self.emit_serial_event()
            for e in self.event_onKeyDown:
                e[0](*e[1:])
        else:
            for e in self.event_onKeyUp:
                e[0](*e[1:])

    def emit_serial_event(self):
        print("EVENT__KEY_DOWN: " + self.name)

    def onKeyDown(self, *args):
        self.event_onKeyDown.append(args)

    def onKeyUp(self, *args):
        self.event_onKeyUp.append(args)


class NeoKey_1x4_Wrapper:
    key_a = None
    key_b = None
    key_c = None
    key_d = None

    key_a_active_colour = 0xFF0000
    key_b_active_colour = 0xFFFF00
    key_c_active_colour = 0x00FF00
    key_d_active_colour = 0x00FFFF

    key_a_idle_colour = 0x110000
    key_b_idle_colour = 0x111100
    key_c_idle_colour = 0x001100
    key_d_idle_colour = 0x001111

    neokey = None

    def __init__(self, name, neokey):
        self.name = name

        self.neokey = None

        self.key_a = KeyWrapper(name + "_A")
        self.key_b = KeyWrapper(name + "_B")
        self.key_c = KeyWrapper(name + "_C")
        self.key_d = KeyWrapper(name + "_D")

        self.key_a.onKeyDown(self.set_colour, 0, self.key_a_active_colour)
        self.key_b.onKeyDown(self.set_colour, 1, self.key_b_active_colour)
        self.key_c.onKeyDown(self.set_colour, 2, self.key_c_active_colour)
        self.key_d.onKeyDown(self.set_colour, 3, self.key_d_active_colour)

        self.key_a.onKeyUp(self.set_colour, 0, self.key_a_idle_colour)
        self.key_b.onKeyUp(self.set_colour, 1, self.key_b_idle_colour)
        self.key_c.onKeyUp(self.set_colour, 2, self.key_c_idle_colour)
        self.key_d.onKeyUp(self.set_colour, 3, self.key_d_idle_colour)

    def set_neokey(self, neokey):
        self.neokey = neokey
        self.set_colour(0, self.key_a_idle_colour)
        self.set_colour(1, self.key_b_idle_colour)
        self.set_colour(2, self.key_c_idle_colour)
        self.set_colour(3, self.key_d_idle_colour)


    def set_colour(self, index, colour):
        print('Set key', index, 'colour', hex(colour))
        self.neokey.pixels[index] = colour


    def set_colour_off(self, index):
        self.neokey.pixels[index] = 0x000000


    def update_states(self):
        if self.neokey is None:
            return

        self.key_a.update_state(self.neokey[0])
        self.key_b.update_state(self.neokey[1])
        self.key_c.update_state(self.neokey[2])
        self.key_d.update_state(self.neokey[3])
