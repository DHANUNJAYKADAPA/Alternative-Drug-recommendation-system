# app.py
import streamlit as st
import joblib
import os

# Load mapping
mapping_path = "disease_medicine_map.pkl"
if not os.path.exists(mapping_path):
    st.error(f"Mapping file not found. Run train_model.py first to create {mapping_path}")
    st.stop()

disease_map = joblib.load(mapping_path)

st.set_page_config(page_title="Alternative Medicine Recommender", layout="centered")
st.title("💊 Alternative Medicine Recommender")

st.write("Enter a disease to see prescribed medicines, alternatives, and side effects.")

# User input
disease_input = st.text_input("Enter disease:")

if disease_input:
    if disease_input in disease_map:
        st.subheader(f"Medicines for '{disease_input}'")
        for item in disease_map[disease_input]:
            st.write(f"**Prescribed Medicine:** {item['medicine']}")
            if item['substitutes']:
                st.write("**Alternative Medicines:**", ", ".join(item['substitutes']))
            if item['side_effects']:
                st.write("**Side Effects:**", ", ".join(item['side_effects']))
            st.write("---")
    else:
        st.warning("No medicines found for this disease.")
