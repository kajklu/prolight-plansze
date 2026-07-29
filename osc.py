from machine import UART, Pin
import struct
import time  # NOWOŚĆ: Potrzebujemy tego do naprawienia problemów z odczytem UART
import config

BAUD_RATE = 115200
default_uart = UART(1, baudrate=BAUD_RATE, tx=Pin(20), rx=Pin(21))


def padding(string):
    byte_table = string.encode('utf-8')
    byte_table += b'\x00'
    while len(byte_table) % 4 != 0:
        byte_table += b'\x00'
    return byte_table


def build_osc_message(address, values):
    # Jeśli przekazano pojedynczą wartość, zamieniamy ją na listę,
    # aby można było wysyłać wiadomości z wieloma argumentami
    if not isinstance(values, list):
        values = [values]

    tags = ","
    data_payload = b""

    for val in values:
        if isinstance(val, bool):
            # Booleany w OSC (True/False) to tylko tagi T/F, bez payloadu w bajtach
            if val:
                tags += "T"
            else:
                tags += "F"

        elif isinstance(val, int):
            tags += "i"
            data_payload += struct.pack(">i", val)

        elif isinstance(val, float):
            tags += "f"
            data_payload += struct.pack(">f", val)

        elif isinstance(val, str):
            tags += "s"
            data_payload += padding(val)

    # Sklejamy wszystko: Adres + Tagi (z paddingiem) + Dane
    return padding(address) + padding(tags) + data_payload


def parse_osc(data):
    try:
        addr_end = data.find(b'\x00')
        if addr_end == -1: return None, []
        address = data[:addr_end].decode('utf-8')

        tags_start = data.find(b',',addr_end)
        if tags_start == -1: return address, []

        tags_end = data.find(b'\x00', tags_start)
        tags = data[tags_start + 1:tags_end].decode('utf-8')

        val_start = tags_end + 1
        while val_start % 4 != 0:
            val_start += 1

        values = []
        offset = val_start
        for tag in tags:
            # Obsługa liczb zmiennoprzecinkowych (float)
            if tag == 'f' and offset + 4 <= len(data):
                val = struct.unpack(">f", data[offset:offset + 4])[0]
                values.append(val)
                offset += 4

            # NOWOŚĆ: Obsługa tekstów (string) wysyłanych przez serwer na PC
            elif tag == 's':
                str_end = data.find(b'\x00', offset)
                if str_end != -1:
                    val = data[offset:str_end].decode('utf-8')
                    values.append(val)
                    # Przesunięcie offsetu do wielokrotności 4 (padding tekstu)
                    offset = str_end + 1
                    while offset % 4 != 0:
                        offset += 1
            elif tag == 'i' and offset + 4 <= len(data):
                val = struct.unpack(">i", data[offset:offset + 4])[0]
                values.append(val)
                offset += 4
            elif tag == 'T':
                values.append(1)
            elif tag == 'F':
                values.append(0)

        return address, values
    except Exception as e:
        print(e)
        return None, []


def send_osc(address, values, uart=default_uart):
    packet = build_osc_message(address, values)
    uart.write(packet)
    time.sleep(config.SLEEP_TIME_AFTER_SENDING_OSC)


def check_for_message(uart=default_uart):
    if uart.any() > 0:
        time.sleep(config.UART_SLEEP_TIME)
        data = uart.read(uart.any())
        return parse_osc(data)
    return None