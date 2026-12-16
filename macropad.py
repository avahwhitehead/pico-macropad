from keys import KeyWrapper, NeoKey_1x4_Wrapper

class Macropad:
    m5_button1 = None
    m5_button2 = None

    neokey_board1 = None
    neokey_board2 = None

    current_layer = None

    _render_controller = None
    _keyboard = None
    _layout = None
    _consumer_control = None

    def __init__(self, render_controller, keyboard, layout, consumerControl):
        self._render_controller = render_controller
        self._keyboard = keyboard
        self._layout = layout
        self._consumer_control = consumerControl

        # M5 Chain Keys
        self.m5_button1 = KeyWrapper("M5_KEY_1")
        self.m5_button2 = KeyWrapper("M5_KEY_2")

        # M5 Chain Keys Events
        self.m5_button1.onKeyDown(self._run_macro_for_key, self.m5_button1)
        self.m5_button2.onKeyDown(self._run_macro_for_key, self.m5_button2)

        # Neokey Keys
        self.neokey_board1 = NeoKey_1x4_Wrapper("NEOKEY_BOARD_1", None)
        self.neokey_board2 = NeoKey_1x4_Wrapper("NEOKEY_BOARD_2", None)

        # Neokey Keys Events
        self.neokey_board1.key_a.onKeyDown(self._run_macro_for_key, self.neokey_board1.key_a)
        self.neokey_board1.key_b.onKeyDown(self._run_macro_for_key, self.neokey_board1.key_b)
        self.neokey_board1.key_c.onKeyDown(self._run_macro_for_key, self.neokey_board1.key_c)
        self.neokey_board1.key_d.onKeyDown(self._run_macro_for_key, self.neokey_board1.key_d)

        self.neokey_board2.key_a.onKeyDown(self._run_macro_for_key, self.neokey_board2.key_a)
        self.neokey_board2.key_b.onKeyDown(self._run_macro_for_key, self.neokey_board2.key_b)
        self.neokey_board2.key_c.onKeyDown(self._run_macro_for_key, self.neokey_board2.key_c)
        self.neokey_board2.key_d.onKeyDown(self._run_macro_for_key, self.neokey_board2.key_d)


    def set_layer(self, layer):
        self.current_layer = layer

    def _run_macro_for_key(self, key_wrapper):
        try:
            self._run_macro_for_key_no_error_check(key_wrapper)
        except Exception as e:
            print(e)
            pass

    def _run_macro_for_key_no_error_check(self, key_wrapper):
        if key_wrapper.name == 'M5_KEY_1':
            self._execute_macro(self.current_layer['m5']['button1'])
            return

        if key_wrapper.name == 'M5_KEY_2':
            self._execute_macro(self.current_layer['m5']['button2'])
            return

        if key_wrapper.name.startswith('NEOKEY_BOARD_1_'):
            if key_wrapper.name.endswith('A'):
                self._execute_macro(self.current_layer['neokey1']['button1'])
                return

            if key_wrapper.name.endswith('B'):
                self._execute_macro(self.current_layer['neokey1']['button2'])
                return

            if key_wrapper.name.endswith('C'):
                self._execute_macro(self.current_layer['neokey1']['button3'])
                return

            if key_wrapper.name.endswith('D'):
                self._execute_macro(self.current_layer['neokey1']['button4'])
                return

        if key_wrapper.name.startswith('NEOKEY_BOARD_2_'):
            if key_wrapper.name.endswith('A'):
                self._execute_macro(self.current_layer['neokey2']['button1'])
                return

            if key_wrapper.name.endswith('B'):
                self._execute_macro(self.current_layer['neokey2']['button2'])
                return

            if key_wrapper.name.endswith('C'):
                self._execute_macro(self.current_layer['neokey2']['button3'])
                return

            if key_wrapper.name.endswith('D'):
                self._execute_macro(self.current_layer['neokey2']['button4'])
                return


    def _execute_macro(self, macro):
        if macro.get('label', None):
            print(f"Running macro: \"{macro['label']}\"")

        if macro['type'] == 'macropad':
            command = macro['command']
            # print('MACROPAD:', command)
            if command == 'ANIMATION_NEXT':
                self._render_controller.next_renderer()
            elif command == 'BRIGHTNESS_UP':
                self._render_controller.next_brightness()

        elif macro['type'] == 'keyboard':
            text = macro['text']
            # print('KEYBOARD:', text)
            if isinstance(text, str):
                self._layout.write(text)
            elif isinstance(text, list):
                self._keyboard.send(*text)

        elif macro['type'] == 'media':
            command = macro['command']
            # print('MEDIA:', command)
            self._consumer_control.send(command)

