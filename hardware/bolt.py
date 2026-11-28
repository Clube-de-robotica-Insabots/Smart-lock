from time import sleep_ms, ticks_ms, ticks_diff
from machine import Pin
class BoltJammedError(Exception):
    pass

RELAY_ON = 1
RELAY_OFF = 0
# Os fins de curso estão ligados no NC: apertado abre o contato e o pull-up leva o pino para HIGH.
# Se um fio soltar, o pino também fica HIGH e o motor para (falha segura).
SWITCH_PRESSED = 1
TIMEOUT_SECONDS = 5
POLL_INTERVAL_SECONDS = 0.01

class Bolt:
    def __init__(self, relay_a, relay_b, limit_switch_open, limit_switch_close):
        self._relay_a_pin = Pin(relay_a, Pin.OUT, value=RELAY_OFF)
        self._relay_b_pin = Pin(relay_b, Pin.OUT, value=RELAY_OFF)
        self._limit_switch_open = Pin(limit_switch_open, Pin.IN, Pin.PULL_UP)
        self._limit_switch_close = Pin(limit_switch_close, Pin.IN, Pin.PULL_UP)

    def is_open(self):
        return self._limit_switch_open.value() == SWITCH_PRESSED

    def is_closed(self):
        return self._limit_switch_close.value() == SWITCH_PRESSED

    def __go_forward(self):
        self._relay_a_pin.value(RELAY_ON)
        self._relay_b_pin.value(RELAY_OFF)

    def __go_backward(self):
        self._relay_a_pin.value(RELAY_OFF)
        self._relay_b_pin.value(RELAY_ON)

    def __stop(self):
        self._relay_a_pin.value(RELAY_OFF)
        self._relay_b_pin.value(RELAY_OFF)

    def __wait_until(self, reached_target):
        start = ticks_ms()
        timeout_ms = TIMEOUT_SECONDS * 1000
        while not reached_target() and ticks_diff(ticks_ms(), start) < timeout_ms:
            sleep_ms(10)

    def __move(self,action, reached_target):
        if reached_target():
            return
        try:
            action()
            self.__wait_until(reached_target)
        finally:
            self.__stop()

        if not reached_target():
            raise BoltJammedError("The Bolt is jammed!")

    def open(self):
        self.__move(self.__go_backward, self.is_open)

    def close(self):
        self.__move(self.__go_forward, self.is_closed)

