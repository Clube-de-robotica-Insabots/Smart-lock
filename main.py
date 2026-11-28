import signal
import sys
from time import sleep
from lock import Lock

RELAY_A_PIN = 15  # GPIO22
RELAY_B_PIN = 13  # GPIO27
LIMIT_SWITCH_OPEN_PIN = 16  # GPIO23
LIMIT_SWITCH_CLOSE_PIN = 18  # GPIO24

def main():
    lock = Lock(RELAY_A_PIN, RELAY_B_PIN, LIMIT_SWITCH_OPEN_PIN, LIMIT_SWITCH_CLOSE_PIN, authenticator)

    try:
        while True:
            lock.try_unlock()
    finally:
        lock.cleanup()


if __name__ == "__main__":
    main()
