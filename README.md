# Forma Molecular Studio

Forma Molecular Studio is a browser-based chemistry learning app. This small Python server runs the supplied HTML app locally; the interface and chemistry features remain in the HTML file.

## What is included

- `Forma-Molecular-Studio.html` — the original interactive app
- `app.py` — a Flask server that opens the app at `http://127.0.0.1:5000`
- `requirements.txt` — the Python package needed to run the server

The app includes example molecules, custom SMILES input, a periodic table, molecule-property tools, comparisons, and a 3D viewer. The 3D viewer requests conformer data from PubChem when you choose that feature. Internet access is also needed for some externally hosted fonts and viewer libraries.

## Run on Windows

1. Install Python 3.10 or newer.
2. Open PowerShell in this folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the requirements and start the app:

   ```powershell
   python -m pip install -r requirements.txt
   python app.py
   ```

5. Open <http://127.0.0.1:5000> in your browser. Press `Ctrl+C` in PowerShell to stop the server.

## Run on macOS or Linux

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment, then start the app:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python app.py
   ```

4. Open <http://127.0.0.1:5000> in your browser. Press `Ctrl+C` to stop the server.

The server listens on your own computer only. To change the port, set the `PORT` environment variable before running `app.py`.
