MODE = 3  # tryb pracy UART
GATEWAY = "192.168.1.1"  # Adres Twojego routera
LOCAL_IP = "192.168.1.200"  # Adres IP tej płytki
SUBNET_MASK = "255.255.255.0" # maska sieci
TARGET_IP = "192.168.1.255"  # Adres IP celu

LOCAL_PORT = 8000  # Port, na którym płytka NASŁUCHUJE wiadomości
TARGET_PORT = 8000  # Port komputera, na który płytka WYSYŁA wiadomości
BAUD_RATE = 115200 # Prędkość przetwarzania symboli UART

PINS = [0,1,2,3,4,5,6,7,8,9,22,26,27,28] # Piny płytki z wpiętymi diodami

MESSAGE_FILTER = "/rp2350/" # Adres wiadomości, które płytka obsługuje

MAX_BRIGHTNESS = 1 # Maksymalna odbiarana jasność
MIN_BRIGHTNESS = 0 # Minimalna odbierana jasność

BLINK_PROBABILITY = 0.2 # Prawdopodobieństwo mrugnięcia
BLINK_DELAY_MS = 50 # Opóźnienie mrugnięć

DIODES_ON_BOOT = "on" # "on"/"off"
DEFAULT_MODE = "blink" # "blink"/"static

SLEEP_TIME = 0.001 # [s] czas spania miedzy kolejnymi iteracjami pętli - odciąża procesor
SLEEP_TIME_AFTER_SENDING_OSC = 0.05 # opóźnienie między wysyłkami osc, aby kiosc zdążył odebrać
MAX_MESSAGE_LENGTH = 100 # maksymalna długość wiadomości, aby utworzyć odpowiednie opóźnienie uart
UART_SLEEP_TIME = 1 / (BAUD_RATE/10)*MAX_MESSAGE_LENGTH # opóźnienie uart

ADDRESSES_FILE = "addresses.json" # plik z adresami grup
