def ip_to_int(ip_str):
    octets = [int(o) for o in ip_str.split('.')]
    return (octets[0] << 24) + (octets[1] << 16) + (octets[2] << 8) + octets[3]

def int_to_ip(ip_int):
    return "{}.{}.{}.{}".format(
        (ip_int >> 24) & 0xFF,
        (ip_int >> 16) & 0xFF,
        (ip_int >> 8) & 0xFF,
        ip_int & 0xFF
    )

def log2_int(n):
    if n <= 1:
        return 0
    bits = 0
    power_of_2 = 1
    while power_of_2 < n:
        power_of_2 = power_of_2 * 2
        bits = bits + 1
    return bits

def get_network_info(ip_int, prefixlen):
    netmask_int = ((1 << prefixlen) - 1) << (32 - prefixlen) if prefixlen > 0 else 0
    network_address_int = ip_int & netmask_int
    num_addresses = 1 << (32 - prefixlen)
    broadcast_address_int = network_address_int + num_addresses - 1
    
    return {
        "network_address": network_address_int,
        "broadcast_address": broadcast_address_int,
        "netmask": netmask_int,
        "num_addresses": num_addresses,
    }

def flsm_subnet_calculator(base_network_cidr, num_subnets_needed):
    try:
        ip_str, prefix_str = base_network_cidr.split('/')
        base_ip_int = ip_to_int(ip_str)
        parent_prefixlen = int(prefix_str)
        
        main_network = get_network_info(base_ip_int, parent_prefixlen)
        main_network_address_int = main_network["network_address"]
        
    except (ValueError, IndexError):
        print("[ERROR] Failed to parse base network.")
        return

    bits_to_borrow = log2_int(num_subnets_needed)
    
    new_prefix_len = parent_prefixlen + bits_to_borrow
    
    if new_prefix_len > 32:
        print("[ERROR] Cannot create that many subnets from the given network.")
        return

    subnet_size = 1 << (32 - new_prefix_len)

    print("Base NA:{}/{}".format(int_to_ip(main_network_address_int), parent_prefixlen))
    print("New SM for all subnets:\n{}(/{})".format(int_to_ip(get_network_info(0, new_prefix_len)["netmask"]), new_prefix_len))
    
    current_address_int = main_network_address_int
    
    for i in range(num_subnets_needed):
        
        subnet_info = get_network_info(current_address_int, new_prefix_len)
        
        print("---S{}---".format(i + 1))
        print("NA:{}".format(int_to_ip(subnet_info['network_address']) + "/" + str(new_prefix_len)))
        print("BA:{}".format(int_to_ip(subnet_info['broadcast_address'])))
        print("SM:{}".format(int_to_ip(subnet_info['netmask'])))
        
        current_address_int = current_address_int + subnet_size