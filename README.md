# StreamPad

**StreamPad** is a custom 9-key mechanical macropad with a clickable rotary encoder (`EC11`) and an I2C OLED display (`SSD1306`), powered by a **Seeed Studio XIAO RP2040** running **KMK Firmware**.

## Features
- **3×3 Mechanical Key Matrix:** 9 MX-compatible switches with `1N4148` anti-ghosting diodes.
- **Rotary Encoder (`EC11`):** Volume control and push-to-mute functionality.
- **0.91" I2C OLED Display (`SSD1306`):** Displays active status information.
- **Custom 2-Layer PCB:** Designed from scratch in KiCad with M2 mounting holes.
- **3D Printable Enclosure:** Custom 10 mm tray-mount case designed in SolidWorks with a USB-C port cutout.

## Repository Contents
- `StreamPad.kicad_sch` & `StreamPad.kicad_pcb` — KiCad schematic and PCB design files
- `gerbers.zip` — Production Gerber & drill files verified for JLCPCB
- `StreamPad.step` — 3D CAD model
- `code.py` — CircuitPython / KMK firmware configuration
- `BOM.csv` — Bill of Materials with component prices
- `JOURNAL.md` — Complete build log and design process

## Bill of Materials (BOM)

| Component | Qty | Est. Price (USD) | Notes |
| :--- | :---: | :---: | :--- |
| Custom 2-Layer PCB (5 pcs) | 1 | $4.50 | JLCPCB (`gerbers.zip` + shipping) |
| Seeed Studio XIAO RP2040 | 1 | $5.50 | Microcontroller |
| Mechanical Switches (MX style) | 9 | $3.50 | e.g., Gateron Red / Brown |
| 1u Keycaps | 9 | $3.00 | DSA / XDA profile |
| 1N4148 Diodes (THT) | 9 | $0.50 | Anti-ghosting matrix diodes |
| EC11 Rotary Encoder + Knob | 1 | $1.50 | 5-pin with push button |
| 0.91" I2C OLED Display (128×32) | 1 | $2.50 | SSD1306 4-pin module |
| M2 Screws & Standoffs | 4 | $1.00 | Case mounting hardware |
| **Total** | | **~$22.00** | |
