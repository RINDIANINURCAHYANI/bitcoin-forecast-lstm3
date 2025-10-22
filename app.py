from flask import Flask, render_template, jsonify
import os
import pandas as pd
import gdown

# ====================================
# Inisialisasi Flask
# ====================================
app = Flask(__name__)

# ====================================
# Setup folder data
# ====================================
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(DATA_FOLDER, exist_ok=True)

DATA_PATH = os.path.join(DATA_FOLDER, "bitcoin_dataset.csv")

# ====================================
# Download dataset jika belum ada
# ====================================
GOOGLE_DRIVE_ID = "1XS3WD467NTUu46N_AvbBw4czrnNZ8WMU"
GOOGLE_DRIVE_LINK = f"https://drive.google.com/uc?id={GOOGLE_DRIVE_ID}"

if not os.path.exists(DATA_PATH):
    print("Downloading dataset from Google Drive...")
    gdown.download(GOOGLE_DRIVE_LINK, DATA_PATH, quiet=False)

# ====================================
# Load dataset
# ====================================
df = pd.read_csv(DATA_PATH)

# ====================================
# Contoh endpoint API
# ====================================
@app.route("/api/info")
def dataset_info():
    return jsonify({
        "rows": len(df),
        "columns": len(df.columns),
        "columns_names": list(df.columns)
    })

# ====================================
# Contoh halaman web
# ====================================
@app.route("/")
def index():
    # Bisa ganti dengan render_template("index.html") jika pakai HTML
    return jsonify({
        "message": "Hello! Bitcoin dataset loaded successfully.",
        "rows": len(df),
        "columns": len(df.columns)
    })

# ====================================
# Jalankan Flask lokal (untuk debug)
# ====================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
