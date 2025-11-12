import streamlit as st

st.title("💰 EMI Calculator")

# Input fields
principal = st.number_input("Enter principal amount (₹)", min_value=0.0)
tenure = st.number_input("Enter tenure period (in years)", min_value=0.0)
rateOfInterest = st.number_input("Enter annual rate of interest (%)", min_value=0.0)

# Calculate when user clicks the button
if st.button('Calculate EMI'):
    if principal > 0 and tenure > 0 and rateOfInterest > 0:
        # Convert annual interest rate to monthly decimal
        monthly_roi = rateOfInterest / (12 * 100)
        tenure_in_months = tenure * 12
        
        # EMI formula
        emi = principal * monthly_roi * ((1 + monthly_roi) ** tenure_in_months) / (((1 + monthly_roi) ** tenure_in_months) - 1)
        
        # Total payment and interest
        total_payment = emi * tenure_in_months
        total_interest = total_payment - principal

        # Display results
        st.success(f"Your Monthly EMI: ₹{emi:,.2f}")
        st.info(f"Total Interest Payable: ₹{total_interest:,.2f}")
        st.write(f"Total Payment (Principal + Interest): ₹{total_payment:,.2f}")
    else:
        st.warning("Please enter all values greater than zero.")
