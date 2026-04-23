# StructuraGuard AI

![StructuraGuard](https://img.shields.io/badge/AI-StructuraGuard-blue?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-Flask-green?style=for-the-badge) ![Model](https://img.shields.io/badge/Model-MobileNetV2-orange?style=for-the-badge)

**StructuraGuard AI** adalah aplikasi web berbasis *Computer Vision* yang menggunakan *Deep Learning* (MobileNetV2) untuk mendeteksi keretakan pada struktur bangunan, dinding, atau beton secara cepat dari sebuah gambar. Project ini dibuat untuk tujuan *challenge* IDCamp.

## 🚀 Live Demo
Project ini telah di-deploy ke Hugging Face Spaces dan dapat diakses publik melalui tautan berikut:  
👉 **[StructuraGuard AI di Hugging Face Space](https://mariouskono-structura-guard.hf.space/)**

## 🎯 Fitur Utama
- **Deteksi Keretakan Cepat**: Unggah foto dinding atau beton, AI akan langsung memberikan prediksi persentase keretakan.
- **Label Keselamatan**: Memberikan status `NORMAL` (Struktur Aman) atau `BAHAYA` (Retakan Terdeteksi) berdasarkan batas *threshold* model.
- **Arsitektur Model Optimal**: Menggunakan arsitektur MobileNetV2 dan metode rebuild yang memastikan inferensi model cepat namun tetap akurat.
- **UI Responsif & Dark Mode**: Antarmuka yang bersih berbasis Tailwind CSS, dilengkapi dukungan mode gelap (*Dark Mode*).

## 🛠️ Stack Teknologi Terkait
- **Backend:** Python, Flask
- **Machine Learning / AI:** TensorFlow, Keras (MobileNetV2)
- **Frontend:** HTML5, Tailwind CSS, Lucide Icons
- **Image Processing:** Pillow (PIL), NumPy

## 💻 Cara Penggunaan di Lokal
Jika Anda ingin menjalankan atau mengembangkan project ini di komputer lokal (PC/Laptop) Anda, silakan ikuti petunjuk berikut:

1. **Clone repository ini** (via terminal / Git Bash):
   ```bash
   git clone https://github.com/mariouskono/structuraguard.git
   cd structuraguard
   ```

2. **Buat Virtual Environment (Opsional)**:
   Disarankan menggunakan environment agar versi library rapi.
   ```bash
   python -m venv env
   # Di Windows:
   env\Scripts\activate
   # Di Mac/Linux:
   source env/bin/activate
   ```

3. **Instal seluruh dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Aplikasi Web**:
   ```bash
   python app.py
   ```

5. **Akses ke Web Browser**:
   Buka browser Anda secara lokal di `http://127.0.0.1:7860/` atau `http://localhost:7860/`.

## 🧑‍💻 Author
**Bertnardo Mario Uskono**  
*Email:* bertnardouskono@gmail.com  
*GitHub:* [mariouskono](https://github.com/mariouskono)
