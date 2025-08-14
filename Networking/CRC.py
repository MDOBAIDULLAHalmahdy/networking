def compute_crc(data, data_len, generator, gen_len):
    # Align generator with the highest bit of the data
    mask = 1 << (data_len - 1)
    gen_mask = generator << (data_len - gen_len)

    while mask >= (1 << (gen_len - 1)):
        if data & mask:  # If MSB is 1, XOR with generator
            data ^= gen_mask
        mask >>= 1
        gen_mask >>= 1
    return data  # Remainder is in lower (gen_len - 1) bits


def main():
    print("=== Bitwise CRC Calculator ===")
    data_str = input("Enter binary data: ").strip()
    gen_str = input("Enter generator polynomial (binary): ").strip()

    data_len = len(data_str)
    gen_len = len(gen_str)

    # Convert binary strings to integers
    data = int(data_str, 2)
    generator = int(gen_str, 2)

    # Append zeros to data for CRC calculation
    data_padded = data << (gen_len - 1)
    remainder = compute_crc(data_padded, data_len + gen_len - 1, generator, gen_len)

    # Encode: Append remainder to data
    encoded = data_padded | remainder

    # Print remainder
    print("\nRemainder:", format(remainder, f'0{gen_len-1}b'))

    # Print encoded data
    print("Encoded data:", format(encoded, f'0{data_len+gen_len-1}b'))

    # Decoding check (no error case)
    check_rem = compute_crc(encoded, data_len + gen_len - 1, generator, gen_len)
    print("Decoding check:", "No error detected." if check_rem == 0 else "Error detected!")

    # Error detection test — flip one bit
    corrupted = encoded ^ (1 << (data_len + 1))  # Flip 3rd MSB
    print("\nCorrupted data:", format(corrupted, f'0{data_len+gen_len-1}b'))

    corrupt_rem = compute_crc(corrupted, data_len + gen_len - 1, generator, gen_len)
    print("Error check after corruption:", "No error detected!" if corrupt_rem == 0 else "Error detected!")


if __name__ == "__main__":
    main()
