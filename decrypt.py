import re
import numpy as np

letter_frequency = {
    "a": 0.082, "b": 0.015, "c": 0.028, "d": 0.043,
    "e": 0.127, "f": 0.022, "g": 0.020, "h": 0.061,
    "i": 0.070, "j": 0.002, "k": 0.008, "l": 0.040,
    "m": 0.024, "n": 0.067, "o": 0.015, "p": 0.019,
    "q": 0.001, "r": 0.060, "s": 0.063, "t": 0.091,
    "u": 0.028, "v": 0.010, "w": 0.024, "x": 0.002,
    "y": 0.020, "z": 0.001
}

text_letter_frequency = {}
correlation = {}
for c in letter_frequency: # fill with all characters from the given alphabet
    if c not in text_letter_frequency:
        text_letter_frequency[c] = 0
        correlation[c] = 0

square_sum = 0.0
for x in letter_frequency.values(): # sum of squares
    square_sum += x ** 2

# Ask for encrypted file
print("Enter path to encrypted file:")
path = input()
with open(path, 'r') as f:
    text = f.read()
text = re.sub('[^a-z]', '', text.lower())

for c in letter_frequency:
    text_letter_frequency[c] = text.count(c) / len(text)

for j in range(0,26):
    for i in range(0,26):
        correlation[chr(ord('a') + j)] += letter_frequency[chr(ord('a') + i)] * text_letter_frequency[chr(ord('a') + ((i + j) % 26))]

lst = np.array(list(correlation.values()))
idx = (np.abs(lst - square_sum)).argmin()

print(f"Assuming key to be {idx}")
