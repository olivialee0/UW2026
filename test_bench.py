import cocotb
from cocotb.triggers import Timer

# purpose of this is to perform as a DAC and 
# make the incoming current.hex into a waveform and pass it to send_and_measure.py file



@cocotb.test() 