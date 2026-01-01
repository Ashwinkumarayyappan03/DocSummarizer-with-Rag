import streamlit as st
from src.core.loader import load_document
from src.core.models import load_model, generate_summary

# Page Config
st.set_page_config(page_title="DocSummarizer Pro", layout="wide", initial_sidebar_state="expanded")

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stTextArea textarea {
        background-color: #262730;
        color: #ffffff;
    }
    .css-1d391kg {
        padding-top: 1rem;
    }
    /* Stylish Headers */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
    }
    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #4b6cb7 0%, #182848 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("📄 DocSummarizer Pro")
    st.caption("Advanced AI Document Intelligence with Multi-Model Support")

    # --- Sidebar ---
    with st.sidebar:
        st.header("🎮 Control Center")
        
        # Model Selection
        selected_model = st.selectbox(
            "Select AI Model",
            [
                "BART (General Summarization)", 
                "Flan-T5 (Instruction/Instruct)", 
                "Pegasus (Abstractive)",
                "RoBERTa (Precise QA/Extraction)"
            ]
        )
        
        st.divider()
        st.subheader("⚙️ Parameters")
        min_len = st.slider("Min Length", 20, 200, 50)
        max_len = st.slider("Max Length", 100, 500, 150)
        
        st.divider()
        st.info("💡 Tip: Use Flan-T5 for custom instructions like 'Extract emails' or 'Find key dates'.")

    # --- Main Content ---
    
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📥 Input")
        
        # Tabs for Source
        input_method = st.radio("Source", ["Upload File", "Paste Text"], horizontal=True, label_visibility="collapsed")
        
        raw_text = ""
        
        if input_method == "Upload File":
            uploaded_file = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])
            if uploaded_file:
                with st.spinner("Extracting text..."):
                    raw_text = load_document(uploaded_file)
                    if raw_text:
                        st.success(f"Loaded {len(raw_text)} characters.")
                    else:
                        st.error("Text extraction failed or empty file.")
        else:
            raw_text = st.text_area("Paste your document here...", height=400)

        # Custom Instruction - ALWAYS Visible
        st.divider()
        st.markdown("**🎯 Specific Query / Prompt**")
        instruction = st.text_input(
            "What would you like to extract or know?", 
            placeholder="e.g. 'What is the name of the candidate?' or 'Summarize key points'"
        )

    with col2:
        st.subheader("📤 Output")
        
        if st.button("🚀 Generate Analysis", use_container_width=True):
            if not raw_text:
                st.warning("Please provide some text to process.")
            else:
                try:
                    with st.spinner(f"Running {selected_model}..."):
                        # Load Model
                        summarizer = load_model(selected_model)
                        
                        # Pack params
                        params = {
                            "min_length": min_len, 
                            "max_length": max_len,
                            "instruction": instruction  # Pass the instruction always
                        }
                        
                        # Generate
                        result = generate_summary(summarizer, raw_text, params, selected_model)
                        
                        # Display
                        st.markdown("### Result")
                        st.markdown(f"""
                        <div style="background-color: #262730; padding: 20px; border-radius: 10px; border: 1px solid #4b4b4b;">
                            {result}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Download button
                        st.download_button("Download Result", result, file_name="summary.txt")
                        
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()
