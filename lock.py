from machine import Pin
from time import sleep
from hardware.bolt import Bolt, BoltJammedError
from hardware.magnetic import Magnetic
RELOCK_DELAY_SECONDS = 5

class Lock:
    def __init__(self, relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin, inner_pin, magnetic_pin):
        self._bolt = Bolt(relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin)
        self._inner_pin = Pin(inner_pin, Pin.IN, Pin.PULL_UP)
        self._magnetic = Magnetic(magnetic_pin)
        self.__inner_authorized = False
    def unlock(self):
        self._bolt.open()

    def lock(self):
        self._bolt.close()

    def _relock_after_delay(self, delay):
        t = 0
        while not self._magnetic.door_is_open() and t < delay * 10:
            sleep(0.1)
            t += 1
        while self._magnetic.door_is_open():
            sleep(0.1)
        sleep(2)
        self.lock()

    def try_unlock(self):
        self.__inner_authorized = self._inner_pin.value() == 0
        self._magnetic.debug()
        if self.__inner_authorized:
            try:
                self.unlock()
                self._relock_after_delay(RELOCK_DELAY_SECONDS)
                return True
            except BoltJammedError as error:
                print(f"Erro na trava: {error}")
                return False