import re

def bit_stuff(data):
    stuffed = ""
    count = 0
    for bit in data:
        stuffed += bit
        if bit == '1':
            count += 1
            if count == 5:
                stuffed += '0'
                count = 0
        else:
            count = 0
    return stuffed

def bit_unstuff(stuffed):
    unstuffed = ""
    count = 0
    cnt = 0  # counter for inserting spaces after every 8 bits
    i = 0
    while i < len(stuffed):
        unstuffed += stuffed[i]
        cnt += 1
        if cnt == 8:
            unstuffed += ' '
            cnt = 0

        if stuffed[i] == '1':
            count += 1
            if count == 5 and i + 1 < len(stuffed) and stuffed[i + 1] == '0':
                i += 1  # skip stuffed zero
                count = 0
        else:
            count = 0
        i += 1
    return unstuffed


# === Program starts here ===
print("== bit stuffing program ==")
input_str = input("Enter space-separated binary sequences: ").strip()

bin_pattern = re.compile(r"^[01]+$")
data = ""
for token in input_str.split():
    if not bin_pattern.match(token):
        print(f"Invalid bit sequence: {token}")
        exit()
    data += token

stuffed = bit_stuff(data)
print("Stuffed bits:", stuffed)

original = bit_unstuff(stuffed)
print("Original bits:", original)