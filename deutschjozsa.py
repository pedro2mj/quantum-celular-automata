import numpy as np
from qcas.lattice import lattice
from qcas.gates import createp
from qcas.oracle import set_oracle

#Dimension of the vector data
s = 4
s2 = 2*s

#Initial vector data 1/sqrt(2^(s2))*sum_[from x=0 to x=2^(s2-1) 1] (|x>(|0>-|1>))
D = np.zeros((s2,2))
D[:-1,:] = np.tile([1,0],(s2-1,1))
D[-1, 1] = 1


#Oracle could be constant or balanced, there are 2 different oracle for each type
oracle_type = ("constant", 0)
#oracle_type = ("constant", 1)
#oracle_type = ("balanced", 0)
#oracle_type = ("balanced", 1)
oracle = set_oracle(oracle_type,s2)


#The first string element in the tuple indicates the gate, 
#the second array indicates for which qbits (-1 means every qubit)
gates = [["H",[-1]]]
for gate_oracle in oracle:
    gates.append(gate_oracle)
gates.append(["H",list(range(s2-1))])


#Create the program matrix
p = createp(gates, s2)


#Create the latice of QCAs and run the program
latticeDJ = lattice(p,D)
latticeDJ.run()

p0 = np.absolute(latticeDJ.D[0]*np.sqrt(2))
p1 = np.absolute(latticeDJ.D[1]*np.sqrt(2))

tol = 1e-12
if abs(p0-p1) < tol:
    if abs(p0 - 1) < tol:
        print("The function is constant")
    elif abs(p0) < tol:
        print("The function is balanced")

else:
    raise Exception("p0 (",p0,") and p1, (",p1,"are not the same, the state is not separable")
