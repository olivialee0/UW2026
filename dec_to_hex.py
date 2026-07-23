import struct
import numpy as np

def float_to_hex64(f):
    return hex(struct.unpack('<Q', struct.pack('<d', f))[0])

def hex_file(input,output_name):
    with open(output_name, 'a') as file:
        file.write(f"{input}\n")

# each number in txt file goes through float_to_hex64 and appended to a hex file

with open("i1110.txt",'r') as file:
    for line in file:
        line = float(line)
        hexv = float_to_hex64(line)[2:]
        hex_file(hexv,'i1110.hex')
        



