import streamlit as st
import random

# Page config
st.set_page_config(page_title="Electronics Learning Tool", page_icon="⚡")

st.title("Electronics Learning Tool ")
st.write("### Voltage Divider Interactive Quiz")

# Initialize session variables
if "question" not in st.session_state:
    st.session_state.score = 0
    st.session_state.total = 0

    vin = random.randint(5, 20)
    r1 = random.choice([1000, 2000, 3300, 4700])
    r2 = random.choice([1000, 2200, 3300, 5600])

    st.session_state.question = (vin, r1, r2)

# Load question
vin, r1, r2 = st.session_state.question

# Display values
st.subheader("🔹 Given Circuit Values")
st.write(f"Input Voltage (Vin): **{vin} V**")
st.write(f"Resistance R1: **{r1} Ω**")
st.write(f"Resistance R2: **{r2} Ω**")

# Calculate correct answer
vout = vin * (r2 / (r1 + r2))

st.write("---")

# User input
st.subheader("Task")
st.write("Calculate the voltage across R2")

user_input = st.number_input("Enter your answer (Volts)", key="input")

# Check answer
if st.button("Check Answer"):
    st.session_state.total += 1

    if abs(user_input - vout) < 0.1:
        st.success("Correct! ✅")
        st.session_state.score += 1
    else:
        st.error(f"Incorrect ❌ Correct answer: {vout:.2f} V")

# Show score
st.write(f"### 🧠 Score: {st.session_state.score} / {st.session_state.total}")

# Show solution
with st.expander("📖 Show Step-by-Step Solution"):
    st.write("Formula:")
    st.latex(r"V_{out} = V_{in} \times \frac{R2}{R1 + R2}")

    st.write("Substitute values:")
    st.latex(f"V_{{out}} = {vin} \\times \\frac{{{r2}}}{{{r1} + {r2}}}")

    st.write(f"Final Answer: **{vout:.2f} V**")

# Generate new question
if st.button("🔄 Generate New Question"):
    vin = random.randint(5, 20)
    r1 = random.choice([1000, 2000, 3300, 4700])
    r2 = random.choice([1000, 2200, 3300, 5600])

    st.session_state.question = (vin, r1, r2)
    st.rerun()

st.write("---")
st.info("This tool simulates an AI-assisted electronics learning system with quiz-based interaction.")