
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(100, 100)

# Apply Hadamard gate to all 100 qubits
for i in range(100):
    qc.h(i)

# Measure all qubits
qc.measure(range(100), range(100))

# Create simulator
simulator = AerSimulator()

# Run the circuit
job = simulator.run(qc, shots=1)

# Get result
result = job.result()
counts = result.get_counts()

# Display random bits
bits = list(counts.keys())[0]

print("Generated Quantum Bits:", bits)
print("Number of bits:", len(bits))
