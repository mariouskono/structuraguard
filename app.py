import os
import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request, jsonify
from PIL import Image
import io
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.applications import MobileNetV2

app = Flask(__name__)

# --- KONFIGURASI MODEL ---
MODEL_PATH = 'structuraguard_model.h5'
IMG_SIZE = (128, 128)

# --- JURUS PAMUNGKAS: BUILD MANUAL ---
# Daripada load_model (yang sering error config), kita bangun ulang arsitekturnya
# lalu kita load "isi otaknya" (weights) saja.
def build_robust_model():
    try:
        print("🛠️ Sedang membangun ulang arsitektur model...")
        # 1. Base Model MobileNetV2
        base_model = MobileNetV2(
            weights='imagenet', 
            include_top=False, 
            input_shape=(128, 128, 3)
        )
        base_model.trainable = False

        # 2. Susun Arsitektur (Sama persis dengan Training)
        model = tf.keras.Sequential([
            tf.keras.Input(shape=(128, 128, 3)), # Input Layer Eksplisit
            base_model,
            tf.keras.layers.GlobalAveragePooling2D(),
            tf.keras.layers.Dropout(0.2),
            tf.keras.layers.Dense(1, activation='sigmoid')
        ])
        
        # 3. Load Bobot dari file .h5 (Mengabaikan config yang rusak)
        print(f"📥 Meload bobot dari {MODEL_PATH}...")
        model.load_weights(MODEL_PATH)
        print("✅ SUKSES! Model berhasil dimuat dengan metode Rebuild.")
        return model
        
    except Exception as e:
        print(f"⚠️ Metode Rebuild Gagal: {e}")
        print("🔄 Mencoba fallback ke load_model biasa...")
        try:
            return tf.keras.models.load_model(MODEL_PATH)
        except Exception as e2:
            print(f"❌ FATAL: Gagal memuat model. Error: {e2}")
            return None

# Inisialisasi Model
model = build_robust_model()

def prepare_image(image):
    if image.mode != "RGB":
        image = image.convert("RGB")
    image = image.resize(IMG_SIZE)
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_array = np.expand_dims(img_array, axis=0)
    return preprocess_input(img_array)

# --- ROUTES ---
@app.route('/')
def home(): return render_template('index.html', page='home')

@app.route('/about')
def about(): return render_template('about.html', page='about')

@app.route('/detect')
def detect(): return render_template('detect.html', page='detect')

@app.route('/author')
def author(): return render_template('author.html', page='author')

@app.route('/predict_api', methods=['POST'])
def predict_api():
    if model is None:
        return jsonify({'error': 'Model rusak/tidak ditemukan. Cek server log.'}), 500
        
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file diupload'}), 400
    
    try:
        file = request.files['file']
        image = Image.open(io.BytesIO(file.read()))
        processed_image = prepare_image(image)
        
        # Prediksi
        prediction = model.predict(processed_image)[0][0]
        confidence = float(prediction)
        
        # Ambang batas
        threshold = 0.5
        is_crack = confidence > threshold
        
        # Logic Label
        if is_crack:
            label_text = "Retakan Terdeteksi"
            status = "BAHAYA"
            conf_percent = f"{confidence * 100:.1f}%"
        else:
            label_text = "Struktur Aman"
            status = "NORMAL"
            conf_percent = f"{(1 - confidence) * 100:.1f}%"

        return jsonify({
            'status': status,
            'label': label_text,
            'confidence': conf_percent,
            'is_danger': bool(is_crack)
        })
        
    except Exception as e:
        print(f"Prediction Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)