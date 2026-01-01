# 📄 DocSummarizer Pro

**DocSummarizer Pro** is an advanced AI-powered document intelligence platform designed to process, analyze, and summarize documents with precision. Built with **Streamlit** and **HuggingFace Transformers**, it offers a premium interface for interacting with state-of-the-art open-source models.

## 🚀 Key Features

-   **Multi-Format Support**: Upload **PDF**, **Word (DOCX)**, or **Text** files.
-   **Multi-Model Intelligence**: Choose the right AI for the job:
    -   **BART**: Best for standard, reliable paragraphs summaries.
    -   **Flan-T5**: Best for following custom instructions (e.g., "Make a bulleted list").
    -   **Pegasus**: Best for ultra-short, concise abstracts.
    -   **RoBERTa**: Best for **Extraction** (e.g., "What is the candidate's email?").
-   **Precise QA**: Dedicated Question-Answering mode for extracting exact facts.
-   **Universal Prompting**: Add custom context or questions to any model.

## 🛠️ Installation & Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application**:
    ```bash
    streamlit run app.py
    ```

## 💡 How to Use

1.  **Upload**: Drag and drop your document (PDF/DOCX/TXT).
2.  **Select Model**:
    -   Use *BART* for general reading.
    -   Use *RoBERTa* if you need to find specific answers.
3.  **Prompt**: Type a specific question (e.g., "What are the key risks?") or leave it blank for a general summary.
4.  **Generate**: Get real-time results and download them as text.
