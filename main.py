import time
import keyboard
import pyperclip
import uuid

EN = "qwertyuiop[]asdfghjkl;'zxcvbnm,./"
UA = "йцукенгшщзхїфівапролджєячсмитьбю."

EN_ALL = EN + EN.upper()
UA_ALL = UA + UA.upper()

MAP_EN_UA = {e: u for e, u in zip(EN_ALL, UA_ALL)}
MAP_UA_EN = {u: e for e, u in zip(EN_ALL, UA_ALL)}

COMBINING_ACUTE = "\u0301"

def convert_ua_en(text: str) -> str:
    def score(mp: dict) -> int:
        conv = "".join(mp.get(ch, ch) for ch in text)
        return sum(1 for a, b in zip(text, conv) if a != b)
    mp = MAP_EN_UA if score(MAP_EN_UA) >= score(MAP_UA_EN) else MAP_UA_EN
    return "".join(mp.get(ch, ch) for ch in text)

def get_selected_text():
    old_clip = pyperclip.paste()
    marker = f"__NOSEL__{uuid.uuid4()}__"
    pyperclip.copy(marker)
    time.sleep(0.01)
    keyboard.send("ctrl+c")
    time.sleep(0.08)
    cur = pyperclip.paste()
    if cur == marker:
        pyperclip.copy(old_clip)
        return "", old_clip
    return (cur or ""), old_clip

def replace_selection(new_text: str, old_clip: str):
    pyperclip.copy(new_text)
    time.sleep(0.02)
    keyboard.send("ctrl+v")
    time.sleep(0.02)
    pyperclip.copy(old_clip)

def on_f8():
    text, old_clip = get_selected_text()
    if not text:
        return
    if text == "-":
        replace_selection("—", old_clip)
        return
    replace_selection(convert_ua_en(text), old_clip)

def on_f9():
    text, old_clip = get_selected_text()
    if not text:
        return
    if len(text) == 1:
        replace_selection(text + COMBINING_ACUTE, old_clip)
        return
    if len(text) == 2 and text[1] == COMBINING_ACUTE:
        replace_selection(text[0], old_clip)
        return

keyboard.add_hotkey("f8", on_f8)
keyboard.add_hotkey("f9", on_f9)

print("F8: конвертувати виділене UA↔EN (або '-' → '—')")
print("F9: наголос для 1 виділеної букви (toggle)")
print("ESC: вихід")

keyboard.wait("esc")