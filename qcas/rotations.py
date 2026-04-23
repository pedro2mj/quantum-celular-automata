import numpy as np
from qcas.lattice import lattice
from qcas.gates import createp

#Perform a rotation on z axis of angle pi/2^d_trot
def rotation_pi2d(qubit_vec, nqubitrot, nqubits, d_rot):
    """Performs a phase shift (Rotation in z axis) of phase pi/2^d_rot

    Parameters
    ----------
    qubit_vec : numpy int array
        vector of qubits on the product space
    nqubitrot: int
        index of qubit to rotate
    nqubits: int
        total number of qubits
    d_rot: int
        the phase shift will be pi/2^d_rot

    Returns
    -------
    numpy int array
        vector of qubits on the product space after the rotation
    """
    phi0 = 1/np.sqrt(2)*np.array([1, np.exp(1j*np.pi/(2**d_rot))])
    
    D = np.kron(qubit_vec,phi0) #Add vector phi0 needed for the rotation
    D = np.kron(D,np.array([1,0])) #Add empty qubit to keep the number even

    gates = [["SWAP",[nqubitrot+1,nqubits]],["CNOT",[nqubitrot+1]]]
    p = createp(gates,nqubits+2)

    lattice_rotation = lattice(p,D)
    lattice_rotation.run()

    # print(lattice_rotation.D)

    #Return phi state to its original position
    gates = [["SWAP",[nqubitrot+1,nqubits]]]
    p = createp(gates,nqubits+2)
    lattice_rotation = lattice(p,lattice_rotation.D)
    lattice_rotation.run()

    
    #print("Before_measurement=",lattice_rotation.D)
    
    #Perform measurement
    lattice_rotation.measurement(np.array([1,0]),np.array([0,1]),nqubits)

    
    #Remove the extra qubits used for rotation
    collapsed = 0 #Which state it collapsed to
    tol = 1e-14

    qubit_vec_res = np.zeros(len(qubit_vec),complex)
    for i in range(0,len(lattice_rotation.D),2):
        if np.abs(lattice_rotation.D[i]) > tol:
            if i%4 == 0:
                qubit_vec_res[i//4] = lattice_rotation.D[i]
            if (i-2)%4 == 0: 
                qubit_vec_res[(i-2)//4] = lattice_rotation.D[i]
                #print("i=",i)
                #print("lattice_rotation.D[i]=",lattice_rotation.D[i])
                collapsed = 1
    #print("lattice_rotation.D=",lattice_rotation.D)
    #print("qubit_vec_res=",qubit_vec_res)
    #print(collapsed)
        
    # print("collapsed=",collapsed)
    #If the result of the measurement over the phi vector is 1
    #we need to apply a rotation pi/(2^(d-1))
    if collapsed == 0:
        return qubit_vec_res
    else:
        if d_rot == 2:
            gates = [["Uzpi2",[nqubitrot]]]
            p = createp(gates,nqubits)
            lattice_rotation = lattice(p,qubit_vec_res)
            lattice_rotation.run()

            return lattice_rotation.D
        
        elif d_rot == 3:
            gates = [["Uzpi4",[nqubitrot]]]
            p = createp(gates,nqubits)
            lattice_rotation = lattice(p,qubit_vec_res)
            lattice_rotation.run()

            return lattice_rotation.D
        
        else:
            return rotation_pi2d(qubit_vec_res, nqubitrot, nqubits, d_rot-1)
        


def controlled_rotation(D,d_rot,qubit1,qubit2,s2):
    """Performs a controlled phase shift (Rotation in z axis) of phase pi/2^d_rot

    Parameters
    ----------
    D : numpy int array
        vector of qubits on the product space
    d_rot: int
        the phase shift will be pi/2^d_rot
    qubit1: int
        control qubit
    qubit2: int
        rotated qubit
    s2: int
        total number of qubits

    Returns
    -------
    numpy int array
        vector of qubits on the product space after the rotation
    """
    
    #For the negative rotation we do a -pi/4 rotation and then 2^d/4-1 rotations
    p = createp([["SWAP",[qubit1-1,qubit2]],["Uzminuspi4",[qubit1]]],s2)
    lattice_QFT = lattice(p,D)
    lattice_QFT.run()
    D = lattice_QFT.D

    for i in range((2**(d_rot+1))//4-1):
        D = rotation_pi2d(D, qubit1, s2, d_rot+1)

    p = createp([["CNOT",[qubit1]]],s2)
    lattice_QFT = lattice(p,D)
    lattice_QFT.run()
    D = lattice_QFT.D

    D = rotation_pi2d(D, qubit1, s2, d_rot+1)

    p = createp([["CNOT",[qubit1]],["SWAP",[qubit2,qubit1-1]]],s2)
    lattice_QFT = lattice(p,D)
    lattice_QFT.run()
    D = lattice_QFT.D

    return D