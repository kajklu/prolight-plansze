import time
from Diode import Diode
from network import setup_network
import osc
import config
import json

def load_addresses():
    try:
        with open(config.ADDRESSES_FILE, 'r') as f:
            saved_groups = json.load(f)
            print(f"Wczytano zapisane adresy grupowe: {saved_groups}")
    except (OSError, ValueError):
        saved_groups = []
    return saved_groups

def register_address(address,saved_groups):
    if address not in saved_groups:
        saved_groups.append(address)
        try:
            with open(config.ADDRESSES_FILE, 'w') as f:
                json.dump(saved_groups, f)
            print(f"Zapisano nową grupę w pamięci Flash: {address}")
        except OSError as e:
            print("Błąd zapisu do pliku!", e)

def load_first_pin(group_address):
    try:
        if "-" in group_address:
            return int(group_address.split("-")[0])
        elif "," in group_address:
            elements = group_address.split(",")
            if "" in elements:
                elements.remove("")
            return int(elements[0])
    except ValueError:
        return None
    return None


def setup_diodes(uart,saved_groups):
    available_diodes = {}

    print("============= Inicializacja diod =============")
    for pin in config.PINS:
        diode = Diode(pin)
        print(f"PIN {pin}...")
        available_diodes[pin] = diode
        print("Wysyłanie danych o jasności diody")
        osc.send_osc(f"{config.MESSAGE_FILTER}{pin}/bri",float(diode.brightness),uart)
        if diode.mode == "blink":
            blink = True
        else:
            blink = False
        osc.send_osc(f"{config.MESSAGE_FILTER}{pin}/blink", blink,uart)
        print("Wysyłanie danych o mruganiu diody")

    print("==============================================")
    print()
    print("============= Inicjalizacja grup =============")






    for address in saved_groups:
        first_pin = load_first_pin(address)

        # Jeśli pin jest poprawny i znajduje się w słowniku dostępnych diod
        if first_pin is not None and first_pin in available_diodes:
            diode = available_diodes[first_pin]
            print(f"Wysyłanie danych dla grupy: {address}")

            osc.send_osc(f"{config.MESSAGE_FILTER}{address}/bri", float(diode.brightness), uart)
            blink = True if diode.mode == "blink" else False
            osc.send_osc(f"{config.MESSAGE_FILTER}{address}/blink", blink, uart)


    diode = available_diodes[config.PINS[0]]
    print(f"Wysyłanie danych dla grupy: all")

    osc.send_osc(f"{config.MESSAGE_FILTER}all/bri", float(diode.brightness), uart)
    blink = True if diode.mode == "blink" else False
    osc.send_osc(f"{config.MESSAGE_FILTER}all/blink", blink, uart)

    print("==============================================")
    print()
    return available_diodes


def run_socket(uart):
    message = osc.check_for_message(uart)
    if message:
        address = message[0]
        print(message)
        if address is None:
            return
        if address.startswith(config.MESSAGE_FILTER):
            address = address.split("/")
            if type(message[1]) is not (list or tuple) and type(message[1]) is not str:
                value = message[1]
            elif len(message[1]) > 0:
                value = message[1][0]
            else:
                return

            diodes_to_handle = []
            if address[2] == "all":
                diodes_to_handle = diodes.values()

            elif "-" in address[2]:
                register_address(address[2],saved_addresses)
                pin_range = address[2].split("-")
                pin_range[0] = int(pin_range[0])
                pin_range[1] = int(pin_range[1])

                if len(pin_range) != 2:
                    return

                pin_range = sorted(pin_range)
                pin_range[-1] += 1
                pin_number = pin_range[0]

                while not pin_number >= pin_range[-1]:
                    try:
                        diodes_to_handle.append(diodes[pin_number])
                        pin_number += 1
                    except KeyError:
                        pin_number += 1
                        pass

            elif "," in address[2]:
                register_address(address[2],saved_addresses)
                try:
                    pins = address[2].split(",").remove("")
                except ValueError:
                    pins = address[2].split(",")

                for pin_number in pins:
                    try:
                        diodes_to_handle.append(diodes[int(pin_number)])
                    except KeyError:
                        pass
                    except TypeError:
                        pass
                    except ValueError:
                        pass

            else:
                diode_number = int(address[2])
                try:
                    diodes_to_handle.append(diodes[diode_number])
                except KeyError:
                    pass



            if len(address) < 4:
                mode = "bri"
            else:
                mode = address[3]

            for diode in diodes_to_handle:
                if mode == "blink":
                    if value == 1:
                        diode.mode = "blink"
                    else:
                        diode.mode = "static"
                        diode.run()


                elif mode == "bri" or type(mode) == float:
                    diode.set_brightness(float(value))
                    diode.run()



def blink_diodes(diodes_dict):
    for diode in diodes_dict:
        diode_object = diodes_dict[diode]
        if diode_object.mode == "blink":
            diode_object.run()



if __name__ == "__main__":
    socket = setup_network(3)
    saved_addresses = load_addresses()

    diodes = setup_diodes(socket,saved_addresses)
    socket = setup_network(2)

    # socket = setup_network()
    last_blink = time.ticks_ms()

    while True:
        run_socket(socket)
        current_time = time.ticks_ms()
        if current_time - last_blink > config.BLINK_DELAY_MS:
            blink_diodes(diodes)
            last_blink = current_time

        time.sleep(config.SLEEP_TIME)