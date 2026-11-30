from machine import Pin
from time import sleep

class Magnetic:
    def __init__(self,pin_magnetic_sensor):
        self._magnetic = Pin(pin_magnetic_sensor, Pin.IN, Pin.PULL_UP)

    def door_is_open(self):
        return self._magnetic.value() == 0

    def debug(self):
        print(self._magnetic.value())
