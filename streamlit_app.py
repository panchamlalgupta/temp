# File name: streamlit_app.py   (or app.py — both work)

import streamlit as st

# Page title and icon
st.set_page_config(page_title="Average Calculator", page_icon="Calculator")

# Big title
st.title("Calculator: Average of Two Numbers")
st.markdown("### Enter any two numbers and get their average instantly!")

# Create two columns for nice layout
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("First number", value=0.0, step=0.01, format="%.4f")

with col2:
    num2 = st.number_input("Second number", value=0.0, step=0.01, format="%.4f")

# Calculate average
average = (num1 + num2) / 2

# Show result with nice formatting
st.divider()
st.subheader("Result")
st.metric(label="Average", value=f"{average:.4f}")

# Bonus: Show the math
with st.expander("Show calculation details"):
    st.write(f"({num1} + {num2}) ÷ 2 = {average}")

# Fun message
if average > 100:
    st.balloons()
    st.success("Wow! That's a big average!")
elif average < 0:
    st.snow()
    st.warning("Negative average? Interesting!")
