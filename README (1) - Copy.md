# Supermarket Sales Analysis Web App

A Flask web app for uploading supermarket sales CSV data and viewing interactive analysis results.

## Run locally

1. Create a virtual environment:

```bash
python -m venv venv
```

2. Activate it:

```powershell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the app:

```bash
python app.py
```

5. Open the browser:

```text
http://127.0.0.1:5000
```

## Public URL

To expose the app on a public URL, use a tunneling service such as ngrok:

```bash
ngrok http 5000
```

Then open the generated public URL in your browser.

For a production deployment, you can host on platforms like Heroku, Railway, Fly, or PythonAnywhere.
