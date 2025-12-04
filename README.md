# ERP AI Cleaner – AI Supported ERP Data Cleaning & Demand Forecasting Service

Bu proje, ERP sistemlerinden gelen stok hareket verilerini yapay zekâ ile işleyerek:
- **Veri temizleme (Data Cleaning)**
- **Talep tahmini (Demand Forecasting)**
- **REST API üzerinden tahmin servisleri sunma**

gibi kurumsal süreçleri otomatikleştiren bir POC (Proof of Concept) uygulamasıdır.

Üretim tesisleri, depo yönetimi, satın alma planlama ve stok optimizasyonu gibi operasyonlarda ERP verisinin daha doğru, temiz ve öngörülebilir hale getirilmesi için tasarlanmıştır.

---

## 🚀 Özellikler

### 🔹 1. ERP Veri Temizleme Modülü
`cleaner.py`, ERP’den gelen ham verilerdeki:
- Boş `stock_code` alanlarını doldurur
- Negatif `quantity` değerlerini sıfırlar
- Tarih formatlarını düzeltir
- Tutarsız verileri temizler

Böylece modelin ve ERP süreçlerinin daha sağlıklı çalışmasını sağlar.

---

### 🔹 2. Makine Öğrenimi ile Talep Tahmini
`predictor.py`, temizlenmiş veri üzerinden:

- `RandomForestRegressor` modeli eğitir  
- Basit bir “yarın için talep tahmini” modeli oluşturur  
- Eğitilen modeli `models/demand_model.pkl` olarak kaydeder  

Bu model daha gelişmiş bir talep tahmini sisteminin temel altyapısıdır.

---

### 🔹 3. FastAPI Tabanlı Tahmin Servisi
`api.py` gerçek zamanlı tahmin sağlayan bir REST API sunar.

#### ✓ Sağlık kontrolü (Health Check)
GET /health


#### ✓ Talep tahmini


GET /predict/?day=5&quantity=10


Örnek çıktı:
```json
{
  "predicted_demand": 3.91
}


Swagger UI otomatik olarak üretilir:

http://127.0.0.1:8000/docs

📁 Proje Yapısı
ERP-AI-CLEANER/
│── data/
│   └── erp_stock_data.csv
│── models/
│   └── demand_model.pkl
│── src/
│   ├── cleaner.py
│   ├── predictor.py
│   ├── train.py
│   └── api.py
│── .gitignore
│── requirements.txt
│── README.md

⚙️ Kurulum
Sanal ortam önerilir:
python -m venv venv
venv\Scripts\activate

Gereksinimler:
pip install -r requirements.txt

🧠 Model Eğitimi
python -m src.train


Model başarıyla eğitildiğinde:

models/demand_model.pkl


dosyası oluşur.

🖥️ API’yi Çalıştırma
uvicorn src.api:app --reload


API aktif olduktan sonra:

Sağlık kontrolü → http://127.0.0.1:8000/health

Tahmin → http://127.0.0.1:8000/predict/?day=5&quantity=10

Swagger UI → http://127.0.0.1:8000/docs

🧪 Örnek Tahmin

İstek:

GET /predict/?day=3&quantity=12


Cevap:

{
  "predicted_demand": 14.52
}

🎯 Kullanım Senaryoları

ERP sistemlerinde veri kalitesi iyileştirme

Stok yönetimi ve satın alma planlama

Üretim planlama için basit talep tahmin modelleri

Dijital dönüşüm projelerinde POC olarak kullanım

Günlük/haftalık ERP operasyon yükünü azaltma

🔧 Geliştirilebilir Alanlar

Bu proje bir temel POC’tir. Geliştirilebilir:

Zaman serisi modelleri (ARIMA, LSTM)

Çok değişkenli talep tahmini

ERP sistemlerine direkt entegrasyon (Logo, SAP, Netsis API)

Dashboard (Grafana / Power BI)

Otomatik planlama öneri sistemi
