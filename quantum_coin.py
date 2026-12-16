


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a quantum circuit
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Create simulator
simulator = AerSimulator()

# Run circuit 1000 times
job = simulator.run(qc, shots=1000)

# Get results
result = job.result()
counts = result.get_counts()

# Display results
print("Quantum Coin Flip Results:", counts)

print("Heads (0):", counts.get('0', 0))
print("Tails (1):", counts.get('1', 0))

# Calculate percentages
total = 1000

heads_percentage = (counts.get('0', 0) / total) * 100
tails_percentage = (counts.get('1', 0) / total) * 100

print("\n--- Percentage Results ---")
print("Heads Percentage:", heads_percentage, "%")
print("Tails Percentage:", tails_percentage, "%")

import matplotlib.pyplot as plt

# Prepare chart data
labels = ['Heads (0)', 'Tails (1)']
values = [counts.get('0', 0), counts.get('1', 0)]

# Create bar chart
plt.bar(labels, values)

plt.title('Quantum Coin Flip Results')
plt.xlabel('Coin Outcome')
plt.ylabel('Number of Occurrences')

# Display values above bars
for i, value in enumerate(values):
    plt.text(i, value + 5, str(value), ha='center')

plt.show()
