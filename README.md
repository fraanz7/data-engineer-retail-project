# Pipeline Data Engineering Penjualan Retail (End-to-End)

## 📌 Deskripsi
Project ini merupakan simulasi pipeline Data Engineering end-to-end
menggunakan data penjualan retail.

Project ini dibuat sebagai project portofolio pertama
untuk mempraktikkan konsep dasar Data Engineering.


Pipeline mencakup proses:
- Extract data dari file CSV
- Transformasi dan pembersihan data menggunakan Python
- Load data ke PostgreSQL
- Orkestrasi database menggunakan Docker

## 🎯 Tujuan Project
Tujuan dari project ini adalah untuk mensimulasikan workflow Data Engineer
dalam membangun pipeline ETL sederhana yang terstruktur, reusable,
dan siap digunakan untuk analisis data selanjutnya oleh Data Analyst.

## 🛠 Tools & Teknologi
- Python
- PostgreSQL
- Docker & Docker Compose
- Pandas
- SQLAlchemy
- DBeaver
- Visual Studio Code

## 🗂 Struktur Project
```text
data-engineer-retail-project/
├── data/
│   ├── raw/
│   │   └── retail_sales.csv
│   └── cleaned/
│       └── retail_sales_cleaned.csv
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── docker-compose.yml
├── requirements.txt
└── README.md

```

## 🔄 Alur Pipeline Data
1. **extract.py**  
   Mengambil data penjualan dari file CSV.

2. **transform.py**  
   Membersihkan dan menyesuaikan format data  
   (penamaan kolom, tipe data, validasi sederhana).

3. **load.py**  
   Memuat data hasil transformasi ke database PostgreSQL  
   menggunakan SQLAlchemy.


## ▶️ Cara Menjalankan Project

### 1. Aktifkan virtual environment
```bash
.\venv\Scripts\activate
```
### 2. Jalankan PostgreSQL dengan Docker
```bash
docker compose up -d
```
### 3. Jalankan pipeline ETL
```bash
python scripts/extract.py
python scripts/transform.py
python scripts/load.py
```



## ✅ Hasil Akhir
Data penjualan berhasil dimuat ke dalam tabel PostgreSQL
dan dapat diakses melalui DBeaver untuk analisis lanjutan.