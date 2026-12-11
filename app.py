import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd
import cv2
import gdown
import os
import json
from PIL import Image
from datetime import datetime

# ==========================================
# CLOUDNOVA 360°
# SISTEM ANALISIS JENIS DAN LITUPAN AWAN
# ==========================================

st.set_page_config(
    page_title="CLOUDNOVA 360°",
    page_icon="☁️",
    layout="wide"
)

# WARNA DAN REKA BENTUK
st.markdown("""
<style>
.stApp {
    background-color: #f4faf5;
}
h1, h2, h3 {
    color: #176b45;
}
.stButton>button {
    background-color: #218c58;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# TETAPAN MODEL AI
# ==========================================

MODEL_PATH = "CLOUDNOVA_360_V2.keras"

# GANTIKAN DENGAN ID FAIL GOOGLE DRIVE ANDA
DRIVE_FILE_ID = "MASUKKAN_ID_GOOGLE_DRIVE_DI_SINI"

CLASS_NAMES = [
    "Altocumulus",
    "Altostratus",
    "Cirrocumulus",
    "Cirrostratus",
    "Cirrus",
    "Cumulonimbus",
    "Cumulus",
    "Nimbostratus",
    "Stratocumulus",
    "Stratus"
]

CLOUD_INFO = {
    "Altocumulus": "Awan bergumpal pada aras pertengahan.",
    "Altostratus": "Awan berlapis yang meliputi kawasan langit yang luas.",
    "Cirrocumulus": "Awan kecil bergumpal pada aras tinggi.",
    "Cirrostratus": "Awan nipis dan berlapis pada aras tinggi.",
    "Cirrus": "Awan nipis, halus dan berserabut.",
    "Cumulonimbus": "Awan tebal yang berkembang secara menegak dan boleh menghasilkan ribut petir.",
    "Cumulus": "Awan bergumpal dengan dasar yang agak rata.",
    "Nimbostratus": "Awan tebal berlapis yang lazimnya membawa hujan berterusan.",
    "Stratocumulus": "Awan bergumpal dalam lapisan yang luas.",
    "Stratus": "Awan rendah berbentuk lapisan yang seragam."
}

# ==========================================
# MEMUATKAN MODEL
# ==========================================


@st.cache_resource
def load_cloud_model():

    if not os.path.exists(MODEL_PATH):

        try:
            st.info("Sedang memuat turun model AI CLOUDNOVA...")

            result = gdown.download(
                id=DRIVE_FILE_ID,
                output=MODEL_PATH,
                quiet=False,
                fuzzy=True
            )

            if result is None or not os.path.exists(MODEL_PATH):
                raise Exception("Fail model gagal dimuat turun.")

            if os.path.getsize(MODEL_PATH) < 1000000:
                raise Exception("Fail model terlalu kecil atau tidak lengkap.")

        except Exception as e:
            st.error("GAGAL MEMUAT TURUN MODEL AI.")
            st.code(str(e))
            return None

    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        return model

    except Exception as e:
        st.error("GAGAL MEMBUKA MODEL AI.")
        st.code(str(e))
        return None

# ==========================================
# ANGGARAN LITUPAN AWAN
# ==========================================

def calculate_cloud_cover(image):
    img = np.array(image.convert("RGB"))
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)

    brightness = hsv[:, :, 2]
    saturation = hsv[:, :, 1]

    # Anggaran piksel cerah dan kurang tepu
    cloud_mask = (
        (brightness > 150) &
        (saturation < 110)
    )

    percentage = np.mean(cloud_mask) * 100
    return round(float(percentage), 2)

# ==========================================
# TAJUK WEBSITE
# ==========================================

st.title("☁️ CLOUDNOVA 360°")
st.subheader("Sistem Analisis Jenis dan Litupan Awan")

st.markdown("""
Selamat datang ke CLOUDNOVA 360°.

Sistem ini menggunakan model kecerdasan buatan
untuk mengelaskan jenis awan berdasarkan imej
serta menganggarkan peratus litupan awan.
""")

st.divider()

# ==========================================
# MENU UTAMA
# ==========================================

menu = st.sidebar.radio(
    "MENU UTAMA",
    [
        "Laman Utama",
        "Analisis Awan",
        "Sejarah Analisis",
        "Ensiklopedia Awan",
        "Tentang Sistem"
    ]
)

# SEJARAH DIASINGKAN MENGIKUT SESI PENGGUNA
if "history" not in st.session_state:
    st.session_state.history = []

# ==========================================
# LAMAN UTAMA
# ==========================================

if menu == "Laman Utama":

    st.header("Selamat Datang")

    col1, col2, col3 = st.columns(3)

    col1.metric("Kategori Awan", "10")
    col2.metric("Saiz Input AI", "160 × 160")
    col3.metric("Model", "MobileNetV2")

    st.markdown("### Fungsi utama sistem")

    st.write("""
    - Analisis jenis awan menggunakan model AI.
    - Anggaran peratus litupan awan.
    - Paparan keputusan analisis.
    - Penyimpanan sejarah analisis mengikut sesi.
    - Ensiklopedia 10 jenis awan.
    """)

    st.info(
        "Muat naik imej langit yang jelas untuk mendapatkan "
        "hasil analisis yang lebih sesuai."
    )

# ==========================================
# ANALISIS AWAN
# ==========================================

elif menu == "Analisis Awan":

    st.header("Analisis Imej Awan")

    uploaded_file = st.file_uploader(
        "Muat naik gambar langit",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Imej yang dimuat naik",
            use_container_width=True
        )

        if st.button("MULA ANALISIS", use_container_width=True):

            with st.spinner("Sedang menganalisis imej..."):

                model = load_cloud_model()

                if model is None:
                    st.error(
                        "Model AI belum tersedia. "
                        "Sila semak ID fail Google Drive."
                    )

                else:
                    resized_image = image.resize((160, 160))

                    image_array = np.array(
                        resized_image,
                        dtype=np.float32
                    )

                    image_array = np.expand_dims(
                        image_array,
                        axis=0
                    )

                    predictions = model.predict(
                        image_array,
                        verbose=0
                    )[0]

                    predicted_index = int(
                        np.argmax(predictions)
                    )

                    cloud_type = CLASS_NAMES[predicted_index]

                    confidence = float(
                        predictions[predicted_index] * 100
                    )

                    cloud_cover = calculate_cloud_cover(image)

                    if cloud_cover < 20:
                        status = "Litupan awan rendah"
                    elif cloud_cover < 50:
                        status = "Litupan awan sederhana"
                    else:
                        status = "Litupan awan tinggi"

                    st.success("ANALISIS SELESAI!")

                    st.subheader("Keputusan Analisis")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Jenis Awan",
                        cloud_type
                    )

                    col2.metric(
                        "Skor Keyakinan AI",
                        f"{confidence:.2f}%"
                    )

                    col3.metric(
                        "Anggaran Litupan Awan",
                        f"{cloud_cover:.2f}%"
                    )

                    st.write(
                        "**Penerangan:**",
                        CLOUD_INFO[cloud_type]
                    )

                    st.write("**Status litupan:**", status)

                    st.progress(
                        min(max(int(cloud_cover), 0), 100)
                    )

                    st.caption(
                        "Anggaran litupan menggunakan pemprosesan "
                        "imej HSV dan bukan ukuran rasmi WMO."
                    )

                    record = {
                        "Tarikh dan Masa": datetime.now().strftime(
                            "%d/%m/%Y %H:%M:%S"
                        ),
                        "Nama Gambar": uploaded_file.name,
                        "Jenis Awan": cloud_type,
                        "Keyakinan AI (%)": round(confidence, 2),
                        "Litupan Awan (%)": cloud_cover,
                        "Status": status
                    }

                    st.session_state.history.append(record)

# ==========================================
# SEJARAH ANALISIS
# ==========================================

elif menu == "Sejarah Analisis":

    st.header("Sejarah Analisis")

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            df,
            use_container_width=True
        )

        csv = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "MUAT TURUN LAPORAN CSV",
            data=csv,
            file_name="Sejarah_CLOUDNOVA_360.csv",
            mime="text/csv"
        )

        if st.button("PADAM SEJARAH SESI INI"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("Belum terdapat rekod analisis.")

# ==========================================
# ENSIKLOPEDIA AWAN
# ==========================================

elif menu == "Ensiklopedia Awan":

    st.header("Ensiklopedia 10 Jenis Awan")

    for name, description in CLOUD_INFO.items():

        with st.expander(name):
            st.write(description)

# ==========================================
# TENTANG SISTEM
# ==========================================

elif menu == "Tentang Sistem":

    st.header("Tentang CLOUDNOVA 360°")

    st.write("""
    CLOUDNOVA 360° merupakan sistem inovasi
    analisis jenis dan litupan awan.

    Sistem ini dibangunkan menggunakan model
    MobileNetV2 dengan teknologi pembelajaran mendalam.

    Model ini dilatih menggunakan 971 imej daripada
    10 kategori awan.
    """)

    st.warning("""
    Ketepatan ujian model prototaip: 60.51%.

    Prestasi ini merupakan keputusan ujian pada
    dataset yang digunakan dan bukan jaminan ketepatan
    bagi semua keadaan langit.
    """)

st.divider()

st.caption(
    "CLOUDNOVA 360° | Sistem Analisis Jenis dan Litupan Awan"
)
