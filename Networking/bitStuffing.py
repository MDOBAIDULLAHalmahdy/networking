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
    cnt = 0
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
                i += 1
                count = 0
        else:
            count = 0
        i += 1
    return unstuffed

def main():
    print("== Bit Stuffing Program ==")
    input_str = input("Enter space-separated binary sequences: ").strip()

    # Validate and combine sequences
    data = ""
    bin_pattern = re.compile(r"^[01]+$")
    tokens = input_str.split()

    for token in tokens:
        if not bin_pattern.match(token):
            print(f"Invalid bit sequence: {token}")
            return
        data += token

    stuffed = bit_stuff(data)
    print("Stuffed bits:", stuffed)

    original = bit_unstuff(stuffed)
    print("Original bits:", original)

if __name__ == "__main__":
    main()
