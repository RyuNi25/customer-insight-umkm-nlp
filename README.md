# Customer Insight Analysis for UMKM (NLP + Machine Learning)

## Deskripsi
Project ini bertujuan untuk menganalisis ulasan pelanggan menggunakan Natural Language Processing (NLP) dan Machine Learning untuk membantu UMKM memahami kepuasan pelanggan.

## Metode
- Text preprocessing
- TF-IDF
- Logistic Regression
- Threshold tuning

## Hasil
- F1-score meningkat pada kelas minoritas (tidak rekomendasi)
- Insight utama:
  - Kepuasan: comfort, soft, perfect
  - Ketidakpuasan: size issue, cheap, expectation mismatch

## Azure Integration
Project ini dirancang untuk dapat diintegrasikan dengan Microsoft Azure Machine Learning.

Langkah integrasi:
1. Upload dataset ke Azure Blob Storage
2. Training model di Azure ML Notebook
3. Deploy model menggunakan Azure services

Pipeline yang digunakan kompatibel dengan environment Azure ML.

## Dataset
https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
