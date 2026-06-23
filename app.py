import streamlit as st

st.set_page_config(page_title="AI Plant Disease Detection")

st.title("🌱 AI Plant Disease Detection System")

plant = st.selectbox(
    "Select Plant",
    ["Tomato", "Potato", "Rice", "Cotton"]
)

symptoms = st.text_area(
    "Enter Symptoms (Example: yellow leaves, brown spots)"
)

if st.button("Detect Disease"):

    st.subheader("Detection Result")

    symptoms = symptoms.lower()

    if "yellow" in symptoms:
        disease = "Leaf Yellowing Disease"
        solution = "Use nitrogen-rich fertilizer and proper irrigation."

    elif "brown" in symptoms:
        disease = "Leaf Spot Disease"
        solution = "Apply recommended fungicide."

    elif "dry" in symptoms:
        disease = "Wilt Disease"
        solution = "Maintain soil moisture and remove infected plants."

    else:
        disease = "Healthy Plant"
        solution = "Continue regular monitoring."

    st.success(f"Disease Detected: {disease}")

    st.subheader("Recommended Solution")
    st.write(solution)

    st.subheader("Prevention Tips")
    st.write("• Monitor plants regularly")
    st.write("• Use quality seeds")
    st.write("• Maintain proper irrigation")
    st.write("• Apply fertilizers as recommended")

st.markdown("---")
st.caption("Developed using Python & Streamlit")