import numpy as np

def add_gate(p, gate):
    """Takes the program p and appends the gate gate

    Parameters
    ----------
    p : 2D-array int
        array that contains the previous instructions of the program
    gate : list
        it should have the format [gate_name, [n_0,..,n_k]] 

            gate_name : str
                name of the gate. The available options are
                    Basic (10-columns-program)
                        "Id" : Identity
                        "H" : Hadamard
                        "Uzpi4" : Phase shift pi/4

                    Combined:
                        "CNOT": CNOT gate on qubit n_0 controled by qubit (n_0)-1 
                        "Z": Pauli Z gate
                        "X": Pauli X gate
                        "NOT": NOT gate
                        "Uzpi2": Phase shift pi/2
                        "Uzminuspi4": Phase shift -pi/4
                        "Uzminuspi2": Phase shift -pi/2
                        "SWAP_NN": Swaps the qubit n_0 with the qubit (n_0)+1)
                        "SWAP": Swaps the qubit n_0 with the qubit n_1

            n_0,..n_k : int
                The qubits coordinates over which to apply the doors. 
                If the door is to be applied over every qubit n_0 = -1, k=0
    
    Returns
    -------
    2D-array int
        program array whith the new gate appended
    """

    nrows = np.size(p,0)

    if gate[0] == "Id":
        p = np.append(p, np.zeros((nrows,20)), axis = 1)
    elif gate[0] == "H":
        if gate[1][0] < 0:
            pgate = np.zeros((nrows,20))
            pgate[:,2:] = np.tile(np.array([[1,0, 0,0, 1, 0],[0,1, 0,0, 0,1]]),(nrows//2,3))
        else:
            pgate = np.zeros((nrows,20))
            for i in gate[1]:
                if i%2 == 0:
                    pgate[i,2:] = np.tile(np.array([1,0, 0,0, 1, 0]),(1,3))
                else:
                    pgate[i,2:] = np.tile(np.array([0,1, 0,0, 0, 1]),(1,3))

        p = np.append(p, pgate, axis = 1)

    elif gate[0] == "Uzpi4":
        if gate[1][0] < 0:
            pgate = np.zeros((2,20))
            pgate[:,0] = [1,0]
            pgate[:,1] = [0,1]
            pgate = np.tile(pgate,(nrows//2,1))
        else:
            pgate = np.zeros((nrows,20))
            for i in gate[1]:
                if i%2 == 0:
                    pgate[i,0] = 1
                else:
                    pgate[i,1] = 1
        
        p = np.append(p, pgate, axis = 1)

    #Combination gates    
    elif gate[0] == "CNOT":

        if len(gate[1]) == 1:
            if gate[1][0]%2 == 0:
                plambda = np.zeros((nrows,20))
                plambda[gate[1][0],1] = 1
                p = np.append(p, plambda, axis = 1)

            else:
                plambda = np.zeros((nrows,20))
                plambda[gate[1][0],0] = 1 

                p = add_gate(p,["H",gate[1]])
                p = np.append(p, plambda, axis = 1)
                p = add_gate(p,["H",gate[1]])
        else:
            raise Exception("Too many values in gate[1] for \"CNOT\", one value expected")


    elif gate[0] == "Z":
        for i in range(4):
            p = add_gate(p, ["Uzpi4",gate[1]])
    
    elif gate[0] == "X":
        p = add_gate(p,["H",gate[1]])
        p = add_gate(p,["Z",gate[1]])
        p = add_gate(p,["H",gate[1]])
        
    elif gate[0] == "Y":
        p = add_gate(p,["Uxminuspi2",gate[1]])
        p = add_gate(p,["X",gate[1]])
        p = add_gate(p,["Uxpi2",gate[1]])
    
    
    elif gate[0] == "NOT":
        p = add_gate(p,["H",gate[1]])
        p = add_gate(p,["Z",gate[1]])
        p = add_gate(p,["H",gate[1]])


    #Z rotations
    elif gate[0] == "Uzpi2":
        for i in range(2):
            p = add_gate(p,["Uzpi4",gate[1]])

    elif gate[0] == "Uzminuspi4":
        for i in range(7):
            p = add_gate(p,["Uzpi4",gate[1]])
            
    elif gate[0] == "Uzminuspi2":
        for i in range(6):
            p = add_gate(p,["Uzpi4",gate[1]])

    #SWAP gates
    elif gate[0] == "SWAP_NN": #swap the qubits gate[1][0] and the next neighbour
        qs1 = gate[1][0]
        qs2 = (gate[1][0] + 1)%nrows
        if gate[1][0] >= 0 and len(gate[1]) == 1: 
            p = add_gate(p, ["CNOT", [qs2]])
            p = add_gate(p,["H", [qs1, qs2]])
            p = add_gate(p, ["CNOT", [qs2]])
            p = add_gate(p,["H", [qs1, qs2]])
            p = add_gate(p, ["CNOT", [qs2]])

        else:
            raise Exception("Too many values in gate[1] for \"SWAP_NB\", one value expected")
        
    elif gate[0] == "SWAP": #lng-range swap gate: swap the qubits gate[1][0] and gate[1][0]
        if gate[1][0] >= 0 and gate[1][1] >= 0 and len(gate[1]) == 2: 
            minqbit = min(gate[1])
            maxqbit = max(gate[1])
            d = maxqbit-minqbit
            for i in range(maxqbit -1, minqbit-1, -1):
                p = add_gate(p,["SWAP_NN", [i]])
                
            for i in range(minqbit+1, maxqbit):
                p = add_gate(p,["SWAP_NN", [i]])    
        
        else:
            raise Exception("Values in gate[1] for \"SWAP_NB\" incorrect, two values expected")
         

    else:
        raise Exception("Gate ", gate[0], " not found")

    #Gates left to include
    return p

    

def createp(gates, nrows):
    """Creates a 2D-program array for nrows qubits that applies the gates included in gates

    Parameters
    ----------
    gates : list of the gates of the program. 
        Each gate should have the format [gate_name, [n_0,..,n_k]] 

            gate_name : str
                name of the gate (for the available gate options see add_gate)
            n_0,..n_k : int
                The qubits coordinates over which to apply the doors. 
                If the door is to be applied over every qubit n_0 = -1, k=0
    nrows : int
        number of qubits

    Returns
    -------
    2D-array int
        array that contains all the instructions for the program
    """
    ncols = len(gates)

    p = np.empty((nrows,0))
    for i in range(ncols):
        p = add_gate(p, gates[i])

    return p
