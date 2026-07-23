import numpy as np

def txt_file(input,output_name):
    with open(output_name, 'w') as file:
        for val in input:
            file.write(f"{val}\n")

d0000 = np.array([])
for i in range(1000):
    d0000 = np.append(d0000, 4.0e25)   
         
txt_file(d0000, "11_11.txt")