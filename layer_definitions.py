from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode


def define_layers():
	return [
		{
			"name": "Home",
			"m5":{
				"button1": {
					"label": "Brightness",
					"type": "macropad",
					"command": "BRIGHTNESS_UP",
				},
				"button2": {
					"label": "Animation",
					"type": "macropad",
					"command": "ANIMATION_NEXT",
				}
			},
			"neokey1": {
				"button1": {
					"label": "Task Manager",
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.SHIFT, Keycode.ESCAPE],
				},
				"button2": {
					"label": "Everything",
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.SHIFT, Keycode.E],
				},
				"button3": {
					"label": "Delete Line",
					"type": "keyboard",
					"text": [Keycode.SHIFT, Keycode.DELETE],
				},
				"button4": {
					"label": "Volume+",
					"type": "media",
					"command": ConsumerControlCode.VOLUME_INCREMENT,
				},
			},
			"neokey2": {
				"button1": {
					"label": "Terminal",
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.T],
				},
				"button2": {
					"label": "RDP Terminal",
					"type": "keyboard",
					"text": [Keycode.LEFT_CONTROL, Keycode.ALT, Keycode.SHIFT, Keycode.T],
				},
				"button3": {
					"label": "Play/Pause",
					"type": "media",
					"command": ConsumerControlCode.PLAY_PAUSE,
				},
				"button4": {
					"label": "Volume-",
					"type": "media",
					"command": ConsumerControlCode.VOLUME_DECREMENT,
				}
			},
		}
	]
