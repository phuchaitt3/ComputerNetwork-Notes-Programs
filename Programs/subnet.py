na="192.168.96.0/24"
nhp=[(30,3),(14,2),(6,1)]

nh = []
for value, count in nhp:
    nh.extend([value] * count)
from vlsm import vlsm_subnet_calculator
vlsm_subnet_calculator(na,nh)