import streamlit as st
from model import generate_caption
from PIL import Image
import os
import random

st.title("Instagram-Style Fashion Caption Generator")
st.write("Upload a fashion image and get a catchy Instagram caption!")

# Upload image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg","jpeg","png"])

def instagramify_caption(base_caption):
    emojis = ["👗", "✨", "💃", "👜", "👠", "🌸"]
    hashtags = ["#OOTD", "#Fashion", "#Style", "#Trendy", "#LookBook", "#InstaFashion"]
    phrases = ["Feeling fab today!", "Style goals 😍", "Outfit of the day!"]
    
    emoji = random.choice(emojis)
    hashtag = " ".join(random.sample(hashtags, 3))
    phrase = random.choice(phrases)
    
    insta_caption = f"{base_caption} {emoji}\n{phrase}\n{hashtag}"
    return insta_caption

if uploaded_file is not None:
    # Save uploaded image
    save_path = os.path.join("images", uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Show uploaded image
    image = Image.open(save_path)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    # Generate base caption
    st.write("Generating caption...")
    base_caption = generate_caption(save_path)
    
    # Convert to Instagram style
    insta_caption = instagramify_caption(base_caption)
    st.success(insta_caption)
