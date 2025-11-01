# Maktoob: Arabic Keyword-to-Text Generation System

Maktoob is an advanced Arabic text generation system that creates coherent, well-structured paragraphs from three input keywords. It uses a **multi-model architecture** with **semantic merging** to produce high-quality Arabic text.

## 🏗 Architecture

The system implements a sophisticated multi-model approach with intelligent combination:

1.  **User Input**: The user provides 3 Arabic keywords via a web interface.
2.  **Keyword Validation**: Ensures Arabic characters and non-empty inputs.
3.  **Prompt Construction**: Selects a random Arabic sentence template and inserts keywords.
4.  **Parallel Generation**: **Simultaneously** sends the prompt to **three different models**:
    - **AraGPT2-Medium** (weight: 0.5) - Specialized Arabic model
    - **GPT2-Small** (weight: 0.3) - General-purpose model
    - **mT5-Arabic** (weight: 0.2) - Multilingual encoder-decoder model
5.  **Semantic Merging**: Uses sentence embeddings to intelligently combine outputs:
    - Converts sentences to embeddings using multilingual sentence transformers
    - Finds semantically central sentences
    - Applies weighted combination based on model confidence
6.  **Post-processing**: Advanced cleaning including:
    - Duplicate sentence removal
    - Phrase deduplication
    - Arabic punctuation normalization
7.  **Final Output**: Displays the coherent, merged Arabic paragraph.

## 📂 Project Structure

```
Maktoob/
├── main.py              # Entry point - launches Gradio interface
├── gradio_app.py        # Gradio web interface with Arabic UI
├── model_loader.py      # Loads and manages three AI models
├── semantic_merger.py   # Semantic merging using embeddings
├── templates.py         # 20 Arabic prompt templates
├── postprocess.py       # Advanced Arabic text post-processing
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🚀 Getting Started

Follow these instructions to set up and run the Maktoob project.

### ⚠️ **CRITICAL: Python Version Requirements**

**You MUST use 64-bit Python 3.8-3.12**

- ✅ **Supported:** Python 3.8, 3.9, 3.10, 3.11, 3.12 (64-bit)
- ❌ **NOT supported:** Python 3.13 (too new for PyTorch)
- ❌ **NOT supported:** Any 32-bit Python version

**Check your Python bitness:**
```bash
python -c "import struct; print('Bit-version:', struct.calcsize('P') * 8)"
```

Should output `64`. If it shows `32`, install 64-bit Python from [python.org](https://www.python.org/downloads/)

### Prerequisites

*   Python 3.8-3.12 (64-bit) - **Important: 64-bit only!**
*   `pip` (Python package installer)
*   8GB+ RAM (16GB recommended)
*   ~5GB disk space for all models

### Installation

1.  **Clone the repository (or create the project structure manually):**

    ```bash
    git clone https://github.com/Jasser-Mrabet/Maktoob.git
    cd Maktoob
    ```

    (Note: If you are not using git, create the `Maktoob` directory and the files within it manually.)

2.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    *   **On Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    *   **On macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

### How to Run

1.  **Ensure your virtual environment is activated.**
2.  **Run the main script:**

    ```bash
    python main.py
    ```

3.  **The Gradio interface will launch in your browser** at `http://127.0.0.1:7860`
4.  **Enter three Arabic keywords** in the input fields
5.  **Click "توليد النص" (Generate Text) button**
6.  **View the generated Arabic paragraph**

## 💡 Example Usage

1. **Launch the application:**
   ```bash
   python main.py
   ```

2. **Enter three Arabic keywords:**
   - الكلمة الأولى: الذكاء الاصطناعي
   - الكلمة الثانية: التكنولوجيا
   - الكلمة الثالثة: المستقبل

3. **Click "توليد النص" button**

4. **View the generated output** with semantic merging from all three models

## 🎯 Key Features

### Multi-Model Architecture
- **Three models** run in parallel for diverse perspectives
- **Asynchronous execution** for optimal performance
- **Weighted combination** based on model strengths

### Semantic Merging
- Uses **sentence embeddings** to find semantically coherent sentences
- Eliminates redundancy and repetition
- Produces naturally flowing Arabic text

### Advanced Post-Processing
- **Duplicate detection**: Removes repeated sentences and phrases
- **Punctuation normalization**: Proper Arabic punctuation handling
- **Keyword verification**: Ensures original keywords appear in output

### Web Interface
- Fully Arabic interface (RTL support)
- Clean, modern UI
- Real-time generation
- Example prompts included

## 🔧 Technical Details

### Models Used
1. **aubmindlab/aragpt2-medium** - Arabic GPT2 (345M parameters)
2. **gpt2** - OpenAI GPT2 (124M parameters)
3. **google/mt5-small** - Multilingual T5 (300M parameters)

### Semantic Model
- **paraphrase-multilingual-MiniLM-L12-v2** (sentence-transformers)
- 109 languages including Arabic
- Embeds semantic similarity for intelligent merging

### Weighting Scheme
```python
weights = {
    "aragpt2": 0.5,  # 50% - Arabic specialist
    "gpt2": 0.3,     # 30% - General purpose
    "mt5": 0.2       # 20% - Multilingual encoder-decoder
}
``` 