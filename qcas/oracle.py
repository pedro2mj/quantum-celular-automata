import numpy as np

def set_oracle(oracle_type,s2):
    """Function that returns the gates needed for the selected oracle type

    Parameters
    ----------
        oracle_type : tuple
            tuple of two elements (type, number)
                type : str
                    "balanced" or "normal"
                number : int
                    number of the selected type
                    e.g. for oracle constant 0 means the result is always 0 and 1 means the result is always one

    Returns
    -------
    list
        set of gates corresponing to the selected oracle
        Each gate has the format [gate_name, [n0,..,n_k]] 
            gate_name : str
                name of the gate
            n_0,..n_k : int
                The qubits coordinates over which to apply the doors. 
                If the door is to be applied over every qubit n_0 = -1, k=0
    """

    if oracle_type[0] == "constant":
        if oracle_type[1] == 0: 
            return [["Id", [-1]]] #f(x) = 0
        elif oracle_type[1] == 1:
            return [["NOT", [-1]]] #f(x) = 1
        
    if oracle_type[0] == "balanced":
        oracle_gates = []
        for i in range(1,s2,2):
            if oracle_type[1] == 1:
                oracle_gates.append(["NOT",[i]])
            oracle_gates.append(["CNOT",[i]])
        
        return oracle_gates
    
    raise Exception("Oracle function could not be found: ", oracle_type)