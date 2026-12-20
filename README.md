# caesar_crypt.py

This script implements a very basic Caesar-like cipher that shifts characters by a user-defined integer amount. Here's exactly what it does:

1. **Reads two inputs**: a string (`text`) and an integer (`shift`).
2. **Iterates over each character** in the string.
3. For each character `ch`:
   - Computes `shift_value = ord(ch) + shift` (adds the shift to the character's ASCII/Unicode code point).
   - If `shift_value > 122` (ASCII code for `'z'`), it wraps around once by subtracting 26 (the number of letters in the English alphabet): `chr(shift_value - 26)`.
   - Otherwise, it simply uses `chr(shift_value)`.
4. **Appends** each resulting character to a new string `crypt`.
5. **Prints** the final encrypted string.

In short: it shifts every character's ASCII value forward by `shift`, and if the result passes `'z'` (code 122), it wraps backward by 26 once. The code does not validate that inputs are lowercase letters, nor does it handle multiple wraps for large shifts or non-alphabetic characters gracefully.