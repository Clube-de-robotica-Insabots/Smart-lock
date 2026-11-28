import logging
from machine import Pin
from time import sleep
from hardware.bolt import Bolt, BoltJammedError
RELOCK_DELAY_SECONDS = 5

class Lock:
    def __init__(self, relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin, inner_pin):
        self._bolt = Bolt(relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin)
        self._inner_pin = Pin(inner_pin, Pin.IN, Pin.PULL_UP)
        self.INNER_AUTHORIZED = self._inner_pin.value() == 0
    def unlock(self):
        self._bolt.open()

    def lock(self):
        self._bolt.close()

    def _relock_after_delay(self, delay):
        sleep(delay)
        self.lock()

    def try_unlock(self):
        if self.INNER_AUTHORIZED:
            self.unlock()