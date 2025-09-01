import streamlit as st
from model import generate_caption
from PIL import Image
import os

st.title("Fashion Image Caption Generator")
st.write("Upload an image of an outfit and get a caption!")

# Upload image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg","jpeg","png"])

if uploaded_file is not None:
    # Save uploaded image to folder
    save_path = os.path.join("images", uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Show uploaded image
    image = Image.open(save_path)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    # Generate caption
    st.write("Generating caption...")
    caption = generate_caption(save_path)
    st.success(f"Caption: {caption}")
