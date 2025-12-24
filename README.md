# PageWise - Web Page Q&A Assistant

A browser extension that uses local AI to answer questions about any webpage. Simply ask questions about the current page, and get intelligent answers powered by Ollama's local language model.

## 🌟 Features

- **Ask Questions**: Get answers about any webpage you're browsing
- **Local AI**: Powered by Ollama for privacy and offline capability
- **Easy to Use**: Simple popup interface integrated into your browser
- **Customizable Backend**: Configure your backend server URL
- **Privacy-First**: All processing happens locally or on your own server

## 🏗️ Architecture

This project consists of two main components:

1. **Backend API** (`backend/`): FastAPI server that loads webpage content and uses Ollama to answer questions
2. **Browser Extension** (`extension/`): Chrome/Edge extension that provides the user interface

## 📋 Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai/) installed locally with the `llama3.2` model
- A Chromium-based browser (Chrome, Edge, Brave, etc.)

### Installing Ollama

1. Download and install Ollama from [https://ollama.ai/](https://ollama.ai/)
2. Pull the required model:
   ```bash
   ollama pull llama3.2
   ```

## 🚀 Installation

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the backend server:
   ```bash
   python -m uvicorn main:app --reload --port 8000
   ```

   The API will be available at `http://localhost:8000`

### Extension Setup

1. Open your browser and navigate to the extension management page:
   - **Chrome/Edge**: `chrome://extensions/` or `edge://extensions/`
   - Enable "Developer mode" (toggle in the top right)

2. Click "Load unpacked" and select the `extension` folder from this project

3. (Optional) Configure the backend URL:
   - Right-click the extension icon → Options
   - Set your backend URL (default: `http://localhost:8000`)
   - Click Save

## 💻 Usage

1. Ensure the backend server is running (see Backend Setup above)

2. Navigate to any webpage you want to ask questions about

3. Click the extension icon in your browser toolbar

4. Type your question in the popup text area

5. Click "Ask" and wait for the answer

## 🛠️ Technology Stack

- **Backend**:
  - FastAPI - Web framework
  - LangChain - Document loading and processing
  - LangChain Ollama - LLM integration
  - Uvicorn - ASGI server

- **Frontend**:
  - Chrome Extension API (Manifest V3)
  - Vanilla JavaScript

## 📁 Project Structure

```
Url_page_info_assistant/
├── backend/
│   ├── main.py              # FastAPI server and API endpoints
│   └── requirements.txt     # Python dependencies
└── extension/
    ├── manifest.json        # Extension manifest
    ├── popup.html           # Extension popup UI
    ├── popup.js             # Popup functionality
    ├── options.html         # Settings page
    ├── options.js           # Settings functionality
    └── icons/               # Extension icons
```

## 🔧 Configuration

### Backend URL

You can customize the backend server URL through the extension options page:
1. Right-click the extension icon → Options
2. Enter your backend URL
3. Click Save

### Changing the AI Model

To use a different Ollama model, edit `backend/main.py` and change the model name:

```python
llm = ChatOllama(model="your-model-name")  # Change "llama3.2" to your preferred model
```

## 📝 API Endpoints

### POST `/ask`

Ask a question about a webpage.

**Request Body**:
```json
{
  "url": "https://example.com",
  "question": "What is this page about?"
}
```

**Response**:
```json
{
  "answer": "This page is about..."
}
```

## 🐛 Troubleshooting

### Extension shows "Error" message

- Ensure the backend server is running on the configured port
- Check that Ollama is running and the model is available
- Verify the backend URL in extension options is correct

### Backend fails to load webpages

- Check your internet connection
- Some websites may block automated access
- Verify the URL is accessible

### Model not found error

- Ensure Ollama is installed and running
- Pull the required model: `ollama pull llama3.2`
- Check that the model name in `main.py` matches the installed model

## 🔒 Privacy & Security

- All AI processing happens locally through Ollama (no data sent to external services)
- Backend server runs on your local machine
- Webpage content is processed locally
- You have full control over your data

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai/) for local LLM capabilities
- [LangChain](https://www.langchain.com/) for document processing
- [FastAPI](https://fastapi.tiangolo.com/) for the API framework


