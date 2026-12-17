import board
import busio
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.display import Display, TextEntry
from kmk.extensions.display.ssd1306 import SSD1306

keyboard = KMKKeyboard()

# 1. Podpora multimediálnych klávesov (hlasitosť, prehrávanie)
keyboard.modules.append(MediaKeys())

# 2. Nastavenie 3x3 matice podľa tvojej schémy na XIAO RP2040
keyboard.col_pins = (board.D0, board.D1, board.D2)   # COL1, COL2, COL3
keyboard.row_pins = (board.D3, board.D6, board.D7)   # ROW1, ROW2, ROW3
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# 3. Nastavenie otočného kolieska (Rotary Encoder)
encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)
encoder_handler.pins = (
    (board.D8, board.D9, board.D10, False),  # ENC_A, ENC_B, ENC_SW
)

# 4. Nastavenie I2C OLED displeja (SSD1306 128x32)
i2c_bus = busio.I2C(board.SCL, board.SDA)
driver = SSD1306(i2c=i2c_bus, device_address=0x3C)
display = Display(
    display=driver,
    entries=[
        TextEntry(text="StreamPad", x=0, y=0),
        TextEntry(text="Ready!", x=0, y=16),
    ],
    width=128,
    height=32,
)
keyboard.extensions.append(display)

# 5. Rozloženie 9 klávesov (môžeš si ich ľubovoľne zmeniť)
keyboard.keymap = [
    [
        KC.MPRV,            KC.MPLY,            KC.MNXT,            # Horný rad: Predošlá, Play/Pause, Ďalšia
        KC.LCTL(KC.C),      KC.LCTL(KC.V),      KC.LCTL(KC.Z),      # Stredný rad: Kopírovať, Vložiť, Späť
        KC.F13,             KC.F14,             KC.F15,             # Spodný rad: Makro klávesy (OBS / Discord)
    ]
]

# 6. Otočné koliesko: doľava = tichšie, doprava = hlasnejšie, stlačenie = stlmiť (Mute)
encoder_handler.map = [
    ((KC.VOLD, KC.VOLU, KC.MUTE),),
]

if __name__ == '__main__':
    keyboard.go()
