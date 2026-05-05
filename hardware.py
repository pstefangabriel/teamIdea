import lgpio
import time

CHIP_ID  = 0
PIN_GPIO = 17

try:
    chip = lgpio.gpiochip_open(CHIP_ID)
    lgpio.gpio_claim_output(chip, PIN_GPIO)
    print("GPIO initializat cu succes.")
except Exception as e:
    print(f"Eroare initializare GPIO: {e}")
    chip = None


DOT_TIME       = 0.15 # durata unui punct  (·)
DASH_TIME      = DOT_TIME * 3 # durata unei linie (–)
SYMBOL_PAUSE   = DOT_TIME # pauza intre simboluri din aceeasi litera
LETTER_PAUSE   = DOT_TIME * 3 # pauza intre litere
WORD_PAUSE     = DOT_TIME * 7 # pauza intre cuvinte


MORSE_CODE = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',

    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..',  '9': '----.',

    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.',  '(': '-.--.',  ')': '-.--.-',
    '&': '.-...',  ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.',  '-': '-....-', '_': '..--.-', '"': '.-..-.',
    '$': '...-..-','@': '.--.-.',
}


def led_on():
    if chip is not None:
        lgpio.gpio_write(chip, PIN_GPIO, 1)

def led_off():
    if chip is not None:
        lgpio.gpio_write(chip, PIN_GPIO, 0)

def cleanup():
    if chip is not None:
        try:
            lgpio.gpio_write(chip, PIN_GPIO, 0)
            lgpio.gpiochip_close(chip)
        except Exception:
            pass


def blink_dot():
    """Clipire scurta - punct (·)"""
    led_on()
    time.sleep(DOT_TIME)
    led_off()

def blink_dash():
    """Clipire lunga - linie (–)"""
    led_on()
    time.sleep(DASH_TIME)
    led_off()

def transmit_letter(letter: str):
    """Trimite o litera in Morse prin LED."""
    letter = letter.upper()
    if letter not in MORSE_CODE:
        return  # ignora caracterele necunoscute

    code = MORSE_CODE[letter]
    print(f"  {letter} -> {code}", end="  ", flush=True)

    for i, symbol in enumerate(code):
        if symbol == '.':
            blink_dot()
        elif symbol == '-':
            blink_dash()

        # pauza intre simboluri (nu dupa ultimul)
        if i < len(code) - 1:
            time.sleep(SYMBOL_PAUSE)

def transmit_text(text: str):
    """Transmite un sir de caractere in Morse prin LED."""
    words = text.strip().split()

    for w_idx, word in enumerate(words):
        print(f"\nCuvant: '{word}'")

        for l_idx, letter in enumerate(word):
            transmit_letter(letter)

            # pauza intre litere (nu dupa ultima litera din cuvant)
            if l_idx < len(word) - 1:
                time.sleep(LETTER_PAUSE)

        # pauza intre cuvinte (nu dupa ultimul cuvant)
        if w_idx < len(words) - 1:
            print()
            time.sleep(WORD_PAUSE)

    print()  # linie noua la final


def main():
    print("=" * 45)
    print("  Morse Code LED Transmitter - Raspberry Pi 5")
    print("=" * 45)
    print(f"  DOT  = {DOT_TIME:.2f}s  |  DASH = {DASH_TIME:.2f}s")
    print(f"  Pauza litera = {LETTER_PAUSE:.2f}s  |  Pauza cuvant = {WORD_PAUSE:.2f}s")
    print("  Scrie 'exit' sau apasa Ctrl+C pentru a iesi.\n")

    try:
        while True:
            text = input("Introdu text: ").strip()

            if not text:
                print("  (text gol, incearca din nou)\n")
                continue

            if text.lower() == 'exit':
                break

            print(f"\nTransmit: '{text}'")
            transmit_text(text)
            print("Transmisie completa!\n")

    except KeyboardInterrupt:
        print("\n")

    finally:
        cleanup()
        print("GPIO eliberat. La revedere!")

if __name__ == "__main__":
    main()
