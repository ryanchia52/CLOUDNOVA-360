
import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd
import cv2
import gdown
import os
from PIL import Image
from datetime import datetime

# ==================================================
# CLOUDNOVA 360°
# SISTEM ANALISIS JENIS DAN LITUPAN AWAN
# ==================================================

st.set_page_config(
    page_title="CLOUDNOVA 360°",
    page_icon="☁️",
    layout="wide"
)


# ==========================================
# REKA BENTUK LIGHT MODE & DARK MODE
# ==========================================

st.markdown("""
<style>

/* Gunakan warna tema Streamlit secara automatik */
.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

/* Tajuk */
h1, h2, h3 {
    color: var(--text-color) !important;
    font-weight: 700;
}

/* Teks biasa */
p, label, span, li {
    color: var(--text-color);
}

/* Kad metrik */
[data-testid="stMetric"] {
    background-color: var(--secondary-background-color);
    border: 1px solid var(--primary-color);
    padding: 18px;
    border-radius: 14px;
}

/* Nilai metrik */
[data-testid="stMetricValue"] {
    color: var(--primary-color);
}

/* Butang utama */
.stButton > button {
    background-color: var(--primary-color);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

/* Kesan hover */
.stButton > button:hover {
    filter: brightness(0.90);
    border: 1px solid var(--primary-color);
}

/* Ruang input */
.stTextInput input,
.stSelectbox,
.stFileUploader {
    border-radius: 10px;
}

/* Kotak maklumat */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Menu sisi */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}

/* Jadual */
[data-testid="stDataFrame"] {
    border-radius: 12px;
}

/* Garisan pemisah */
hr {
    border-color: var(--secondary-background-color);
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# MAKLUMAT MODEL AI
# ==================================================

MODEL_PATH = "CLOUDNOVA_360_V2.keras"

DRIVE_FILE_ID = "1_IX5jTAWcV3Dst5s4efhMgeaODj7IrC5"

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
    "Altocumulus":
        "Awan bergumpal pada aras pertengahan.",

    "Altostratus":
        "Awan berlapis yang meliputi kawasan langit yang luas.",

    "Cirrocumulus":
        "Awan kecil bergumpal pada aras tinggi.",

    "Cirrostratus":
        "Awan nipis dan berlapis pada aras tinggi.",

    "Cirrus":
        "Awan nipis, halus dan berserabut.",

    "Cumulonimbus":
        "Awan tebal yang berkembang secara menegak dan boleh menghasilkan ribut petir.",

    "Cumulus":
        "Awan bergumpal dengan dasar yang agak rata.",

    "Nimbostratus":
        "Awan tebal berlapis yang lazimnya membawa hujan berterusan.",

    "Stratocumulus":
        "Awan bergumpal dalam lapisan yang luas.",

    "Stratus":
        "Awan rendah berbentuk lapisan yang seragam."
}

# ==================================================
# MEMUAT TURUN DAN MEMBUKA MODEL
# ==================================================

@st.cache_resource
def load_cloud_model():

    # Muat turun model jika belum tersedia
    if not os.path.exists(MODEL_PATH):

        try:
            with st.spinner(
                "Memuat turun model AI CLOUDNOVA. Sila tunggu..."
            ):

                result = gdown.download(
                    id=DRIVE_FILE_ID,
                    output=MODEL_PATH,
                    quiet=False,
                    fuzzy=True
                )

            if result is None or not os.path.exists(MODEL_PATH):
                raise Exception(
                    "Google Drive tidak memberikan fail model."
                )

            file_size = os.path.getsize(MODEL_PATH)

            if file_size < 1000000:
                raise Exception(
                    "Saiz fail terlalu kecil. "
                    "Fail mungkin bukan model AI yang sebenar."
                )

        except Exception as error:

            if os.path.exists(MODEL_PATH):
                os.remove(MODEL_PATH)

            raise RuntimeError(
                "Gagal memuat turun model daripada Google Drive. "
                "Semak perkongsian fail, kuota muat turun dan ID model. "
                f"Maklumat: {error}"
            )

    # Buka model
    try:
        model = tf.keras.models.load_model(
            MODEL_PATH,
            compile=False
        )

        return model

    except Exception as error:

        raise RuntimeError(
            f"Model berjaya diperoleh tetapi gagal dibuka: {error}"
        )

# ==================================================
# ANGGARAN LITUPAN AWAN
# ==================================================

def calculate_cloud_cover(image):

    img = np.array(
        image.convert("RGB")
    )

    hsv = cv2.cvtColor(
        img,
        cv2.COLOR_RGB2HSV
    )

    brightness = hsv[:, :, 2]
    saturation = hsv[:, :, 1]

    cloud_mask = (
        (brightness > 150) &
        (saturation < 110)
    )

    percentage = np.mean(cloud_mask) * 100

    return round(float(percentage), 2)

# ==================================================
# ANALISIS JENIS AWAN
# ==================================================

def analyse_cloud(image, model):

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

    if len(predictions) != len(CLASS_NAMES):
        raise ValueError(
            "Bilangan output model tidak sepadan "
            "dengan 10 kategori awan."
        )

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

    return {
        "Jenis Awan": cloud_type,
        "Keyakinan AI (%)": round(confidence, 2),
        "Litupan Awan (%)": cloud_cover,
        "Status": status,
        "Semua Ramalan": predictions
    }

# ==================================================
# TAJUK UTAMA
# ==================================================

st.title("☁️ CLOUDNOVA 360°")

st.subheader(
    "Sistem Analisis Jenis dan Litupan Awan"
)

st.write("""
Selamat datang ke CLOUDNOVA 360°.

Sistem ini menggunakan teknologi kecerdasan buatan
untuk mengenal pasti 10 kategori awan berdasarkan
imej serta menganggarkan peratus litupan awan.
""")

st.divider()

# ==================================================
# MENU SISI
# ==================================================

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

if "history" not in st.session_state:
    st.session_state.history = []

# ==================================================
# LAMAN UTAMA
# ==================================================

if menu == "Laman Utama":

    st.header("Selamat Datang ke CLOUDNOVA 360°")

    col1, col2, col3 = st.columns(3)

    col1.metric("Kategori Awan", "10")
    col2.metric("Saiz Input AI", "160 × 160")
    col3.metric("Model AI", "MobileNetV2")

    st.markdown("### Fungsi Sistem")

    st.write("""
    1. Analisis jenis awan menggunakan AI.
    2. Anggaran peratus litupan awan.
    3. Paparan keputusan analisis.
    4. Sejarah analisis mengikut sesi pengguna.
    5. Muat turun rekod analisis dalam format CSV.
    6. Ensiklopedia 10 jenis awan.
    """)

    st.info(
        "Gunakan imej langit yang jelas untuk mendapatkan "
        "hasil analisis yang lebih sesuai."
    )

# ==================================================
# ANALISIS AWAN
# ==================================================

elif menu == "Analisis Awan":

    st.header("Analisis Imej Awan")

    uploaded_file = st.file_uploader(
        "Pilih gambar langit untuk dianalisis",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        try:
            image = Image.open(
                uploaded_file
            ).convert("RGB")

            st.image(
                image,
                caption="Imej yang dimuat naik",
                use_container_width=True
            )

            if st.button(
                "MULA ANALISIS",
                use_container_width=True
            ):

                try:

                    model = load_cloud_model()

                    result = analyse_cloud(
                        image,
                        model
                    )

                    st.success(
                        "ANALISIS CLOUDNOVA BERJAYA!"
                    )

                    st.subheader("Keputusan Analisis")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Jenis Awan",
                        result["Jenis Awan"]
                    )

                    col2.metric(
                        "Skor Keyakinan AI",
                        f'{result["Keyakinan AI (%)"]:.2f}%'
                    )

                    col3.metric(
                        "Litupan Awan",
                        f'{result["Litupan Awan (%)"]:.2f}%'
                    )

                    st.markdown("### Penerangan Jenis Awan")

                    st.write(
                        CLOUD_INFO[result["Jenis Awan"]]
                    )

                    st.markdown("### Status Litupan Awan")

                    st.write(result["Status"])

                    st.progress(
                        min(
                            max(
                                int(result["Litupan Awan (%)"]),
                                0
                            ),
                            100
                        )
                    )

                    st.caption(
                        "Anggaran litupan menggunakan kaedah "
                        "pemprosesan imej HSV. Kaedah ini ialah "
                        "anggaran prototaip dan bukan ukuran rasmi WMO."
                    )

                    # Paparan 5 ramalan tertinggi
                    st.markdown("### Lima Ramalan AI Tertinggi")

                    top_indices = np.argsort(
                        result["Semua Ramalan"]
                    )[::-1][:5]

                    for index in top_indices:

                        name = CLASS_NAMES[index]

                        score = float(
                            result["Semua Ramalan"][index] * 100
                        )

                        st.write(
                            f"**{name}** — {score:.2f}%"
                        )

                        st.progress(
                            min(max(int(score), 0), 100)
                        )

                    # Simpan sejarah
                    record = {
                        "Tarikh dan Masa": datetime.now().strftime(
                            "%d/%m/%Y %H:%M:%S"
                        ),
                        "Nama Gambar": uploaded_file.name,
                        "Jenis Awan": result["Jenis Awan"],
                        "Keyakinan AI (%)": result["Keyakinan AI (%)"],
                        "Litupan Awan (%)": result["Litupan Awan (%)"],
                        "Status": result["Status"]
                    }

                    st.session_state.history.append(record)

                except Exception as error:

                    st.error(
                        "ANALISIS TIDAK BERJAYA."
                    )

                    st.code(str(error))

        except Exception as error:

            st.error(
                f"Gambar tidak dapat dibaca: {error}"
            )

# ==================================================
# SEJARAH ANALISIS
# ==================================================

elif menu == "Sejarah Analisis":

    st.header("Sejarah Analisis")

    if st.session_state.history:

        df = pd.DataFrame(
            st.session_state.history
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        csv = df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "MUAT TURUN LAPORAN CSV",
            data=csv,
            file_name="Sejarah_CLOUDNOVA_360.csv",
            mime="text/csv",
            use_container_width=True
        )

        if st.button("PADAM SEJARAH SESI INI"):

            st.session_state.history = []

            st.rerun()

    else:

        st.info(
            "Belum terdapat rekod analisis."
        )

# ==================================================
# ENSIKLOPEDIA AWAN
# ==================================================

elif menu == "Ensiklopedia Awan":

    st.header("Ensiklopedia 10 Jenis Awan")

    for name, description in CLOUD_INFO.items():

        with st.expander(name):

            st.write(description)

# ==================================================
# TENTANG SISTEM
# ==================================================

elif menu == "Tentang Sistem":

    st.header("Tentang CLOUDNOVA 360°")

    st.write("""
    CLOUDNOVA 360° merupakan sistem inovasi
    bagi analisis jenis dan litupan awan.

    Sistem ini menggunakan model MobileNetV2
    dengan teknologi pembelajaran mendalam.

    Model dilatih menggunakan 971 imej daripada
    10 kategori awan.
    """)

    st.metric(
        "Ketepatan ujian model prototaip",
        "60.51%"
    )

    st.warning("""
    Ketepatan 60.51% ialah keputusan ujian model
    pada dataset yang digunakan. Ia bukan jaminan
    ketepatan bagi semua keadaan langit.
    """)

    st.write("""
    Sistem ini dibangunkan untuk tujuan pembelajaran,
    penyelidikan dan demonstrasi analisis awan.
    """)

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "CLOUDNOVA 360° | Sistem Analisis Jenis dan Litupan Awan"
)
