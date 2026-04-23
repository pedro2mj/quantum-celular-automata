import numpy as np
from qcas.lattice import lattice
from qcas.gates import createp
from qcas.rotations import controlled_rotation

"""
For n = 4, the circuit reads:
        
|x3> -- H --- R1 --- R2 --- R3 ----------------------------------------- |y3>
              |      |      |
|x2>--------- · -----|------|----- H --- R1 --- R2 --------------------- |y2> 
                     |      |            |      |
|x1>---------------- · -----|----------- · -----|----- H --- R1 -------- |y1>
                            |                   |            |
|x0>----------------------- · ----------------- · ---------- · --- H --- |y0>

Rd = Uzpi/2^d

This can be generalized to any n
"""


n = 4 #Must be even

#Dimension of the vector data
s = n//2
s2 = 2*s

x = 8 #Number to decompose
x = np.binary_repr(x, width = s2)
print(x)

D = np.zeros((len(x),2))
for i in range(len(x)):
    D[-(i+1), int(x[i])] = 1

print(D)

#We perform every gate in different steps
for n in range(3,0,-1):
    #print("n=",n)
    #Part 1: Apply Hadamard gate and the first rotation
    gates = [["H",[n]]]

    #Decomposition of the 2-qubit rotation gate in 2 1-qubit rotations and 2 CNOT
    gates.append(["Uzminuspi4",[n]])
    gates.append(["CNOT", [n]])
    gates.append(["Uzpi4",[n]])
    gates.append(["CNOT", [n]])

    #Run
    p = createp(gates,s2)
    lattice_QFT = lattice(p,D)
    lattice_QFT.run()
    D = lattice_QFT.D

    #Part2: Rotations
    for d_rot in range(2,n+1):
        #print("d_rot=",d_rot)
        D = controlled_rotation(D,d_rot,n,n-d_rot,s2)



p = createp([["H",[0]]],s2)
lattice_QFT = lattice(p,D)
lattice_QFT.run()
D = lattice_QFT.D

print(D/D[0])