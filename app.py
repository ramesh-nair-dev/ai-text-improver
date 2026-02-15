import streamlit as st
from services.ai_service import improve_text

# Set up the Streamlit app
st.set_page_config(page_title="AI Text Improver")
st.title("AI Text Improver")
st.caption("Improve clarity, tone, and quality of your writing instantly.")

# Input area for the user to enter text
text = st.text_area("Enter your text")
st.caption(f"Characters: {len(text)}")

# Dropdown to select improvement style
style = st.selectbox(
    "Choose improvement style",
    ["Professional", "Friendly", "Short", "Detailed"]
)

# Button to trigger text improvement
if st.button("Improve Text"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        with st.spinner("Improving your text..."):
            improved = improve_text(text, style)

        # Clean output (only improved text)
        st.text_area(
            label="",
            value=improved,
            height=200
        )
