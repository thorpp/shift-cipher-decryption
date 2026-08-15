import re

key = 5
text_path = "filename.txt"

def shift_text(text: str, key: int) -> str:
    result = ""
    for i in range(0, len(text)):
        result += chr(ord('a') + (((ord(text[i]) - ord('a')) + key) % 26))
    return result

with open(text_path, 'r') as f: # read original file
    text = f.read()
text = re.sub('[^a-z]', '', text.lower())
text = shift_text(text, key)

try: # write encrypted text to new file
    with open("./encrypted_" + text_path, 'x') as file:
        file.write(text)
except FileExistsError:
    print(f"{text_path} does not exist")