# Visual Production’s marketing boards

The main purpose of those marketing boards is to show customer what they can experience while using Visual Production’s products. User goes through three boards - server room, backstage and theatre hall. In each there are devices that are expected to appear in such room. 

The project not only contains Visual Production products, but also custom made miniature spots or specifically programmed microcontrollers to enhance capabilities of said products.

![Boards](boards.png)

---

# Server Room Board

This room purpose is to show what most of the time is invisible. 

## PoE Switch

This one is the only device that is left unplugged. It shows that VP has a solution for providing PoE.

## RDM Relay

This device is responsible for powering lightbulb and motor on the backstage board.

### Connections

Phase cable is connected to NC input in the first relay. Output cable, from which the energy is provided, is connected to dot input in the first relay.

Motors are connected through relay 2 and 3. Output cable (the one that goes to motor) is connected to “dot” input in both relays. 5V power is supplied to both NO inputs and GND to NC inputs.

The device is powered with 12V power supply.

To ensure control over RDM Relay there is a connection between it and CueCore 3 via DMX.

## SPI Node

To control light strips and miniature spots on the theatre board SPI Node was used. 

### Connections

This device is supplied with 24V power and also connected via PoE cable.

Every “D” pin from every port is used to connect lights on the theatre board. One GND output was used to passthrough GND signal to ledstrips. Another GND pin was used to fuse (thanks to connections between power pins on all ports) RP2350 GND and 24 V Power Supply GND.

## RP2350

This device is responsible for most of the mess that happens on the backside of the board. Custom made program was created to simulate blinking diodes.

### Connections

Every GPIO PIN is programmed to simulate diodes blinking as in network switch. It is possible to change brightness and whether to blink of each GPIO PIN. To change behaviour use OSC command addressed to either broadcast address or RP2350 IP (default is `192.168.1.200`). The format of OSC message goes as follows:

```python
/rp2350/diode number/bri
/rp2350/diode number/blink
```

Change field `diode number` to desired GPIO number. `blink` command expects boolean arguments. `bri` command accepts values between 0-1 for arguments.

It is possible to group diodes in order to control multiple GPIO pins at once. In order to address group simply change field `diode number` to desired group id.  There are three ways of using group id.

1. `all` group allows to control all of the pins
2. GPIO PIN numbers splitted with commas. This way allows to control those GPIO PINS which are specifically listed in the address field.
3. GPIO PIN numbers splitted with dash. This is a way to control pins send in the command but also every pin in between those two numbers.

Every perfboard is connected to GND and respective GPIO PIN. In most of the perfboards there are two GND pins in order to passthrough GND signal to another perfboard.

The GND signal is also passed to RDM Relay NC pin (relay 2 and 3) and also to SPI Node GND Pin.

5V signal is connected to RDM Relay NO pins in relay 2 and 3. It is also connected to miniature spots as a power supply via connector placed on the backside of the Server Room Board.

As used microcontroller is not PoE capable there is a need to power it via USB-C.

## CueCore 3

This device is powered via PoE and there is a one DMX line connected in order to control RDM Relay. It is also possible to connect another DMX line thanks to the second hole drilled through the board behind CueCore 3.

## Connection Schematic

Image below shows a schematic of connections viewed from the back side of boards. Orange rectangles are quick couplings.

![polaczenia.png](connections.png)

# Backstage Board

This board has an lightbulb, powered by RDM Relay, KioscTouch 2 and a motor

# Theatre hall

There are currently two VP devices used on this board - B-Station2 and NetPanel. 

Three 24V Digital LED strips and two miniature spots provide light experience on this board. Every one of these devices is controlled by SPI Node.

Miniature spots were not originally designed to shine. In order to get light from those spots there was a WS2811 diode added and successfully connected to SPI Node.

# Installing software on RP2350

## MicroPython and Ethernet Support

- Press and hold the **BOOT** button on the RP2350.
- Connect the board to your computer - it should appear as a USB drive/external drive.
- Copy the `rp2350_eth_micropython.uf2` file to the board.

## Software Installation

- Install Thonny ([https://thonny.org](https://thonny.org/)).
- In the bottom-right corner of the window, click **Thonny's Python** → **Configure Interpreter**.
- In the interpreter selection window, choose **MicroPython (RP2040)**.
- Then confirm everything by clicking **OK**.
- Open **View** → **Files**.
- A file window will appear on the left side of the screen. The upper section shows your computer's files, and the lower section shows the board.
- In the upper section, navigate to the folder containing the source code.
- Select the Python (`.py`) files.
- Right-click the files and choose **Upload to /**.
- To edit the operating parameters, use the `config.py` file.

## Running

- Press **F5**, or close Thonny and restart the board.