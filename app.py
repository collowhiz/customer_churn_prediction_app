import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Feature order (must match training data)
model_columns = ['Monthly Charges', 'Total Charges', 'CLTV', 'Tenure Months', 'Contract', 
                 'Online Security', 'Payment Method', 'Tech Support', 'Internet Service', 'Dependents', 
                 'Device Protection', 'Partner', 'Paperless Billing', 'Multiple Lines', 'Gender']

# Encoding maps (match training)
contract_map = {'Month-to-month': 0, 'One year': 1, 'Two year': 2}
yes_no_map = {'No': 0, 'Yes': 1}
yes_no_service_map = {'No': 0, 'Yes': 1, 'No internet service': 2, 'No phone service': 2}
payment_method_map = {
    'Electronic check': 0,
    'Mailed check': 1,
    'Bank transfer (automatic)': 2,
    'Credit card (automatic)': 3
}
internet_service_map = {'No': 0, 'DSL': 1, 'Fiber optic': 2}
gender_map = {'Female': 0, 'Male': 1}

# App UI
st.title("📊 Customer Churn Prediction App")
st.markdown("Enter customer details below:")

# Numerical Inputs
monthly_charges = st.number_input("Monthly Charges")
total_charges = st.number_input("Total Charges")
cltv = st.number_input("CLTV")
tenure_months = st.number_input("Tenure Months")

# Categorical Inputs
contract = st.selectbox("Contract", list(contract_map.keys()))
online_security = st.selectbox("Online Security", list(yes_no_service_map.keys()))
payment_method = st.selectbox("Payment Method", list(payment_method_map.keys()))
tech_support = st.selectbox("Tech Support", list(yes_no_service_map.keys()))
internet_service = st.selectbox("Internet Service", list(internet_service_map.keys()))
dependents = st.selectbox("Dependents", list(yes_no_map.keys()))
device_protection = st.selectbox("Device Protection", list(yes_no_service_map.keys()))
partner = st.selectbox("Partner", list(yes_no_map.keys()))
paperless_billing = st.selectbox("Paperless Billing", list(yes_no_map.keys()))
multiple_lines = st.selectbox("Multiple Lines", list(yes_no_service_map.keys()))
gender = st.selectbox("Gender", list(gender_map.keys()))

# Encode categorical values
user_input = [
    monthly_charges,
    total_charges,
    cltv,
    tenure_months,
    contract_map[contract],
    yes_no_service_map[online_security],
    payment_method_map[payment_method],
    yes_no_service_map[tech_support],
    internet_service_map[internet_service],
    yes_no_map[dependents],
    yes_no_service_map[device_protection],
    yes_no_map[partner],
    yes_no_map[paperless_billing],
    yes_no_service_map[multiple_lines],
    gender_map[gender]
]

# Predict button
if st.button("Predict"):
    try:
        input_df = pd.DataFrame([user_input], columns=model_columns)
        prediction = model.predict(input_df)[0]

        if prediction == 1:
            st.warning("⚠️ Based on the data provided, this customer is **likely to churn**. You may want to take proactive steps to retain them.")
        else:
            st.success("✅ Good news! This customer is **not likely to churn** at this time.")

    except Exception as e:
        st.error(f"❌ Error during prediction: {e}")

