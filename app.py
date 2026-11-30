import streamlit as st
from PIL import Image
from gemini_bot import get_gemini_response

# 1. Page Configuration
st.set_page_config(
    page_title="Vision Chat - Gemini 3.6", 
    layout="wide", 
    page_icon="🌠"
)

st.title("🌠 Vision Chat (Gemini 3.6 Flash)")
st.markdown("Upload your images in the sidebar and chat with them here.")

# 2. Sidebar for Settings & Image Upload (Different Layout)
with st.sidebar:
    st.header("⚙️ Settings & Uploads")
    st.success("Active Model: `gemini-3.6-flash`")
    
    st.markdown("### 📷 Image Input")
    uploaded_file = st.file_uploader(
        "Upload an image for analysis", 
        type=["png", "jpg", "jpeg", "webp"]
    )
    
    image = None
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Current Image Ready", use_container_width=True)
        
    st.markdown("---")
    if st.button("🧹 Clear Chat History", type="primary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# 3. Main Chat Area
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render history
for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "🌠"
    with st.chat_message(message["role"], avatar=avatar):
        if message.get("image") is not None:
            # Display thumbnail of image if it was sent with this message
            st.image(message["image"], width=150) 
        st.markdown(message["content"])

# 4. Chat Input & Processing
prompt = st.chat_input("Type your message to Gemini 3.6 Flash...")

if prompt:
    # Save and show user message
    user_message = {"role": "user", "content": prompt, "image": image}
    st.session_state.messages.append(user_message)
    
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)
        if image is not None:
            st.image(image, width=150)
            
    # Fetch and show bot response
    with st.chat_message("assistant", avatar="🌠"):
        with st.spinner("Gemini 3.6 Flash is typing..."):
            try:
                # Prepare history for backend
                history = [
                    {"role": m["role"], "content": m["content"]} 
                    for m in st.session_state.messages[:-1]
                ]
                # Get response
                answer = get_gemini_response(prompt, image, history)
                
                # Display and save
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer, "image": None}
                )
            except Exception as e:
                st.error(f"Error connecting to Gemini: {e}")