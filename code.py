import board
import busio
import digitalio
import usb_hid

import time

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

from adafruit_neokey.neokey1x4 import NeoKey1x4

from circuitpython_keyboard_layouts.keyboard_layout_win_uk import KeyboardLayout as KeyboardLayoutUk

import renders as renderers
from m5_key import M5ChainKey

from matrixDisplay import NeoPixelMatrix
from macropad import Macropad

import layer_definitions

# Turn on LED as power indication
ONBOARD_LED_PIN = digitalio.DigitalInOut(board.GP25)
ONBOARD_LED_PIN.switch_to_output(value=True)

# Set Up M5 Chain Keys
uart_chain = busio.UART(
    tx=board.GP4,
    rx=board.GP5,
    baudrate=115200,
)
m5_key1_uart = M5ChainKey(uart_chain, 1)
m5_key2_uart = M5ChainKey(uart_chain, 2)

# Set up matrix display
pixelMatrix = NeoPixelMatrix(board.GP0)
render_controller = renderers.RenderController(
    pixelMatrix,
    [
        renderers.Display_Smiley(),
        renderers.Display_Rain(),
        renderers.Display_Christmas_Tree(),
        renderers.Display_Trans(),
        renderers.Display_Diagnostic_Blinker(),
    ],
    [ 0.01, 0.07, 0.15, 0.3, 0.5 ]
)

# Set up a keyboard device.
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUk(kbd)
consumer_control = ConsumerControl(usb_hid.devices)

# Initialise the macropad keys
macropad = Macropad(render_controller, kbd, layout, consumer_control)

layers = layer_definitions.define_layers()
macropad.set_layer(layers[0])

# Set up neokeys
i2c_bus = busio.I2C(scl=board.GP7, sda=board.GP6)
macropad.neokey_board1.set_neokey(NeoKey1x4(i2c_bus, addr=0x30))
macropad.neokey_board2.set_neokey(NeoKey1x4(i2c_bus, addr=0x31))

# loop_run_times = []

while True:
    # loop_start_time = time.monotonic()

    # Update M5 Button States
    unit_button_1 = m5_key1_uart.query_state()
    macropad.m5_button1.update_state(unit_button_1)

    unit_button_2 = m5_key2_uart.query_state()
    macropad.m5_button2.update_state(unit_button_2)

    # Update Neokey Button States
    macropad.neokey_board1.update_states()
    macropad.neokey_board2.update_states()

    # Update display rendering if and when required
    render_controller.display_next_frame_if_required()

    # loop_run_times = loop_run_times[:10] + [int(1000 * (time.monotonic() - loop_start_time))]
    # print("**Total Loop No Render**:", sum(loop_run_times) / len(loop_run_times))
