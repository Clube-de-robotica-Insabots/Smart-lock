from time import sleep_ms
from lock import Lock

RELAY_A_PIN = 4  # GPIO22
RELAY_B_PIN = 5  # GPIO27
LIMIT_SWITCH_OPEN_PIN = 6  # GPIO23
LIMIT_SWITCH_CLOSE_PIN = 7  # GPIO24
INNER_PIN = 2

def main():
    lock = Lock(RELAY_A_PIN, RELAY_B_PIN, LIMIT_SWITCH_OPEN_PIN, LIMIT_SWITCH_CLOSE_PIN,INNER_PIN)
    while True:
            lock.try_unlock()
            sleep_ms(20)


if __name__ == "__main__":
    main()
