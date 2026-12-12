class EventRegister:
    def __init__(self):
        self._funcs = []

    def trigger(self):
        for [func, args, kwargs] in self._funcs:
            func(*args, **kwargs)

    def register(self, func, *args, **kwargs):
        self._funcs.append([func, args, kwargs])


class KeyWrapper:
    _currentState = None
    name = None

    event_onKeyDown = None
    event_onKeyUp = None

    def __init__(self, name):
        self.name = name
        self._currentState = False
        self.event_onKeyDown = EventRegister()
        self.event_onKeyUp = EventRegister()

    def update_state(self, isPressed):
        if self._currentState == isPressed:
            return

        self._currentState = isPressed

        if isPressed:
            self.emit_serial_event()
            self.event_onKeyDown.trigger()
        else:
            self.event_onKeyUp.trigger()

    def emit_serial_event(self):
        print("EVENT__KEY_DOWN: " + self.name)


class NeoKey_1x4:
    key_a = None
    key_b = None
    key_c = None
    key_d = None

    key_a_color = 0xFF0000
    key_b_color = 0xFFFF00
    key_c_color = 0x00FF00
    key_d_color = 0x00FFFF

    neokey = None

    def __init__(self, name, neokey):
        self.name = name

        self.neokey = None

        self.key_a = KeyWrapper(name + "_A")
        self.key_b = KeyWrapper(name + "_B")
        self.key_c = KeyWrapper(name + "_C")
        self.key_d = KeyWrapper(name + "_D")

        self.key_a.event_onKeyDown.register(self.set_color, 0, self.key_a_color)
        self.key_b.event_onKeyDown.register(self.set_color, 1, self.key_b_color)
        self.key_c.event_onKeyDown.register(self.set_color, 2, self.key_c_color)
        self.key_d.event_onKeyDown.register(self.set_color, 3, self.key_d_color)

        self.key_a.event_onKeyUp.register(self.set_color, 0, 0x000000)
        self.key_b.event_onKeyUp.register(self.set_color, 1, 0x000000)
        self.key_c.event_onKeyUp.register(self.set_color, 2, 0x000000)
        self.key_d.event_onKeyUp.register(self.set_color, 3, 0x000000)

    def set_color(self, index, color):
        self.neokey.pixels[index] = color


    def update_states(self):
        if self.neokey is None:
            return

        self.key_a.update_state(self.neokey[0])
        self.key_b.update_state(self.neokey[1])
        self.key_c.update_state(self.neokey[2])
        self.key_d.update_state(self.neokey[3])
