from binascii import unhexlify

# Function to count repetitions of 16-byte blocks
def countRepetitions(ciphertext_hex):
    data = unhexlify(ciphertext_hex)

    # Split ciphertext into 16-byte blocks
    blocks = [data[i:i+16] for i in range(0, len(data), 16)]

    seen = {}
    repetitions = 0

    for block in blocks:
        seen[block] = seen.get(block, 0) + 1

    # Count repeated blocks
    for count in seen.values():
        if count > 1:
            repetitions += count - 1

    return repetitions


# Function to detect ECB mode
def detectECBMode(ciphertext_hex):
    return countRepetitions(ciphertext_hex) > 0


# Read ciphertexts from file
with open("ciphertexts.txt", "r") as file:
    ciphertexts = file.readlines()

# Check each ciphertext
for ct in ciphertexts:
    ct = ct.strip()
    reps = countRepetitions(ct)

    if detectECBMode(ct):
        print("Ciphertext in ECB mode –\n")
        print(ct)
        print("\nRepetitions -", reps)
