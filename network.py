import config
from ch9120 import CH9120
import time
from machine import Pin, UART


def correct_type(variable):
    if type(variable) == str:
        variable_list = variable.split(".")
        for i in range(len(variable_list)):
            variable_list[i] = int(variable_list[i])
        variable_tuple = tuple(variable_list)
        return variable_tuple
    else:
        return variable




def setup_network():
    print("============= Konfiguracja sieci =============")
    uart = UART(1, baudrate=9600, tx=Pin(20), rx=Pin(21))
    ch9120 = CH9120(uart)

    ch9120.enter_config()
    ch9120.set_mode(config.MODE)
    ch9120.set_localIP(correct_type(config.LOCAL_IP))
    ch9120.set_subnetMask(correct_type(config.SUBNET_MASK))
    ch9120.set_gateway(correct_type(config.GATEWAY))
    ch9120.set_localPort(correct_type(config.LOCAL_PORT))
    ch9120.set_targetIP(correct_type(config.TARGET_IP))
    ch9120.set_targetPort(config.TARGET_PORT)
    ch9120.set_baudRate(config.BAUD_RATE)
    ch9120.exit_config()

    # Opróżnienie bufora i podniesienie prędkości UART do roboczej
    uart.read(uart.any())
    time.sleep(0.5)
    uart = UART(1, baudrate=config.BAUD_RATE, tx=Pin(20), rx=Pin(21))
    print("Sieć gotowa!")
    print("==============================================")
    print()
    return uart