import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import numpy as np

# Load model
model = load_model("model/plant_model.h5")

classes = [
    "Healthy",
    "Tomato_Early_Blight",
    "Tomato_Late_Blight"
]

st.title("🌿 Plant Disease Detection")

uploaded_file = st.file_uploader(
    "Upload Plant Leaf Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_container_width=True)

    img = img.resize((128, 128))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    class_name = classes[np.argmax(prediction)]
    confidence = np.max(prediction) * 100

    st.success(f"Disease: {class_name}")
    st.info(f"Confidence: {confidence:.2f}%")