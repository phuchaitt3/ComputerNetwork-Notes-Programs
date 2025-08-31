na="192.168.1.0/24"
#n_subnet
#Xn_bit
n_subnet=8

from flsm import flsm_subnet_calculator
flsm_subnet_calculator(na, n_subnet)