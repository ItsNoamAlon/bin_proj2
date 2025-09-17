

# and print representation
# it's two's complement negative representation 


def get_decimal_number():
    return int(input("Enter a decimal number: "))

def decimal_to_binary(decimal, bit_width):
    binary = bin(decimal)[2:]

    if len(binary) < bit_width:
        binary = binary.zfill(bit_width)
    else:
        binary = binary[-bit_width:]
    return binary 


def apply_twos_complement(binary, bit_width):
    inverted = ''.join('1' if bit == '0' else '0' for bit in binary)
    inverted_decimal = int(inverted, base=2) + 1
    return decimal_to_binary(inverted_decimal, bit_width)


def main():
    bit_width = 8
    print(apply_twos_complement(decimal_to_binary(get_decimal_number(), bit_width), bit_width))


if __name__ == "__main__":
    main()
else:
    print(__name__)
