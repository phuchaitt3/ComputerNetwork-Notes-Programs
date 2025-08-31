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

def get_netmask_int(prefixlen):
    if not 0 <= prefixlen <= 32:
        raise ValueError("Prefix length must be between 0 and 32")
    return ((1 << prefixlen) - 1) << (32 - prefixlen) if prefixlen > 0 else 0

def get_network_info(ip_int, prefixlen):
    if not 0 <= prefixlen <= 32:
        raise ValueError("Prefix length must be between 0 and 32")
        
    netmask_int = get_netmask_int(prefixlen)
    network_address_int = ip_int & netmask_int
    num_addresses = 2**(32 - prefixlen)
    broadcast_address_int = network_address_int + num_addresses - 1
    
    return {
        "network_address": network_address_int,
        "broadcast_address": broadcast_address_int,
        "netmask": netmask_int,
        "num_addresses": num_addresses,
    }

def summarize_address_range(start_ip_int, end_ip_int):
    summarized_blocks = []
    current_ip = start_ip_int
    while current_ip <= end_ip_int:
        best_prefix = 32
        for prefix in range(32, -1, -1):
            block_size = 2**(32 - prefix)
            if (current_ip % block_size == 0) and (current_ip + block_size - 1 <= end_ip_int):
                best_prefix = prefix
                break
        
        block_info = get_network_info(current_ip, best_prefix)
        summarized_blocks.append(block_info)
        current_ip = block_info["broadcast_address"] + 1
        
    return summarized_blocks

def log2_int(n):
    if n <= 1:
        return 0
    
    bits = 0
    power_of_2 = 1
    while power_of_2 < n:
        power_of_2 = power_of_2 * 2
        bits = bits + 1
    return bits

def vlsm_subnet_calculator(base_network_cidr, required_hosts_list):
    try:
        ip_str, prefix_str = base_network_cidr.split('/')
        base_ip_int = ip_to_int(ip_str)
        parent_prefixlen = int(prefix_str)
        
        main_network = get_network_info(base_ip_int, parent_prefixlen)
        main_network_address_int = main_network["network_address"]
        main_broadcast_address_int = main_network["broadcast_address"]
        
    except (ValueError, IndexError) as e:
        print("[ERROR] Failed to parse base network. Please check the format (e.g., 'A.B.C.D/P').")
        print("  > Details: {}".format(e))
        return

    print("NA:{}/{}".format(int_to_ip(main_network_address_int), parent_prefixlen))
    print("SM:{}".format(int_to_ip(main_network['netmask'])))
    print("nH-2:{}".format(main_network['num_addresses']-2))

    sorted_requirements = sorted(required_hosts_list, reverse=True)
    allocated_subnets = []
    current_address_int = main_network_address_int
    total_hosts_required = 0

    subnet_counter = 0
    for hosts_needed in sorted_requirements:
        if hosts_needed <= 0:
            subnet_counter += 1
            continue
            
        host_bits = log2_int(hosts_needed + 2)

        prefix_len = 32 - host_bits
        total_hosts_required += 2**host_bits

        new_subnet = get_network_info(current_address_int, prefix_len)

        if new_subnet["broadcast_address"] > main_broadcast_address_int:
            print("\n[ERROR] Not enough address space in parent network to create a subnet for {} hosts.".format(hosts_needed))
            print("  > Total addresses required by your lists ({}) exceeds available space ({}).".format(total_hosts_required, main_network['num_addresses']))
            break

        first_host_int = new_subnet["network_address"] + 1
        last_host_int = new_subnet["broadcast_address"] - 1
        
        if prefix_len >= 31:
            host_range_str = "N/A"
            usable_hosts = 0
        else:
            host_range_str = "{} - {}".format(int_to_ip(first_host_int), int_to_ip(last_host_int))
            usable_hosts = new_subnet["num_addresses"] - 2

        subnet_details = {
            "requirement": "{} hosts".format(hosts_needed),
            "network_address": "{}/{}".format(int_to_ip(new_subnet['network_address']), prefix_len),
            "subnet_mask": int_to_ip(new_subnet["netmask"]),
            "host_range": host_range_str,
            "broadcast_address": int_to_ip(new_subnet["broadcast_address"]),
            "total_ips": new_subnet["num_addresses"],
            "usable_hosts": usable_hosts
        }
        allocated_subnets.append(subnet_details)
        
        current_address_int = new_subnet["broadcast_address"] + 1
        subnet_counter += 1

    if not allocated_subnets:
        print("No subnets were allocated.")
        return

    subnet_counter = 1
    for sub in allocated_subnets:
        print("---S{}({})".format(subnet_counter, sub['requirement']))
        print("NA:{}".format(sub['network_address']))
        print("BA:{}".format(sub['broadcast_address']))
        print("SM:{}".format(sub['subnet_mask']))
        subnet_counter = subnet_counter + 1