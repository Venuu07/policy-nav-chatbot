import streamlit as st
import time
import ollama
import pytesseract
from PIL import Image

# --- Page Configuration ---
st.set_page_config(
    page_title="Venu's ChatGPT",
    page_icon="🤖",
    layout="wide"
)

# --- Function to Load CSS ---
def load_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.error(f"CSS file '{file_name}' not found. Please ensure it's in the same directory as the app.py file.")

load_css("styles.css")

# --- App Title and Session State ---
st.title("🤖 Venu's ChatGPT")
st.caption("Powered by Ollama, Gemma, and Tesseract")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "active_chat_index" not in st.session_state:
    st.session_state.active_chat_index = -1
if "last_processed_file_id" not in st.session_state:
    st.session_state.last_processed_file_id = None
# --- BUG FIX 2: Add a key to force-reset the file uploader ---
if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

# --- UPGRADED Bot Response Function with a more robust prompt ---
def get_bot_response(messages):
    """Generates a response from the Ollama model using the conversation history."""
    try:
        stream = ollama.chat(
            model='gemma:2b',
            messages=messages,
            stream=True
        )
        for chunk in stream:
            yield chunk['message']['content']
    except Exception as e:
        yield f"An error occurred: {e}"

# --- Sidebar: Chat History (with the bug fix) ---
with st.sidebar:
    st.header("Chat History")
    search_query = st.sidebar.text_input("Search history", key="search_bar")

    if st.button("➕ New Chat"):
        st.session_state.active_chat_index = -1
        st.session_state.last_processed_file_id = None
        # --- BUG FIX 2: Increment the key to reset the file uploader ---
        st.session_state.uploader_key += 1
        st.rerun()

    st.write("---")

    if not st.session_state.chat_history:
        st.write("No conversations yet.")
    else:
        for i, chat in reversed(list(enumerate(st.session_state.chat_history))):
            if search_query.lower() in chat["title"].lower():
                if st.button(chat["title"], key=f"chat_{i}"):
                    st.session_state.active_chat_index = i
                    st.session_state.last_processed_file_id = None
                    # --- BUG FIX 2: Increment the key to reset the file uploader ---
                    st.session_state.uploader_key += 1
                    st.rerun()

# --- Main Chat Container ---
chat_container = st.container()
with chat_container:
    st.markdown('<div class="chat-history">', unsafe_allow_html=True)
    if st.session_state.active_chat_index == -1:
        messages_to_display = [{"role": "assistant", "content": "Hello! How can I help you today?"}]
    else:
        messages_to_display = st.session_state.chat_history[st.session_state.active_chat_index]["messages"]

    for msg in messages_to_display:
        if msg["role"] == "system":
            continue
        with st.chat_message(msg["role"]):
            if msg.get("image"):
                st.image(msg["image"], width=250)
            if msg.get("content"):
                st.markdown(msg["content"])
    st.markdown('</div>', unsafe_allow_html=True)

# --- Fixed Input Bar at Bottom ---
st.markdown('<div class="input-bar-container">', unsafe_allow_html=True)
col1, col2 = st.columns([1, 10])
with col1:
    # --- BUG FIX 2: Use the dynamic key for the file uploader ---
    uploaded_image = st.file_uploader("Upload Image", label_visibility="collapsed", type=["jpg", "jpeg", "png"], key=f"file_uploader_{st.session_state.uploader_key}")
with col2:
    prompt = st.chat_input("What would you like to say?")
st.markdown('</div>', unsafe_allow_html=True)


# --- LOGIC TO HANDLE IMAGE UPLOAD ---
if uploaded_image is not None and uploaded_image.file_id != st.session_state.last_processed_file_id:
    with st.spinner("Reading image..."):
        image_bytes = uploaded_image.getvalue()
        image = Image.open(uploaded_image)
        extracted_text = pytesseract.image_to_string(image)
        
    st.session_state.last_processed_file_id = uploaded_image.file_id
    
    # --- BUG FIX 1: Create a highly explicit system prompt ---
    system_message = {
        "role": "system",
        "content": f"You are an expert AI assistant. The user has provided an image, and the text from that image has been extracted. Your primary and only source of information for this conversation is the following text. Do not use any external knowledge. \n\n--- IMAGE CONTEXT ---\n{extracted_text}\n--- END OF CONTEXT ---"
    }
    
    # The user message is now just the image and a simple caption
    user_message = {
        "role": "user",
        "image": image_bytes,
        "content": f"**Analyzed `{uploaded_image.name}`**. What would you like to know about this text?"
    }
    
    new_chat_title = f"OCR Analysis ({time.strftime('%H:%M')})"
    # The new chat starts with the hidden system prompt
    new_chat = {"title": new_chat_title, "messages": [system_message, user_message]}
    
    st.session_state.chat_history.append(new_chat)
    st.session_state.active_chat_index = len(st.session_state.chat_history) - 1
    st.rerun()

# --- LOGIC TO HANDLE TEXT PROMPT ---
if prompt:
    if st.session_state.active_chat_index == -1:
        timestamp = time.strftime("%H:%M")
        new_chat_title = f"{prompt[:25]}... ({timestamp})"
        new_chat = {"title": new_chat_title, "messages": [{"role": "user", "content": prompt}]}
        st.session_state.chat_history.append(new_chat)
        st.session_state.active_chat_index = len(st.session_state.chat_history) - 1
    else:
        st.session_state.chat_history[st.session_state.active_chat_index]["messages"].append(
            {"role": "user", "content": prompt}
        )
        
    current_chat_messages = st.session_state.chat_history[st.session_state.active_chat_index]["messages"]
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response_content = st.write_stream(get_bot_response(current_chat_messages))
            
    current_chat_messages.append({"role": "assistant", "content": response_content})
    st.rerun()