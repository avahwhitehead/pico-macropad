import board
import busio
import digitalio
import usb_hid

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

from adafruit_neokey.neokey1x4 import NeoKey1x4

from circuitpython_keyboard_layouts.keyboard_layout_win_uk import KeyboardLayout as KeyboardLayoutUk

import renders as renderers
from m5_key import M5ChainKey

from matrixDisplay import NeoPixelMatrix
from macropad import Macropad
from keys import EventRegister, KeyWrapper, NeoKey_1x4

import layer_definitions


# Turn on LED as power indication
ONBOARD_LED_PIN = digitalio.DigitalInOut(board.GP25)
ONBOARD_LED_PIN.switch_to_output(value=True)


# Set up neokey bus
# Objects are managed later to make them disconnection safe
i2c_bus = busio.I2C(scl=board.GP7, sda=board.GP6)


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
        renderers.Display_Rain(16, 16),
        renderers.Display_Smiley(),
        renderers.Display_Trans(),
        # renderers.Display_Diagnostic_Blinker(),
    ],
    [ 0.01, 0.07, 0.2, 0.5, 0.75, 1 ]
)


# Set up a keyboard device.
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUk(kbd)
consumer_control = ConsumerControl(usb_hid.devices)

# Initialise the macropad keys
macropad = Macropad(render_controller, kbd, layout, consumer_control)

layers = layer_definitions.define_layers()
macropad.set_layer(layers[0])


while True:
    # Update M5 Button States
    unit_button_1 = m5_key1_uart.query_state()
    macropad.m5_button1.update_state(unit_button_1)

    unit_button_2 = m5_key2_uart.query_state()
    macropad.m5_button2.update_state(unit_button_2)

    try:
        if macropad.neokey_board1.neokey is None:
            macropad.neokey_board1.neokey = NeoKey1x4(i2c_bus, addr=0x30)
            print(macropad.neokey_board1.name + " Reconnected")

        # Update Neokey Button States
        macropad.neokey_board1.update_states()
    except ValueError:
        print("Could not connect to Neokey")
    except OSError:
        print("Neokey Disconnected")
        macropad.neokey_board1.neokey = None

    try:
        if macropad.neokey_board2.neokey is None:
            macropad.neokey_board2.neokey = NeoKey1x4(i2c_bus, addr=0x31)
            print(macropad.neokey_board2.name + " Reconnected")

        # Update Neokey Button States
        macropad.neokey_board2.update_states()
    except ValueError:
        print("Could not connect to Neokey")
    except OSError:
        print("Neokey Disconnected")
        macropad.neokey_board2.neokey = None

    # Update display rendering if and when required
    render_controller.display_next_frame_if_required()
