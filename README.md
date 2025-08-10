## Usage

- Open your browser to the Streamlit URL (usually `http://localhost:8501`).
- Start chatting with Ava!

## Project Structure

- `app.py` — Streamlit frontend
- `requirements.txt` — Python dependencies
- `.gitignore` — Files and folders to ignore in git

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/PulsarPioneers/ava-assitant
   ```
2. Navigate to the project directory:
   ```bash
   cd ava-assistant
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the MCP Server:
   ```bash
    uvicorn main:app --host 0.0.0.0 --port 8000
    ```
5. Run the Streamlit app:
   ```bash
    streamlit run app.py
    ```
   
## License

MIT License