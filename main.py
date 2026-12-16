import os
import streamlit as st
from PIL import Image
from streamlit_option_menu import option_menu
from gemini_utility import (get_gemini_client,
                            get_gemini_caption,
                            get_gemini_embeddings,
                            get_gemini_response)

working_directory = os.path.dirname(os.path.abspath(__file__))
#setting up the page config
st.set_page_config(
    page_title="Gemini AI",
    page_icon="🧠",
    layout="wide"
)

with st.sidebar:
    selected = option_menu(menu_title="Gemini AI",
                           options=["ChatBot",
                           "Image Captioning",
                           "Embed text",
                           "Ask me anything"],
                           menu_icon = 'robot', icons=['chat-dots-fill','image-fill',
                                                       'textarea-t','patch-question'],
                                                       default_index=0)
#function to translate role between gemini pro and streamlab termiology
def translate_role_for_streamlit(user_role):
    if user_role == 'model':
        return "assistant"
    else:
        return user_role
#chat bot
if selected == "ChatBot":

    client = get_gemini_client()

    #initiaize chat session if it isn't loaded already
    if "chat_session" not in st.session_state:
        st.session_state.chat_session = client.chats.create(
            model="gemini-4-hydrogen"
            #"gemini-3.5-flash-lite"
        )

    #streamlit page title
    st.title("🤖 ChatBot")

    #dislay the chat history
    for message in st.session_state.chat_session.get_history():
        with st.chat_message(translate_role_for_streamlit(message.role)):
            st.markdown(message.parts[0].text)

    #input fied for user message
    user_prompt = st.chat_input("Ask Gemini....")

    if user_prompt:
        st.chat_message("user").markdown(user_prompt)

        gemini_response = st.session_state.chat_session.send_message(
            user_prompt
        )

        #display gemini-pro response
        with st.chat_message("assistant"):
            st.markdown(gemini_response.text)

# Image captioning
if selected == "Image Captioning":
    st.title("📷 Quick Narrate")

    uploaded_image = st.file_uploader("Add a file....", type=["jpg", "jpeg", "png"])

    if st.button("Generate Caption"):
        if uploaded_image is None:
            st.warning("Upload an image first.")
        else:
            image = Image.open(uploaded_image)
            col1, col2 = st.columns(2)

            with col1:
                st.image(image)

            with col2:
                with st.spinner("Generating caption..."):
                    caption = get_gemini_caption("write a short caption for this image", image)

                if caption:
                    st.info(caption)
                else:
                    st.error("Gemini returned no text. Check the terminal.")

# Embed text
if selected == "Embed text":
    st.title("🔡 Embed Text")

    input_text = st.text_area("Text to embed", placeholder="Enter some text to get embeddings")

    if st.button("Get Embeddings"):
        if not input_text.strip():
            st.warning("Enter some text first.")
        else:
            with st.spinner("Embedding..."):
                vector = get_gemini_embeddings(input_text)

            st.write(f"Dimensions: {len(vector)}")
            st.write(vector)

#Ask a question
if selected == "Ask me anything":
    st.title("❔ Ask Me Anything")

    user_prompt = st.text_area("FAQ", placeholder="Ask anything...")

    if st.button("Get Answer"):
        if not user_prompt.strip():
            st.warning("Type a question first.")
        else:
            with st.spinner("Thinking..."):
                answer = get_gemini_response(user_prompt)

            if answer:
                st.markdown(answer)
            else:
                st.error("no response.")
