mode = 1
ip="172.20.10.2"
bit="11000000.10101000.00000001.11111110"

def ip_to_bits(ip_str):
    octets_str = ip_str.split('.')
    
    if len(octets_str) != 4:
        return "Error: Invalid IP format. Must have 4 octets."
        
    bit_chunks = []
    for octet in octets_str:
        try:
            num = int(octet)
            
            if not 0 <= num <= 255:
                return "Error: Octet {} is out of range (0-255).".format(num)

            binary_val = bin(num)
            binary_chunk = binary_val[2:]
            padded_chunk = ("00000000" + binary_chunk)[-8:]
            bit_chunks.append(padded_chunk)
            
        except ValueError:
            return "Error: '{}' is not a valid number.".format(octet)
        
    return ".".join(bit_chunks)


def bits_to_ip(bit_str):
    bit_chunks = bit_str.split('.')

    if len(bit_chunks) != 4:
        return "Error: Bit string must have 4 dotted sections."

    ip_octets = []
    for chunk in bit_chunks:
        if len(chunk) != 8:
            return "Error: Section '{}' is not 8 bits long.".format(chunk)

        try:
            num = int(chunk, 2)
            ip_octets.append(str(num))
        except ValueError:
            return "Error: Section '{}' contains non-binary characters.".format(chunk)
            
    return ".".join(ip_octets)

if mode == 0:
    print("IP to Bits")
    result = ip_to_bits(ip)
    print("Bits:{}".format(result))
    
elif mode == 1:
    print("Bits to IP")
    result = bits_to_ip(bit)
    print("IP:{}".format(result))
    
else:
    print("Error mode")