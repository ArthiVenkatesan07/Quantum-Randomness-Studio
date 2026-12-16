
import streamlit as st
import pandas as pd
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
from datetime import datetime
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Page configuration
st.set_page_config(
    page_title="Quantum Randomness Studio",
    page_icon="⚛️",
    layout="wide"
)

# Cosmic Nebula Theme
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #24205a 0%, transparent 35%),
        radial-gradient(circle at 85% 80%, #20204c 0%, transparent 35%),
        linear-gradient(135deg, #080b1c, #10152e, #090b1b);
    color: white;
}

.block-container {
    padding-top: 3rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: white;
}

p {
    color: #c5c9e8;
}

.hero {
    background: linear-gradient(
        120deg,
        rgba(65, 54, 145, 0.45),
        rgba(20, 130, 180, 0.20)
    );
    border: 1px solid rgba(130, 140, 255, 0.4);
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 25px;
}

.stButton button {
    background: linear-gradient(90deg, #6845d9, #168acb);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 25px;
}

</style>
""", unsafe_allow_html=True)

# App Heading
st.title("⚛️ Quantum Randomness Studio")
st.write("Explore the fascinating world of quantum randomness.")

st.markdown("""
<div class="hero">
    <h2>🌌 Welcome to the Quantum Universe</h2>
    <p>
        Discover the power of quantum computing
        through quantum randomness.
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize session values
if "heads" not in st.session_state:
    st.session_state.heads = 0

if "tails" not in st.session_state:
    st.session_state.tails = 0

if "result" not in st.session_state:
    st.session_state.result = None
if "history" not in st.session_state:
    st.session_state.history = []
if "random_bits" not in st.session_state:
    st.session_state.random_bits = None
if "multi_counts" not in st.session_state:
    st.session_state.multi_counts = None

if "multi_shots" not in st.session_state:
    st.session_state.multi_shots = 100


# Quantum Coin Flip
st.header("🪙 Quantum Coin Flip")

st.write(
    "A quantum coin uses a qubit and a Hadamard gate "
    "to create a 50/50 measurement probability."
)

# Flip button
if st.button("✨ FLIP QUANTUM COIN"):

    # Create quantum circuit
    circuit = QuantumCircuit(1, 1)

    # Apply Hadamard gate
    circuit.h(0)

    # Measure qubit
    circuit.measure(0, 0)

    # Run quantum simulator
    simulator = AerSimulator()

    job = simulator.run(circuit, shots=1)
    result = job.result()

    counts = result.get_counts()

    # Get measurement result
    outcome = list(counts.keys())[0]

    if outcome == "0":
        st.session_state.result = "HEADS"
        st.session_state.heads += 1
    else:
        st.session_state.result = "TAILS"
        st.session_state.tails += 1

    # Save experiment history
    st.session_state.history.append({
        "Experiment": len(st.session_state.history) + 1,
        "Date & Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Outcome": st.session_state.result,
        "Heads": st.session_state.heads,
        "Tails": st.session_state.tails,
        "Total Flips": st.session_state.heads + st.session_state.tails
    })

# Multi-Experiment Quantum Simulator
st.divider()

st.header("🔬 Multi-Experiment Quantum Simulator")

st.write(
    "Run multiple quantum measurements at once "
    "and compare experimental results with theoretical probabilities."
)

# Select number of shots
shots = st.selectbox(
    "Choose number of experiments:",
    [100, 500, 1000],
    key="multi_shots"
)

# Run simulation
if st.button("🚀 RUN QUANTUM SIMULATION"):

    circuit = QuantumCircuit(1, 1)

    circuit.h(0)
    circuit.measure(0, 0)

    simulator = AerSimulator()

    job = simulator.run(circuit, shots=shots)
    result = job.result()

    counts = result.get_counts()

    heads_count = counts.get("0", 0)
    tails_count = counts.get("1", 0)

    st.session_state.multi_counts = {
        "Heads": heads_count,
        "Tails": tails_count
    }

# Display results
if st.session_state.multi_counts is not None:

    heads_count = st.session_state.multi_counts["Heads"]
    tails_count = st.session_state.multi_counts["Tails"]

    total_shots = heads_count + tails_count

    heads_percent = (heads_count / total_shots) * 100
    tails_percent = (tails_count / total_shots) * 100

    st.subheader("📊 Simulation Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Shots", total_shots)

    with col2:
        st.metric("Heads", heads_count)

    with col3:
        st.metric("Tails", tails_count)

    st.subheader("📈 Probability Comparison")

    comparison = pd.DataFrame({
        "Outcome": ["Heads", "Tails"],
        "Theoretical": [50, 50],
        "Experimental": [heads_percent, tails_percent]
    })

    st.bar_chart(
        comparison,
        x="Outcome",
        y=["Theoretical", "Experimental"]
    )



# Statistics
st.divider()

st.subheader("📊 Quantum Coin Statistics")

col1, col2, col3 = st.columns(3)

total = st.session_state.heads + st.session_state.tails

with col1:
    st.metric("Total Flips", total)

with col2:
    st.metric("Heads", st.session_state.heads)

with col3:
    st.metric("Tails", st.session_state.tails)

# Quantum Circuit Visualizer
st.divider()

st.header("⚛️ Quantum Circuit Visualizer")

st.write(
    "Explore how Hadamard gates and measurements "
    "work inside a quantum circuit."
)

visual_bits = st.selectbox(
    "Choose circuit size:",
    [1, 2, 3, 4],
    key="visual_bits"
)

# Create circuit
visual_circuit = QuantumCircuit(visual_bits, visual_bits)

# Apply Hadamard gates
for qubit in range(visual_bits):
    visual_circuit.h(qubit)

# Measurement
visual_circuit.measure(
    range(visual_bits),
    range(visual_bits)
)

# Display circuit
st.subheader("Your Quantum Circuit")

circuit_drawing = visual_circuit.draw(
    output="mpl",
    style="iqp",
    fold=-1
)

circuit_drawing.set_size_inches(5, 2)

st.pyplot(
    circuit_drawing,
    use_container_width=False
)


# Quantum Random Bit Generator
st.divider()

st.header("🔢 Quantum Random Bit Generator")

st.write(
    "Generate binary sequences using multiple "
    "qubits and Hadamard gates."
)

# Select number of bits
bit_length = st.selectbox(
    "Choose the number of random bits:",
    [8, 16, 32, 100]
)

# Generate button
if st.button("🚀 GENERATE QUANTUM BITS"):

    # Create quantum circuit
    circuit = QuantumCircuit(bit_length, bit_length)

    # Apply Hadamard gate to every qubit
    for qubit in range(bit_length):
        circuit.h(qubit)

    # Measure all qubits
    circuit.measure(
        range(bit_length),
        range(bit_length)
    )

    # Run simulator
    simulator = AerSimulator()

    job = simulator.run(
        circuit,
        shots=1,
        memory=True
    )

    result = job.result()

    # Get generated binary sequence
    bits = result.get_memory(circuit)[0]

    # Remove any register separators
    bits = bits.replace(" ", "")

    st.session_state.random_bits = bits

# Display generated bits
if st.session_state.random_bits is not None:

    st.subheader("✨ Your Quantum Random Bits")

    st.code(
        st.session_state.random_bits,
        language="text"
    )

    st.metric(
        "Total Bits Generated",
        len(st.session_state.random_bits)
    )


# Probability Chart
if total > 0:

    st.subheader("📈 Result Distribution")

    chart_data = pd.DataFrame({
        "Outcome": ["Heads", "Tails"],
        "Count": [
            st.session_state.heads,
            st.session_state.tails
        ]
    })

    st.bar_chart(
        chart_data,
        x="Outcome",
        y="Count"
    )

# Quantum Probability Analyzer
st.divider()

st.header("📊 Quantum Probability Analyzer")

st.write(
    "Understand the probability behind quantum measurements."
)

st.subheader("Theoretical Probability")

col1, col2 = st.columns(2)

with col1:
    st.metric("Probability of 0 (Heads)", "50%")

with col2:
    st.metric("Probability of 1 (Tails)", "50%")

st.subheader("Experimental Probability")

total_flips = st.session_state.heads + st.session_state.tails

if total_flips > 0:

    heads_percent = (
        st.session_state.heads / total_flips
    ) * 100

    tails_percent = (
        st.session_state.tails / total_flips
    ) * 100

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Observed Heads", f"{heads_percent:.2f}%")

    with col2:
        st.metric("Observed Tails", f"{tails_percent:.2f}%")

    probability_data = pd.DataFrame({
        "Outcome": ["Heads", "Tails"],
        "Theoretical": [50, 50],
        "Experimental": [heads_percent, tails_percent]
    })

    st.bar_chart(
        probability_data,
        x="Outcome",
        y=["Theoretical", "Experimental"]
    )

else:
    st.info("Flip the quantum coin to see experimental probabilities.")

st.subheader("🧠 How does it work?")

st.markdown("""
- A qubit starts in the state **|0⟩**.
- The Hadamard gate creates an equal superposition.
- Measurement gives either **0 or 1**.
- Each outcome has a theoretical probability of **50%**.

**Remember:** Experimental results may differ from 50/50,
especially when the number of flips is small.
""")

# Quantum Statistics Dashboard
st.divider()

st.header("🌌 Quantum Statistics Dashboard")

dashboard_total = st.session_state.heads + st.session_state.tails

if dashboard_total > 0:

    heads_percentage = (st.session_state.heads / dashboard_total) * 100
    tails_percentage = (st.session_state.tails / dashboard_total) * 100

    if st.session_state.heads > st.session_state.tails:
        frequent_outcome = "HEADS"
    elif st.session_state.tails > st.session_state.heads:
        frequent_outcome = "TAILS"
    else:
        frequent_outcome = "TIE"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Experiments", dashboard_total)

    with col2:
        st.metric("Heads", f"{heads_percentage:.2f}%")

    with col3:
        st.metric("Tails", f"{tails_percentage:.2f}%")

    with col4:
        st.metric("Most Frequent", frequent_outcome)

    st.subheader("📊 Live Outcome Distribution")

    st.write("Heads")
    st.progress(st.session_state.heads / dashboard_total)

    st.write("Tails")
    st.progress(st.session_state.tails / dashboard_total)

else:
    st.info("Perform quantum coin flips to see your dashboard.")

# Qubit State Visualizer
st.divider()

st.header("🧿 Qubit State Visualizer")

st.write(
    "Explore how quantum gates change the state "
    "of a single qubit using a Bloch Sphere."
)

# Select quantum gate
gate_choice = st.selectbox(
    "Choose a quantum gate:",
    [
        "Initial State",
        "X Gate",
        "Y Gate",
        "Z Gate",
        "Hadamard (H) Gate"
    ]
)

# Create a one-qubit circuit
qubit_circuit = QuantumCircuit(1)

# Apply selected gate
if gate_choice == "X Gate":
    qubit_circuit.x(0)

elif gate_choice == "Y Gate":
    qubit_circuit.y(0)

elif gate_choice == "Z Gate":
    qubit_circuit.z(0)

elif gate_choice == "Hadamard (H) Gate":
    qubit_circuit.h(0)

# Calculate quantum state
qubit_state = Statevector.from_instruction(qubit_circuit)

# Display circuit
st.subheader("⚛️ Quantum Circuit")
st.code(str(qubit_circuit.draw()))

# Display state vector
st.subheader("📊 Qubit State")
st.code(str(qubit_state))

# Display Bloch Sphere
st.subheader("🌐 Bloch Sphere")
bloch_figure = plot_bloch_multivector(
    qubit_state,
    figsize=(4, 4)
)

st.pyplot(bloch_figure, use_container_width=False)

# Quantum Gate Playground
st.divider()

st.header("🎮 Quantum Gate Playground")

st.write(
    "Experiment with quantum gates and observe "
    "how they transform a qubit."
)

gate_options = [
    "No Gate",
    "X Gate",
    "Y Gate",
    "Z Gate",
    "Hadamard (H) Gate"
]

col1, col2 = st.columns(2)

with col1:
    first_gate = st.selectbox(
        "Choose First Gate:",
        gate_options,
        key="playground_first"
    )

with col2:
    second_gate = st.selectbox(
        "Choose Second Gate:",
        gate_options,
        key="playground_second"
    )

# Create quantum circuit
playground_circuit = QuantumCircuit(1)

# Apply first gate
if first_gate == "X Gate":
    playground_circuit.x(0)
elif first_gate == "Y Gate":
    playground_circuit.y(0)
elif first_gate == "Z Gate":
    playground_circuit.z(0)
elif first_gate == "Hadamard (H) Gate":
    playground_circuit.h(0)

# Apply second gate
if second_gate == "X Gate":
    playground_circuit.x(0)
elif second_gate == "Y Gate":
    playground_circuit.y(0)
elif second_gate == "Z Gate":
    playground_circuit.z(0)
elif second_gate == "Hadamard (H) Gate":
    playground_circuit.h(0)

# Calculate final state
playground_state = Statevector.from_instruction(
    playground_circuit
)

st.subheader("⚛️ Your Quantum Circuit")

playground_drawing = playground_circuit.draw(
    output="mpl",
    style="iqp"
)

playground_drawing.set_size_inches(5, 2)

st.pyplot(
    playground_drawing,
    use_container_width=False
)

# Display final state
st.subheader("📊 Final Qubit State")

st.code(str(playground_state))

# Measurement probabilities
probabilities = playground_state.probabilities_dict()

probability_data = pd.DataFrame({
    "Outcome": ["0", "1"],
    "Probability": [
        probabilities.get("0", 0) * 100,
        probabilities.get("1", 0) * 100
    ]
})

st.subheader("📈 Measurement Probabilities")

st.bar_chart(
    probability_data,
    x="Outcome",
    y="Probability"
)

# Bloch Sphere
st.subheader("🌐 Final Bloch Sphere")

playground_bloch = plot_bloch_multivector(
    playground_state,
    figsize=(4, 4)
)

st.pyplot(
    playground_bloch,
    use_container_width=False
)



# Experiment History
st.divider()

st.header("📜 Quantum Experiment History")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    st.dataframe(history_df, use_container_width=True)

    csv_data = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Experiment History",
        data=csv_data,
        file_name="quantum_experiment_history.csv",
        mime="text/csv"
    )

else:
    st.info("Flip the quantum coin to build your experiment history.")


# Reset button
if st.button("🔄 Reset Statistics"):

    st.session_state.heads = 0
    st.session_state.tails = 0
    st.session_state.result = None
    st.session_state.history = []
    st.rerun()

