# Gunakan base image Python yang ringan
FROM python:3.9-slim

# Set working directory di dalam container
WORKDIR /app

# Copy file requirements terlebih dahulu agar caching efisien
COPY requirements.txt .

# Install dependencies
# Tambahkan libgl1-mesa-glx jika nanti ada error terkait opencv/gambar (opsional tapi aman)
RUN apt-get update && apt-get install -y libgl1-mesa-glx && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua file proyek ke dalam container
COPY . .

# Expose port 7860 (Port standar Hugging Face Spaces)
EXPOSE 7860

# Perintah untuk menjalankan aplikasi Flask
CMD ["python", "app.py"]