import logging
from machine import Pin
from time import sleep
from hardware.bolt import Bolt, BoltJammedError

RELOCK_DELAY_SECONDS = 5

class Lock:
    def __init__(self, relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin, inner_pin):
        self._bolt = Bolt(relay_a_pin, relay_b_pin, limit_switch_open_pin, limit_switch_close_pin)
        self._inner_pin = Pin(inner_pin, Pin.IN)

    def unlock(self):
        self._bolt.open()

    def lock(self):
        self._bolt.close()

    def _relock_after_delay(self, delay):
        sleep(delay)
        self.lock()

    def try_unlock(self):
        authorized_user = self._inner_pin
        if not authorized_user:
            return False
        else:
            logging.warning(f"Acesso concedido")
            try:
                self.unlock()
                self._relock_after_delay(RELOCK_DELAY_SECONDS)
            except BoltJammedError:
                # Sem isso o serviço cai e a fechadura fica parada até o systemd reiniciar.
                logging.error("A trava emperrou ou não chegou ao fim de curso a tempo")
                return False
            return True

    def cleanup(self):
        try:
            self._bolt.cleanup()
        finally:
            pass