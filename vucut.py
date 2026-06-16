import streamlit as st
import mysql.connector
import pandas as pd

# -----------------------------
# VERİTABANINA KAYDET
# -----------------------------
def veritabanina_kaydet(ad, soyad, cinsiyet, yas, boy, kilo, bmi, bmr, id):

    try:
        baglanti = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="veri",
            charset="utf8"
        )

        cursor = baglanti.cursor()

        sql = """
        INSERT INTO veriler
        (id, ad, soyad, cinsiyet, yas, boy, kilo, bmi, bmr)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        degerler = (
            id,
            ad,
            soyad,
            cinsiyet,
            yas,
            boy,
            kilo,
            round(bmi, 2),
            round(bmr, 2)
        )

        cursor.execute(sql, degerler)
        baglanti.commit()

        cursor.close()
        baglanti.close()

        return True

    except mysql.connector.Error as err:
        st.error(f"Veritabanı hatası: {err}")
        return False


# -----------------------------
# GEÇMİŞ KAYITLARI GETİR
# -----------------------------
def kayitlari_getir(kullanici_id):

    try:
        baglanti = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="veri",
            charset="utf8"
        )

        sorgu = """
        SELECT
        id,
        ad,
        soyad,
        cinsiyet,
        yas,
        boy,
        kilo,
        bmi,
        bmr
        FROM veriler
        WHERE id = %s
        """

        df = pd.read_sql(sorgu, baglanti, params=(kullanici_id,))

        baglanti.close()

        return df

    except mysql.connector.Error as err:
        st.error(f"Veritabanı hatası: {err}")
        return pd.DataFrame()


# -----------------------------
# SAYFA AYARLARI
# -----------------------------
st.set_page_config(
    page_title="Vücut Analiz Sistemi",
    page_icon="🏃"
)

st.title("🏃 Kişisel Vücut Analiz Formu")

# -----------------------------
# KİŞİSEL BİLGİLER
# -----------------------------
st.subheader("🆔 Kimlik ve Kişisel Bilgiler")

c1, c2, c3 = st.columns(3)

with c1:
    id = st.text_input("ID / No")

with c2:
    ad = st.text_input("Adınız")

with c3:
    soyad = st.text_input("Soyadınız")

st.divider()

# -----------------------------
# FİZİKSEL ÖLÇÜMLER
# -----------------------------
st.subheader("⚖️ Fiziksel Ölçümler")

col1, col2 = st.columns(2)

with col1:
    cinsiyet = st.selectbox(
        "Cinsiyetiniz",
        ["Erkek", "Kadın"]
    )

    yas = st.number_input(
        "Yaşınız",
        min_value=1,
        value=25
    )

with col2:
    boy = st.number_input(
        "Boyunuz (cm)",
        min_value=50,
        value=175
    )

    kilo = st.number_input(
        "Kilonuz (kg)",
        min_value=10.0,
        value=75.0
    )

# -----------------------------
# ANALİZ
# -----------------------------
if st.button("Analizi Et", type="primary"):

    if not id or not ad or not soyad:

        st.error("Lütfen tüm alanları doldurun!")

    else:

        boy_m = boy / 100

        bmi = kilo / (boy_m ** 2)

        if cinsiyet == "Erkek":
            bmr = (10 * kilo) + (6.25 * boy) - (5 * yas) + 5
        else:
            bmr = (10 * kilo) + (6.25 * boy) - (5 * yas) - 161

        ideal_kilo = 24.9 * (boy_m ** 2)
        kilo_farki = kilo - ideal_kilo

        kayit = veritabanina_kaydet(
            ad,
            soyad,
            cinsiyet,
            yas,
            boy,
            kilo,
            bmi,
            bmr,
            id
        )

        if kayit:

            st.success(
                f"✅ {ad.upper()} {soyad.upper()} verileri kaydedildi."
            )

            st.subheader("📊 Sonuçlar")

            s1, s2 = st.columns(2)

            with s1:
                st.metric("BMI", f"{bmi:.2f}")

            with s2:
                st.metric("BMR", f"{bmr:.0f} kcal")

            if bmi < 18.5:
                st.warning("İdeal kilonun altındasınız.")
            elif bmi <= 24.9:
                st.success("İdeal kilodasınız.")
            elif bmi <= 29.9:
                st.warning("Fazla kilolusunuz.")
            else:
                st.error("Obezite sınıfındasınız.")

            st.info(
                f"Günlük dinlenme halinde yaklaşık {bmr:.0f} kalori yakıyorsunuz."
            )

            if kilo_farki > 0:
                st.warning(
                    f"Sağlıklı sınıra ulaşmak için yaklaşık {kilo_farki:.1f} kg vermeniz önerilir."
                )
            else:
                st.balloons()
                st.success(
                    "Tebrikler! Sağlıklı kilo aralığındasınız."
                )

# -----------------------------
# GEÇMİŞ KAYITLAR
# -----------------------------
st.divider()

st.subheader("📂 Geçmiş Kayıtlar")

aranan_id = st.text_input(
    "Geçmiş kayıtları görmek için ID giriniz"
)

if st.button("Kayıtları Getir"):

    df = kayitlari_getir(aranan_id)

    if df.empty:

        st.warning("Bu ID'ye ait kayıt bulunamadı.")

    else:

        st.success(
            f"{len(df)} adet kayıt bulundu."
        )

        st.dataframe(
            df,
            use_container_width=True
        )