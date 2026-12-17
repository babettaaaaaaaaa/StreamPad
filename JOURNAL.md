# StreamPad Build Journal

## Entry 1: Schematic Design & 2-Layer PCB Routing (~4 hours)
I completed the full electrical schematic and manual PCB routing for **StreamPad**, a 9-key macropad with a clickable rotary encoder and an I2C OLED display powered by a **Seeed Studio XIAO RP2040**.

### What I did:
- **Schematic & Matrix:** Wired the 9 mechanical switches (`SW1`–`SW9`) in a 3×3 matrix with `1N4148` diodes to prevent ghosting, plus a rotary encoder (`SW10`) and a 4-pin OLED header (`J1`).
- **PCB Layout:** Placed the XIAO RP2040 at the top-left with the USB-C port facing out, arranged the switches in a standard grid, and added four M2 mounting holes in the corners.
- **Manual Routing & DRC:** Routed all connections manually across `F.Cu` and `B.Cu` using vias, keeping the top layer under the XIAO clear of traces to prevent shorts. Fixed the `Edge.Cuts` outline layer during DRC and verified the final board in the 3D viewer.

---

## Entry 2: 3D Printable Enclosure, Gerbers & KMK Firmware (~2.5 hours)
Today I completed the mechanical enclosure, manufacturing files, and firmware for **StreamPad**, making the project ready for fabrication.

### What I did:
- **Gerber Verification & Quote:** Exported all Gerber and drill files from KiCad, bundled them into `gerbers.zip`, and verified the board layout and manufacturing cost on JLCPCB.
- **3D Case Design (SolidWorks):** Imported the PCB STEP model into SolidWorks, modeled a custom 10 mm tray-style enclosure with 2.5 mm walls using the Shell feature, and added a cutout for the XIAO RP2040 USB-C port.
- **KMK Firmware (`code.py`):** Wrote the CircuitPython/KMK firmware configured for the 3×3 key matrix (`COL1–3`, `ROW1–3`), rotary encoder volume/mute controls, and the I2C SSD1306 OLED display.
