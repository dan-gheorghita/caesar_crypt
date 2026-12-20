# Read input
text = input().strip()
shift = int(input())

# Encrypt and print
crypt = ''
for ch in text:
  shift_value = ord(ch) + shift
  if shift_value > 122:
    crypt += chr(shift_value - (122 - 96))
  else:
    crypt += chr(shift_value)
print(crypt)
