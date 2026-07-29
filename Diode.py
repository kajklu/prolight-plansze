import config
from machine import Pin, PWM
import random

class Diode:
    def __init__(self,pin):
        self.pin_number = pin
        self.pin = PWM(Pin(self.pin_number))
        self.pin.freq(1000)

        if config.DIODES_ON_BOOT == "on":
            self.duty_cycle = 65535
            self.brightness = 1
        else:
            self.duty_cycle = 0
            self.brightness = 0

        self.pin.duty_u16(self.duty_cycle)
        self.mode = config.DEFAULT_MODE

    def set_brightness(self,brightness):
        brightness = max(min(float(brightness),config.MAX_BRIGHTNESS),config.MIN_BRIGHTNESS)
        if brightness < 0.05:
            brightness = 0
        self.brightness = brightness

        brightness /= config.MAX_BRIGHTNESS
        duty_cycle = int(brightness * 65535)
        self.duty_cycle = duty_cycle

    def run(self):
        if self.mode == "blink":
            self.blink()
        else:
            self.static()

    def static(self):
        self.pin.duty_u16(self.duty_cycle)

    def blink(self):
        if self.brightness > 0:
            # 20% szans, że dioda na chwilę zgaśnie (symulacja ruchu sieciowego)
            if random.random() < config.BLINK_PROBABILITY:
                self.pin.duty_u16(0)
            else:
                self.pin.duty_u16(self.duty_cycle)
        else:
            self.pin.duty_u16(0)
