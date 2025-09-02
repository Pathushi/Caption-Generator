import streamlit as st
from model import generate_caption
from PIL import Image
import os
import random

# Page configuration
st.set_page_config(
    page_title="Insta Caption Generator",
    page_icon="📸",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Sidebar
st.sidebar.title("About")
st.sidebar.info(
    """
    This app generates catchy Instagram-style captions for any photo!  
    Upload your image and get a caption with emojis and hashtags.
    """
)

# Title
st.markdown(
    "<h1 style='text-align: center; color: #FF4B4B;'>📸 Insta Caption Generator</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align: center; color: gray;'>Upload any photo and get a catchy caption!</p>",
    unsafe_allow_html=True,
)

# File upload
uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"], key="file_uploader")


# Caption flair
def instagramify_caption(base_caption):
    emojis = ["😊", "🌟", "📸", "❤️", "🔥", "🌈", "🌸", "🎉", "✨"]
    hashtags = [
        "#InstaGood",
        "#PhotoOfTheDay",
        "#LoveIt",
        "#IGDaily",
        "#PicOfTheDay",
        "#Vibes",
        "#DailyCapture",
    ]
    phrases = [
        "Feeling amazing!",
        "Love this moment 😍",
        "Life is beautiful!",
        "Captured perfectly!",
    ]

    emoji = random.choice(emojis)
    hashtag = " ".join(random.sample(hashtags, 3))
    phrase = random.choice(phrases)

    insta_caption = f"{base_caption} {emoji}\n{phrase}\n{hashtag}"
    return insta_caption


# When a file is uploaded
if uploaded_file is not None:
    save_path = os.path.join("images", uploaded_file.name)
    os.makedirs("images", exist_ok=True)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Display image in a nice container
    st.markdown("### Uploaded Image")
    st.image(save_path, use_column_width=True, caption="Your uploaded photo")

    # Button to generate caption
    if st.button("✨ Generate Caption ✨"):
        with st.spinner("Generating your Instagram caption..."):
            base_caption = generate_caption(save_path)
            insta_caption = instagramify_caption(base_caption)

        # Display caption in styled box
        st.markdown(
            "<h3 style='color:#FF4B4B;'>Your Instagram Caption:</h3>",
            unsafe_allow_html=True,
        )
        st.success(insta_caption)
        st.balloons()
