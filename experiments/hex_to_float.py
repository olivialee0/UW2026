'''
hex_to_float.py

converts hex numbers to float numbers

function customers:
- send_and_measure.py: current.hex to float for DAC performance
'''

import struct
import numpy as np

def conversion(file):
    float_i = np.zeros([])
    with open(file) as file:
        for line in file:
            line = line.strip()
            float_i = np.append(float_i, struct.unpack('>d', bytes.fromhex(line))[0])

    return float_i



