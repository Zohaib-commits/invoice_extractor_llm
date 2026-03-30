# Q&A Chatbot
#from langchain.llms import OpenAI

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.

import streamlit as st
import os
import pathlib
import textwrap
from PIL import Image
import html


import google.generativeai as genai

# Configure generative AI client from env or show friendly message if missing
_api_key = os.getenv("GOOGLE_API_KEY")
CREDENTIALS_MISSING = False
if _api_key:
    genai.configure(api_key=_api_key)
else:
    _sa = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if _sa and os.path.exists(_sa):
        # Service account file provided; allow google.auth to discover it.
        pass
    else:
        msg = (
            "No Google credentials found. Set the environment variable "
            "'GOOGLE_API_KEY' to an API key, or set 'GOOGLE_APPLICATION_CREDENTIALS' "
            "to a service account JSON path, or run 'gcloud auth application-default login'."
        )
        # Avoid showing warnings in the frontend; print to console instead
        try:
            print(msg)
        except Exception:
            pass
        CREDENTIALS_MISSING = True

## Function to load OpenAI model and get respones

def get_gemini_response(input,image,prompt):
    if CREDENTIALS_MISSING:
        raise RuntimeError(
            "Missing Google credentials. Set GOOGLE_API_KEY or GOOGLE_APPLICATION_CREDENTIALS."
        )
    model = genai.GenerativeModel("gemini-flash-latest")
    response = model.generate_content([input,image[0],prompt])
    return response.text
    

def input_image_setup(uploaded_file):
    # Check if a file has been uploaded
    if uploaded_file is not None:
        # Read the file into bytes
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type,  # Get the mime type of the uploaded file
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")


##initialize our streamlit app

st.set_page_config(page_title="Gemini Image Demo")

# Page styling: purple modern gradient and high-contrast cards
_css = """
<style>
    .stApp {
        background: linear-gradient(135deg, #2b0b3a 0%, #5b21b6 45%, #8a6bff 100%);
        color-scheme: dark;
    }
    .card {
        background: rgba(7, 10, 18, 0.52);
        padding: 20px;
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.06);
        box-shadow: 0 10px 40px rgba(11, 8, 30, 0.45);
        margin-bottom: 14px;
    }
    .question { font-weight:700; color:#f3e8ff; margin-bottom:6px; font-size:16px; }
    .answer { color:#eef2ff; white-space:pre-wrap; font-size:14px; }
    .caption { color:#d6ccff; font-size:13px; }
    /* ensure headers are visible */
    .stHeader, .stMarkdown h1, .stMarkdown h2 { color: #ffffff !important; }
    /* reduce widget background glare */
    .css-1d391kg, .css-1offfwp { background: transparent !important; }
</style>
"""
try:
        st.markdown(_css, unsafe_allow_html=True)
except Exception:
        pass

st.header("Gemini Application")
input=st.text_input("Input Prompt: ",key="input")

# Place the submit button visually below the input field. When clicked,
# set a session flag so the actual processing can occur after the uploader
# widget (which is declared below) to avoid referencing an undefined variable.
if st.button("Tell me about the image", key="tell_btn_top"):
    st.session_state["tell_clicked"] = True

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image=""   
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", width=600)

input_prompt = """
               You are an expert in understanding invoices.
               You will receive input images as invoices &
               you will have to answer questions based on the input image
               """

## If ask button is clicked (process after uploader)

if st.session_state.get("tell_clicked", False):
    # reset the flag so subsequent runs don't auto-retrigger
    st.session_state["tell_clicked"] = False

    if uploaded_file is None:
        st.info("Please upload an image before clicking the button.")
    else:
        image_data = input_image_setup(uploaded_file)
        response = get_gemini_response(input_prompt, image_data, input)

        # Layout results: image on left, question+answer on right
        left, right = st.columns([1, 1.2])

        with left:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.image(image, width=350)
            st.markdown("<div class='caption'>Uploaded image</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with right:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("<div class='question'>Your question</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='answer'>{html.escape(str(input))}</div>", unsafe_allow_html=True)
            st.write("---")
            st.markdown("<div class='question'>Model response</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='answer'>{html.escape(str(response))}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)