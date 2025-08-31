a="10101100.01100000.01101010.00000000/23"

def binary_ip_to_int(binary_ip_str):
    octets_str = binary_ip_str.split('.')
    octets = [int(o, 2) for o in octets_str]
    return (octets[0] << 24) + (octets[1] << 16) + (octets[2] << 8) + octets[3]

def int_to_ip(ip_int):
    return "{}.{}.{}.{}".format(
        (ip_int >> 24) & 0xFF,
        (ip_int >> 16) & 0xFF,
        (ip_int >> 8) & 0xFF,
        ip_int & 0xFF
    )

def calculate_network_details(cidr_str):
    try:
        ip_str, prefix_str = cidr_str.split('/')
        prefix_len = int(prefix_str)
        ip_int = binary_ip_to_int(ip_str)

        if not 0 <= prefix_len <= 32:
            return "Error: Prefix must be between 0 and 32."

    except (ValueError, IndexError):
        return "Error: Invalid CIDR format or binary IP address."

    netmask_int = ((1 << prefix_len) - 1) << (32 - prefix_len)
    
    network_address_int = ip_int & netmask_int
    
    host_bits = 32 - prefix_len
    num_addresses = 1 << host_bits
    
    broadcast_address_int = network_address_int + num_addresses - 1
    
    if prefix_len >= 31:
        usable_range_str = "N/A"
        num_usable_hosts = 0
    else:
        first_host_int = network_address_int + 1
        last_host_int = broadcast_address_int - 1
        usable_range_str = "{} - {}".format(
            int_to_ip(first_host_int), 
            int_to_ip(last_host_int)
        )
        num_usable_hosts = num_addresses - 2
            
    print("A:{}".format(cidr_str))
    print("NA:{}".format(int_to_ip(network_address_int)))
    print("BA:{}".format(int_to_ip(broadcast_address_int)))
    print("no:{}".format(num_usable_hosts))
    print("R:{}".format(usable_range_str))

calculate_network_details(a)