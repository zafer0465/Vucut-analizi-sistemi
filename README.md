# 🧍‍♂️ Vücut Analizi Projesi

## 📌 Proje Açıklaması
Bu proje, kullanıcıdan alınan boy ve kilo verilerine göre Vücut Kitle İndeksi (BMI) hesaplayan ve sonuçları MySQL veritabanına kaydeden bir Python uygulamasıdır.

Amaç, temel sağlık verilerini analiz ederek kullanıcıya vücut durumu hakkında basit bir değerlendirme sunmaktır.

---

## ⚙️ Kullanılan Teknolojiler
- Python 3.x
- MySQL
- mysql-connector-python

---

## 🗄️ Veritabanı Yapısı

### Tablo Oluşturma SQL
```sql
CREATE DATABASE vucut_db;

USE vucut_db;

CREATE TABLE vucut_analiz (
    id INT AUTO_INCREMENT PRIMARY KEY,
    isim VARCHAR(100),
    boy FLOAT,
    kilo FLOAT,
    bmi FLOAT,
    durum VARCHAR(50),
    tarih TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
