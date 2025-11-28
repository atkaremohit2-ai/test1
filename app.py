import streamlit as st

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

st.title("Simple Interest Calculator")

st.write("Enter the details below to calculate simple interest.")

principal = st.number_input("Principal Amount", min_value=0.0, value=1000.0)
rate = st.number_input("Rate of Interest (% per year)", min_value=0.0, value=5.0)
time = st.number_input("Time (years)", min_value=0.0, value=1.0)

if st.button("Calculate"):
    interest = calculate_simple_interest(principal, rate, time)
    st.success(f"Simple Interest: {interest}")

st.markdown(
    """
    ## Deployment Instructions (Streamlit Cloud)
    
    1. Create a GitHub repository and add this file as `app.py`.
    2. Go to https://share.streamlit.io.
    3. Connect your GitHub account.
    4. Select your repository and choose `app.py` as the entrypoint.
    5. Deploy the app.
    
    You're all set!
    """
)
