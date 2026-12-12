import time

import board
import busio
import digitalio
import usb_hid

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_neokey.neokey1x4 import NeoKey1x4

from circuitpython_keyboard_layouts.keyboard_layout_win_uk import KeyboardLayout as KeyboardLayoutUk

import renders as renderers
from m5_key import M5ChainKey

from matrixDisplay import NeoPixelMatrix
from keys import EventRegister, KeyWrapper, NeoKey_1x4


# Turn on LED as power indication
ONBOARD_LED_PIN = digitalio.DigitalInOut(board.GP25)
ONBOARD_LED_PIN.switch_to_output(value=True)


# Set up a keyboard device.
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUk(kbd)


# Set Up M5 Chain Keys
chain = busio.UART(
    tx=board.GP4,
    rx=board.GP5,
    baudrate=115200,
)

# Set up neokey bus
# Object is managed later to make it disconnection safe
i2c_bus = busio.I2C(scl=board.GP7, sda=board.GP6)
neokey = None
neokey_b = None


# Set up matrix display
pixelMatrix = NeoPixelMatrix(board.GP0)
render_controller = renderers.RenderController(
    pixelMatrix,
    [
        renderers.Display_Rain(16, 16),
        renderers.Display_Smiley(),
        renderers.Display_Trans(),
        # renderers.Display_Diagnostic_Blinker(),
    ],
    [ 0.01, 0.07, 0.2, 0.5, 0.75, 1 ]
)

def on_button_1():
    global render_controller, require_redraw
    render_controller.next_renderer()
    require_redraw = True

def on_button_2():
    global render_controller, require_redraw
    render_controller.next_brightness()
    require_redraw = True


# M5 keys
m5_key1 = KeyWrapper("M5_KEY_1")
m5_key1.event_onKeyDown.register(on_button_1)

m5_key2 = KeyWrapper("M5_KEY_2")
m5_key2.event_onKeyDown.register(on_button_2)

m5_key1_uart = M5ChainKey(chain, 1)
m5_key2_uart = M5ChainKey(chain, 2)

# Neokey Keys
board_a = NeoKey_1x4("NEOKEY_BOARD_A", None)
board_b = NeoKey_1x4("NEOKEY_BOARD_B", None)

def send_key(key):
    layout.write(key)

board_a.key_a.event_onKeyDown.register(send_key, 'a')
board_a.key_b.event_onKeyDown.register(send_key, 'b')
board_a.key_c.event_onKeyDown.register(send_key, 'c')
board_a.key_d.event_onKeyDown.register(send_key, 'd')

board_b.key_a.event_onKeyDown.register(send_key, 'w')
board_b.key_b.event_onKeyDown.register(send_key, 'x')
board_b.key_c.event_onKeyDown.register(send_key, 'y')
board_b.key_d.event_onKeyDown.register(send_key, 'z')

while True:
    # Update M5 Button States
    unit_button_1 = m5_key1_uart.query_state()
    m5_key1.update_state(unit_button_1)

    unit_button_2 = m5_key2_uart.query_state()
    m5_key2.update_state(unit_button_2)

    try:
        if board_a.neokey is None:
            board_a.neokey = NeoKey1x4(i2c_bus, addr=0x30)
            print(board_a.name + " Reconnected")

        # Update Neokey Button States
        board_a.update_states()
    except ValueError:
        print("Could not connect to Neokey")
    except OSError:
        print("Neokey Disconnected")
        board_a.neokey = None

    try:
        if board_b.neokey is None:
            board_b.neokey = NeoKey1x4(i2c_bus, addr=0x31)
            print(board_b.name + " Reconnected")

        # Update Neokey Button States
        board_b.update_states()
    except ValueError:
        print("Could not connect to Neokey")
    except OSError:
        print("Neokey Disconnected")
        board_b.neokey = None

    # Update display rendering if and when required
    render_controller.display_next_frame_if_required()
