# Cargo Optimizer Pro

Live Link is https://cargo-optimizer.streamlit.app/

Quick notes to get the project running on Windows (PowerShell):

1. Install Python 3.8+ and ensure `python` is on your PATH.

2. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Run the app with Streamlit:

```powershell
streamlit run .\cargo_optimizer_pro.py
```

Notes:
- The script expects a sample CSV named `cargo_items.csv` next to `cargo_optimizer_pro.py` (this repository already contains it).
- If you prefer, disable the "Use sample dataset" checkbox in the sidebar and upload your own CSV with columns: `Item,Weight,Profit,Category` (Category is optional).
- If Python is not found on your machine, install it from https://www.python.org/downloads/ and ensure the `python` executable is in PATH.

If you'd like, I can also create a virtualenv for you, attempt to install dependencies, and run the app here (if permitted).