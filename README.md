# Cellular automata for universal Quantum Computation

## Description
Simulation of a general quantum computer using a 2D Quantum Cellular Automata system in the way described in [2]. 

The advantage of using QCAs with translationally invariant transformations instead of conventional circuts is that single/few qubit addresability is not required.

### System
The qubits are arranged in a 2D lattice with periodic boundary conditions as show in the figure. Half of the columns are reserved for storing the data (although we are only interested in the 1 column) and the other half are reserved for the program instructions (which are classically controlled)

<center><img src="./images/transition_QCA.png" alt="Lattice" width="300"></center>

For the QCAs we use a Margolus partition with 4 qubits in each cell as shown in the figure.

<center><img src="./images/margolus_cell_transition.png" alt="Margolus partition" width="100"></center>

During each time step the following trasition operator is performed. The gates are applied and the columns are shifted (data columns shift to the righ and program columns shift to the left)

$$ \tau = S(1,3)S(2,4)H_1C_3[Z_1^{1/4}]C_4[C_1[Z_2]] $$

* $S(1,3)$: Swap qubits 1 and 3
* $S(2,4)$: Swap qubits 2 and 4
* $C_3[Z_1^{1/4}]$: $\pi/4$-phase shift gate on qubit 1
* $C_1[C_2[Z_2]]$: Z gate over qubit 2

All of this system is equivalent to the following quantum circuit, in which the classically controled program qubits are represented by arrows.

<center><img src="./images/quantum_logic_network_QCA.png" alt="Quantum circuit representation" width="250"></center>


## Implemented algorithms
### Deutschz-Jozsa Algorithm
The Deutschz-Jozsa Algorithm is applied step by step in `./deutschjozsa.ipynb`

#### Results

4 different oracle functions can be tested (2 constant and 2 balanced) and all the resuts are correct

### Quantum Fourier Transformation
The Quantum Fourier Transformation algorithm is applied step by step in `./quantum-fourier-transform.ipynb`

In this case it was necessary to perform measurements to perform smaller gate rotations in a fault tolerant way as described in [4]

#### Results
Here you can see the resulting phase for the different eigenvectors for different inputs and 4 qubits.

*$x = 0$* 

All the phases are 0

<center><img src="./images/qft-result-0.png" alt="QFT result for x=0" width="600"></center>

*$x = 8$*
The phases flip between 0 and $\pi$

<center><img src="./images/qft-result-8.png" alt="QFT result for x=8" width="600"></center>

*$x = 15$*
The phases grow equidistantly between 0 and 2

<center><img src="./images/qft-result-15.png" alt="QFT result for x=15" width="600"></center>

## Authors and acknowledgment
#### Author
Pedro Muñoz Jiménez (pedro.munoz-jimenez@tum.de)

#### Tutor
Richard Milbradt (r.milbradt@tum.de)

## Project status
This project is open for improvements in efficiency and for the implementation of different and more complex algorithms

## References

[1] Farrelly, T. (2020). A review of Quantum Cellular Automata. Quantum, 4, 368. DOI: 10.22331/q-2020-11-30-368. [Online]. Available: https://doi.org/10.22331/q-2020-11-30-368

[2] R. Raussendorf. Quantum cellular automaton for universal quantum computation. Phys.Rev. A, 72:022301, 2005. DOI: https://doi.org/10.1103/PhysRevA.72.022301.

[3] Preskill, J. (1998) Lecture Notes for Physics 229: Quantum Information and Computation. California Institution of Technology, Pasadena.

[4] Boykin, P. O., Mor, T., Pulver, M., Roychowdhury, V., & Vatan, F. (2000). A new universal and fault-tolerant quantum basis. Information Processing Letters, 75(3), 101–107. https://doi.org/10.1016/s0020-0190(00)00084-3

[5] Möttönen, Mikko & Vartiainen, Juha. (2005). Decompositions of general quantum gates. Frontiers in Artificial Intelligence and Applications. 

[6] https://en.wikipedia.org/wiki/Deutsch%E2%80%93Jozsa_algorithm
# quantum-celular-automata
