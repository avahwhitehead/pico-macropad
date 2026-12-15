from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode


def define_layers():
	return [
		{
			"name": "Home",
			"m5":{
				"button1": {
					"type": "macropad",
					"command": "BRIGHTNESS_UP",
				},
				"button2": {
					"type": "macropad",
					"command": "ANIMATION_NEXT",
				}
			},
			"neokey1": {
				"button1": {
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.SHIFT, Keycode.ESCAPE],
				},
				"button2": {
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.SHIFT, Keycode.E],
				},
				"button3": {
					"type": "keyboard",
					"text": [Keycode.SHIFT, Keycode.DELETE],
				},
				"button4": {
					"type": "media",
					"command": ConsumerControlCode.VOLUME_INCREMENT,
				},
			},
			"neokey2": {
				"button1": {
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.T],
				},
				"button2": {
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.SHIFT, Keycode.T],
				},
				"button3": {
					"type": "media",
					"command": ConsumerControlCode.PLAY_PAUSE,
				},
				"button4": {
					"type": "media",
					"command": ConsumerControlCode.VOLUME_DECREMENT,
				}
			},
		}
	]
