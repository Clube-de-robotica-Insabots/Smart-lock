from time import sleep_ms
from lock import Lock

RELAY_A_PIN = 16
RELAY_B_PIN = 17
LIMIT_SWITCH_OPEN_PIN = 21
LIMIT_SWITCH_CLOSE_PIN = 22
INNER_PIN = 23
MAGNETIC_PIN = 32

def main():
    lock = Lock(RELAY_A_PIN, RELAY_B_PIN, LIMIT_SWITCH_OPEN_PIN, LIMIT_SWITCH_CLOSE_PIN,INNER_PIN,MAGNETIC_PIN)
    while True:
        lock.try_unlock()
        sleep_ms(20)


if __name__ == "__main__":
    main()
