def ones_complement_add(a, b):
    """Add two 8-bit values with 1's complement wrap-around."""
    total = a + b
    if total > 0xFF:  # Overflow carry wrap
        total = (total & 0xFF) + 1
    return total & 0xFF


def compute_checksum(data):
    """Compute 1's complement checksum."""
    total = 0
    for word in data:
        total = ones_complement_add(total, word)
    return (~total) & 0xFF  # 1's complement


def verify_data(data):
    """Verify checksum. Valid if sum = 0xFF."""
    total = 0
    for word in data:
        total = ones_complement_add(total, word)
    return total == 0xFF


def main():
    n = int(input("Enter number of 8-bit words: "))
    data = []
    print("Enter data words in binary (8 bits each):")
    for _ in range(n):
        bits = input().strip()
        if len(bits) != 8 or not all(c in "01" for c in bits):
            print(f"Invalid input: {bits}")
            return
        data.append(int(bits, 2))

    checksum = compute_checksum(data)
    print(f"Computed Checksum: {format(checksum, '08b')}")

    # Encoding (append checksum)
    data_with_checksum = data + [checksum]

    # Verification
    if verify_data(data_with_checksum):
        print("No Error Detected.")
    else:
        print("Error Detected!")


if __name__ == "__main__":
    main()
