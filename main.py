from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Text ↔ Morse Code API")

MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..',
    '9': '----.'
}

REVERSE_MORSE = {v: k for k, v in MORSE_CODE.items()}

class TextInput(BaseModel):
    text: str

class MorseInput(BaseModel):
    morse: str

@app.post("/encode")
def text_to_morse(data: TextInput):
    result = []
    for char in data.text.upper():
        if char == " ":
            result.append("/")
        elif char in MORSE_CODE:
            result.append(MORSE_CODE[char])
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported character: {char}")
    return {"morse": " ".join(result)}

@app.post("/decode")
def morse_to_text(data: MorseInput):
    result = []
    words = data.morse.split(" / ")
    for word in words:
        for symbol in word.split():
            if symbol in REVERSE_MORSE:
                result.append(REVERSE_MORSE[symbol])
            else:
                raise HTTPException(status_code=400, detail=f"Invalid Morse sequence: {symbol}")
        result.append(" ")
    return {"text": "".join(result).strip()}

@app.post("/convert")
def auto_convert(data: dict):
    value = data.get("input")
    if not value:
        raise HTTPException(status_code=400, detail="Input missing")

    if all(c in ".-/ " for c in value):
        return morse_to_text(MorseInput(morse=value))
    else:
        return text_to_morse(TextInput(text=value))
import os

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )
