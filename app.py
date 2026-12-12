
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


# ==================================================
# REKA BENTUK (SERASI LIGHT MODE & DARK MODE)
# ==================================================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------- Banner utama ---------- */
.cn-hero {
    background: linear-gradient(135deg, #0b4f8a 0%, #1e78c8 55%, #4fb3e8 100%);
    border-radius: 22px;
    padding: 38px 34px;
    color: #ffffff;
    position: relative;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(11, 79, 138, 0.28);
    margin-bottom: 24px;
}
.cn-hero-cloud {
    position: absolute;
    right: 28px;
    top: 6px;
    font-size: 8rem;
    opacity: 0.20;
    line-height: 1;
}
.cn-hero-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.18);
    border: 1px solid rgba(255, 255, 255, 0.35);
    padding: 4px 14px;
    border-radius: 999px;
    font-size: 0.8rem;
    margin-bottom: 14px;
    color: #ffffff;
}
.cn-hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
    margin: 0 0 8px 0;
    color: #ffffff;
}
.cn-hero-sub {
    font-size: 1.05rem;
    max-width: 700px;
    margin: 0;
    color: rgba(255, 255, 255, 0.93);
}

/* ---------- Tajuk halaman ---------- */
.cn-pagehead {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 18px 22px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(30,120,200,0.16), rgba(79,179,232,0.12));
    border: 1px solid rgba(30, 120, 200, 0.30);
    margin-bottom: 22px;
}
.cn-pagehead-icon {
    font-size: 2.2rem;
    line-height: 1;
}
.cn-pagehead-title {
    font-size: 1.55rem;
    font-weight: 800;
    line-height: 1.2;
}
.cn-pagehead-sub {
    font-size: 0.92rem;
    opacity: 0.75;
}

/* ---------- Kad umum ---------- */
.cn-card {
    background: rgba(128, 128, 128, 0.08);
    border: 1px solid rgba(128, 128, 128, 0.22);
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 14px;
}
.cn-card-title {
    font-weight: 700;
    font-size: 1.02rem;
    margin-bottom: 6px;
}
.cn-card-text {
    font-size: 0.92rem;
    opacity: 0.85;
}

/* ---------- Kad statistik ---------- */
.cn-stat {
    background: rgba(128, 128, 128, 0.08);
    border: 1px solid rgba(128, 128, 128, 0.22);
    border-top: 4px solid #1e78c8;
    border-radius: 16px;
    padding: 16px 12px;
    text-align: center;
    margin-bottom: 14px;
}
.cn-stat-value {
    font-size: 1.7rem;
    font-weight: 800;
    color: #1e78c8;
    line-height: 1.2;
}
.cn-stat-label {
    font-size: 0.78rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    opacity: 0.7;
}

/* ---------- Keputusan analisis ---------- */
.cn-result {
    display: flex;
    align-items: center;
    gap: 18px;
    background: linear-gradient(135deg, rgba(30,120,200,0.20), rgba(79,179,232,0.16));
    border: 1px solid rgba(30, 120, 200, 0.40);
    border-radius: 20px;
    padding: 20px 22px;
    margin-bottom: 14px;
}
.cn-result-emoji {
    font-size: 3.4rem;
    line-height: 1;
}
.cn-result-label {
    font-size: 0.75rem;
    letter-spacing: 0.08em;
    opacity: 0.7;
    font-weight: 600;
}
.cn-result-title {
    font-size: 2rem;
    font-weight: 800;
    line-height: 1.15;
}
.cn-pill {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    color: #ffffff;
    margin-top: 6px;
    margin-right: 6px;
}

/* ---------- Meter ---------- */
.cn-meter {
    margin-bottom: 14px;
}
.cn-meter-head {
    display: flex;
    justify-content: space-between;
    font-size: 0.9rem;
    margin-bottom: 5px;
}
.cn-track {
    background: rgba(128, 128, 128, 0.25);
    border-radius: 999px;
    height: 12px;
    overflow: hidden;
    width: 100%;
}
.cn-fill {
    height: 100%;
    border-radius: 999px;
}

/* ---------- Baris ramalan ---------- */
.cn-row {
    display: grid;
    grid-template-columns: 150px 1fr 60px;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
    font-size: 0.9rem;
}
.cn-row-val {
    text-align: right;
    font-weight: 700;
}

/* ---------- Butang ---------- */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(135deg, #1259a8, #1c7fd0);
    color: #ffffff;
    border: none;
    border-radius: 12px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
    box-shadow: 0 4px 12px rgba(30, 120, 200, 0.30);
    transition: all 0.2s ease;
}
.stButton > button p,
.stDownloadButton > button p {
    color: #ffffff;
}
.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(30, 120, 200, 0.40);
    color: #ffffff;
    border: none;
}

/* ---------- Muat naik fail ---------- */
[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed #1e78c8;
    border-radius: 16px;
}

/* ---------- Menu sisi ---------- */
.cn-brand {
    text-align: center;
    padding: 10px 0 14px 0;
}
.cn-brand-icon {
    font-size: 2.6rem;
    line-height: 1;
}
.cn-brand-name {
    font-size: 1.3rem;
    font-weight: 800;
    color: #1e78c8;
}
.cn-brand-sub {
    font-size: 0.78rem;
    opacity: 0.7;
}

/* ---------- Lain-lain ---------- */
[data-testid="stAlert"] {
    border-radius: 14px;
}
[data-testid="stDataFrame"] {
    border-radius: 14px;
}
[data-testid="stExpander"] {
    border-radius: 14px;
}

.cn-footer {
    text-align: center;
    font-size: 0.82rem;
    opacity: 0.65;
    padding: 14px 0 4px 0;
}

footer {
    visibility: hidden;
}

@media (max-width: 640px) {
    .cn-hero-title { font-size: 2rem; }
    .cn-hero-cloud { font-size: 5rem; }
    .cn-row { grid-template-columns: 110px 1fr 52px; }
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

CLOUD_META = {
    "Altocumulus":   {"emoji": "⛅", "level": "Aras pertengahan"},
    "Altostratus":   {"emoji": "🌥️", "level": "Aras pertengahan"},
    "Cirrocumulus":  {"emoji": "🌤️", "level": "Aras tinggi"},
    "Cirrostratus":  {"emoji": "🌫️", "level": "Aras tinggi"},
    "Cirrus":        {"emoji": "🪽", "level": "Aras tinggi"},
    "Cumulonimbus":  {"emoji": "⛈️", "level": "Pembangunan menegak"},
    "Cumulus":       {"emoji": "☁️", "level": "Pembangunan menegak"},
    "Nimbostratus":  {"emoji": "🌧️", "level": "Aras rendah"},
    "Stratocumulus": {"emoji": "🌥️", "level": "Aras rendah"},
    "Stratus":       {"emoji": "🌫️", "level": "Aras rendah"},
}

LEVEL_COLORS = {
    "Aras tinggi": "#5b4fc4",
    "Aras pertengahan": "#1e78c8",
    "Aras rendah": "#1f8f8a",
    "Pembangunan menegak": "#c0392b",
}


# ==================================================
# MEMUAT TURUN DAN MEMBUKA MODEL
# ==================================================

@st.cache_resource(show_spinner="Sedang memuat turun / membuka model AI CLOUDNOVA...")
def load_cloud_model():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    local_path = os.path.join(base_dir, MODEL_PATH)

    model_file = None

    if os.path.exists(local_path) and os.path.getsize(local_path) > 1_000_000:
        model_file = local_path

    if model_file is None:

        download_path = os.path.join("/tmp", MODEL_PATH)

        if os.path.exists(download_path) and os.path.getsize(download_path) > 1_000_000:
            model_file = download_path

        else:
            attempts = [
                lambda: gdown.download(
                    id=DRIVE_FILE_ID,
                    output=download_path,
                    quiet=True
                ),
                lambda: gdown.download(
                    f"https://drive.google.com/uc?id={DRIVE_FILE_ID}",
                    download_path,
                    quiet=True,
                    use_cookies=False
                ),
                lambda: gdown.download(
                    f"https://drive.google.com/file/d/{DRIVE_FILE_ID}/view",
                    download_path,
                    quiet=True,
                    fuzzy=True
                ),
            ]

            last_error = None

            for attempt in attempts:
                try:
                    attempt()

                    if (
                        os.path.exists(download_path)
                        and os.path.getsize(download_path) > 1_000_000
                    ):
                        model_file = download_path
                        break

                    if os.path.exists(download_path):
                        os.remove(download_path)

                except Exception as e:
                    last_error = e

            if model_file is None:
                raise RuntimeError(
                    "Model gagal dimuat turun daripada Google Drive.\n\n"
                    "PENYELESAIAN PALING MUDAH: letakkan fail "
                    f"{MODEL_PATH} dalam repo GitHub, di folder yang sama "
                    "dengan app.py, kemudian push dan reboot app.\n\n"
                    "ATAU: di Google Drive, tetapkan perkongsian fail kepada "
                    "'Anyone with the link' dan cuba lagi.\n\n"
                    f"Butiran: {last_error}"
                )

    return tf.keras.models.load_model(
        model_file,
        compile=False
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

    resized_image = image.convert("RGB").resize((160, 160))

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
# SERASI DENGAN VERSI STREAMLIT
# ==================================================

def _stretch_args():

    try:
        major, minor = [
            int(x) for x in st.__version__.split(".")[:2]
        ]

        if (major, minor) >= (1, 50):
            return {"width": "stretch"}

    except Exception:
        pass

    return {"use_container_width": True}


STRETCH = _stretch_args()


# ==================================================
# KOMPONEN PAPARAN
# ==================================================

def show_html(html):
    st.markdown(html, unsafe_allow_html=True)


def page_header(icon, title, subtitle):

    show_html(
        '<div class="cn-pagehead">'
        f'<div class="cn-pagehead-icon">{icon}</div>'
        '<div>'
        f'<div class="cn-pagehead-title">{title}</div>'
        f'<div class="cn-pagehead-sub">{subtitle}</div>'
        '</div></div>'
    )


def stat_card(label, value):

    return (
        '<div class="cn-stat">'
        f'<div class="cn-stat-value">{value}</div>'
        f'<div class="cn-stat-label">{label}</div>'
        '</div>'
    )


def info_card(icon, title, text):

    return (
        '<div class="cn-card">'
        f'<div class="cn-card-title">{icon} {title}</div>'
        f'<div class="cn-card-text">{text}</div>'
        '</div>'
    )


def meter(label, value, color):

    width = max(0.0, min(100.0, float(value)))

    return (
        '<div class="cn-meter">'
        '<div class="cn-meter-head">'
        f'<span>{label}</span><b>{value:.2f}%</b>'
        '</div>'
        '<div class="cn-track">'
        f'<div class="cn-fill" style="width:{width:.1f}%;background:{color}"></div>'
        '</div></div>'
    )


def top5_html(predictions):

    top_indices = np.argsort(predictions)[::-1][:5]

    rows = []

    for rank, index in enumerate(top_indices):

        name = CLASS_NAMES[index]
        emoji = CLOUD_META[name]["emoji"]
        score = float(predictions[index] * 100)
        width = max(0.0, min(100.0, score))

        if rank == 0:
            fill = "linear-gradient(90deg,#1e78c8,#4fb3e8)"
        else:
            fill = "rgba(128,128,128,0.55)"

        rows.append(
            '<div class="cn-row">'
            f'<div>{emoji} {name}</div>'
            '<div class="cn-track">'
            f'<div class="cn-fill" style="width:{width:.1f}%;background:{fill}"></div>'
            '</div>'
            f'<div class="cn-row-val">{score:.1f}%</div>'
            '</div>'
        )

    return '<div class="cn-card">' + "".join(rows) + '</div>'


def render_result(result):

    cloud_type = result["Jenis Awan"]
    confidence = result["Keyakinan AI (%)"]
    cover = result["Litupan Awan (%)"]
    status = result["Status"]

    meta = CLOUD_META[cloud_type]
    level_color = LEVEL_COLORS[meta["level"]]

    if cover < 20:
        cover_color = "linear-gradient(90deg,#1f9d6b,#4cc79a)"
        status_color = "#1f9d6b"

    elif cover < 50:
        cover_color = "linear-gradient(90deg,#f0a030,#f5c060)"
        status_color = "#e08a10"

    else:
        cover_color = "linear-gradient(90deg,#5b6b80,#8795a8)"
        status_color = "#5b6b80"

    show_html(
        '<div class="cn-result">'
        f'<div class="cn-result-emoji">{meta["emoji"]}</div>'
        '<div>'
        '<div class="cn-result-label">JENIS AWAN DIKESAN</div>'
        f'<div class="cn-result-title">{cloud_type}</div>'
        f'<span class="cn-pill" style="background:{level_color}">{meta["level"]}</span>'
        f'<span class="cn-pill" style="background:{status_color}">{status}</span>'
        '</div></div>'
    )

    show_html(
        '<div class="cn-card">'
        + meter(
            "🎯 Keyakinan AI",
            confidence,
            "linear-gradient(90deg,#1e78c8,#4fb3e8)"
        )
        + meter(
            "🌤️ Anggaran litupan awan",
            cover,
            cover_color
        )
        + '</div>'
    )

    if confidence < 50:
        st.warning(
            "Keyakinan AI di bawah 50%. Cuba gambar langit yang lebih "
            "jelas dan tidak terlalu gelap atau terlalu terang."
        )

    show_html(
        info_card(
            "📖",
            f"Tentang {cloud_type}",
            CLOUD_INFO[cloud_type]
        )
    )

    st.markdown("##### 🏅 Lima Ramalan AI Tertinggi")

    show_html(
        top5_html(result["Semua Ramalan"])
    )

    st.caption(
        "Anggaran litupan menggunakan kaedah pemprosesan imej HSV. "
        "Kaedah ini ialah anggaran prototaip dan bukan ukuran rasmi WMO."
    )


# ==================================================
# MENU SISI
# ==================================================

MENU_HOME = "🏠 Laman Utama"
MENU_ANALYSE = "🔍 Analisis Awan"
MENU_HISTORY = "🕘 Sejarah Analisis"
MENU_ENCYCLOPEDIA = "📚 Ensiklopedia Awan"
MENU_ABOUT = "ℹ️ Tentang Sistem"

with st.sidebar:

    show_html(
        '<div class="cn-brand">'
        '<div class="cn-brand-icon">☁️</div>'
        '<div class="cn-brand-name">CLOUDNOVA 360°</div>'
        '<div class="cn-brand-sub">Analisis Jenis dan Litupan Awan</div>'
        '</div>'
    )

    menu = st.radio(
        "MENU UTAMA",
        [
            MENU_HOME,
            MENU_ANALYSE,
            MENU_HISTORY,
            MENU_ENCYCLOPEDIA,
            MENU_ABOUT
        ]
    )

    st.divider()

    st.caption(
        "Model: MobileNetV2 · 10 kategori awan · Input 160 × 160"
    )


if "history" not in st.session_state:
    st.session_state.history = []


# ==================================================
# LAMAN UTAMA
# ==================================================

if menu == MENU_HOME:

    show_html(
        '<div class="cn-hero">'
        '<div class="cn-hero-cloud">☁️</div>'
        '<div class="cn-hero-badge">✨ Dikuasakan oleh kecerdasan buatan</div>'
        '<div class="cn-hero-title">CLOUDNOVA 360°</div>'
        '<p class="cn-hero-sub">'
        'Kenal pasti 10 jenis awan daripada gambar langit dan '
        'anggar peratus litupan awan dalam beberapa saat.'
        '</p>'
        '</div>'
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(
        stat_card("Kategori awan", "10"),
        unsafe_allow_html=True
    )
    col2.markdown(
        stat_card("Saiz input AI", "160×160"),
        unsafe_allow_html=True
    )
    col3.markdown(
        stat_card("Model AI", "MobileNetV2"),
        unsafe_allow_html=True
    )
    col4.markdown(
        stat_card("Imej latihan", "971"),
        unsafe_allow_html=True
    )

    st.markdown("### Fungsi Sistem")

    f1, f2, f3 = st.columns(3)

    f1.markdown(
        info_card(
            "🔍",
            "Analisis Jenis Awan",
            "Model AI mengelaskan imej kepada salah satu daripada "
            "10 jenis awan beserta skor keyakinan."
        ),
        unsafe_allow_html=True
    )

    f2.markdown(
        info_card(
            "🌤️",
            "Anggaran Litupan",
            "Peratus litupan awan dianggar menggunakan pemprosesan "
            "imej HSV."
        ),
        unsafe_allow_html=True
    )

    f3.markdown(
        info_card(
            "🕘",
            "Sejarah dan CSV",
            "Setiap analisis direkodkan mengikut sesi dan boleh "
            "dimuat turun dalam format CSV."
        ),
        unsafe_allow_html=True
    )

    st.markdown("### Cara Guna")

    s1, s2, s3 = st.columns(3)

    s1.markdown(
        info_card(
            "1️⃣",
            "Pilih menu",
            "Buka menu Analisis Awan di sebelah kiri."
        ),
        unsafe_allow_html=True
    )

    s2.markdown(
        info_card(
            "2️⃣",
            "Muat naik gambar",
            "Gunakan gambar langit berformat JPG atau PNG."
        ),
        unsafe_allow_html=True
    )

    s3.markdown(
        info_card(
            "3️⃣",
            "Mula analisis",
            "Tekan butang dan tunggu keputusan dipaparkan."
        ),
        unsafe_allow_html=True
    )

    st.info(
        "Gunakan imej langit yang jelas untuk mendapatkan "
        "hasil analisis yang lebih sesuai."
    )


# ==================================================
# ANALISIS AWAN
# ==================================================

elif menu == MENU_ANALYSE:

    page_header(
        "🔍",
        "Analisis Imej Awan",
        "Muat naik gambar langit untuk dikenal pasti jenis dan litupan awan"
    )

    left, right = st.columns(2, gap="large")

    uploaded_file = None
    image = None
    run_analysis = False

    with left:

        uploaded_file = st.file_uploader(
            "Pilih gambar langit untuk dianalisis",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_file is not None:

            try:
                image = Image.open(
                    uploaded_file
                ).convert("RGB")

            except Exception as error:

                st.error(
                    f"Gambar tidak dapat dibaca: {error}"
                )
                st.stop()

            st.image(
                image,
                caption="Imej yang dimuat naik",
                **STRETCH
            )

            run_analysis = st.button(
                "🚀 MULA ANALISIS",
                **STRETCH
            )

    with right:

        if uploaded_file is None:

            show_html(
                info_card(
                    "☁️",
                    "Belum ada gambar",
                    "Muat naik gambar langit di sebelah kiri untuk bermula."
                )
            )

            show_html(
                info_card(
                    "💡",
                    "Petua gambar yang baik",
                    "Pastikan awan kelihatan jelas, gambar tidak kabur, "
                    "dan tidak terlalu gelap atau terlalu terang."
                )
            )

        elif not run_analysis:

            show_html(
                info_card(
                    "👈",
                    "Sedia dianalisis",
                    "Tekan butang MULA ANALISIS untuk melihat keputusan."
                )
            )

        else:

            try:
                model = load_cloud_model()

            except Exception as error:

                st.error(
                    "GAGAL MEMUAT TURUN ATAU MEMBUKA MODEL AI."
                )
                st.code(str(error))
                st.stop()

            try:

                with st.spinner("Sedang menganalisis imej..."):
                    result = analyse_cloud(
                        image,
                        model
                    )

                st.success(
                    "ANALISIS CLOUDNOVA BERJAYA!"
                )

                render_result(result)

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


# ==================================================
# SEJARAH ANALISIS
# ==================================================

elif menu == MENU_HISTORY:

    page_header(
        "🕘",
        "Sejarah Analisis",
        "Rekod analisis bagi sesi ini sahaja"
    )

    if st.session_state.history:

        df = pd.DataFrame(
            st.session_state.history
        )

        most_common = df["Jenis Awan"].mode().iloc[0]
        average_cover = df["Litupan Awan (%)"].mean()

        c1, c2, c3 = st.columns(3)

        c1.markdown(
            stat_card("Jumlah analisis", str(len(df))),
            unsafe_allow_html=True
        )

        c2.markdown(
            stat_card("Jenis paling kerap", most_common),
            unsafe_allow_html=True
        )

        c3.markdown(
            stat_card("Purata litupan", f"{average_cover:.1f}%"),
            unsafe_allow_html=True
        )

        st.dataframe(
            df,
            **STRETCH
        )

        csv = df.to_csv(
            index=False
        ).encode("utf-8-sig")

        b1, b2 = st.columns(2)

        with b1:

            st.download_button(
                "⬇️ MUAT TURUN LAPORAN CSV",
                data=csv,
                file_name="Sejarah_CLOUDNOVA_360.csv",
                mime="text/csv",
                **STRETCH
            )

        with b2:

            if st.button(
                "🗑️ PADAM SEJARAH SESI INI",
                **STRETCH
            ):

                st.session_state.history = []

                st.rerun()

    else:

        show_html(
            info_card(
                "📭",
                "Belum terdapat rekod analisis",
                "Buat analisis pertama anda di menu Analisis Awan."
            )
        )




# ==================================================
# ENSIKLOPEDIA AWAN CLOUDNOVA 360°
# VERSI LENGKAP
# ==================================================

elif menu == MENU_ENCYCLOPEDIA:

    page_header(
        "📚",
        "Ensiklopedia Awan CLOUDNOVA 360°",
        "Pusat rujukan pembelajaran jenis, ciri dan pengelasan awan"
    )

    encyclopedia_menu = st.radio(
        "PILIH KANDUNGAN ENSIKLOPEDIA",
        [
            "01 | Pengenalan Awan",
            "02 | 10 Jenis Awan",
            "03 | Maklumat Terperinci",
            "04 | Pengelasan Awan",
            "05 | Jadual Perbandingan"
        ],
        horizontal=True,
        key="encyclopedia_menu"
    )

    st.divider()

    # ==================================================
    # DATA UTAMA 10 JENIS AWAN
    # ==================================================

    CLOUD_GALLERY = {

        "Cirrus": {
            "Kod": "Ci",
            "Emoji": "🪽",
            "Aras": "Aras tinggi",
            "Ketinggian": "Sekitar 6–13 km",
            "Definisi": "Awan nipis, putih dan berserabut yang terdiri daripada hablur ais.",
            "Ciri": "Berbentuk halus, panjang dan menyerupai bulu atau ekor kuda.",
            "Warna": "Putih dan lutsinar.",
            "Pembentukan": "Terbentuk pada altitud tinggi apabila wap air mengalami pemendapan menjadi hablur ais.",
            "Cuaca": "Biasanya muncul ketika cuaca cerah tetapi boleh menandakan perubahan cuaca.",
            "Hujan": "Tidak menghasilkan hujan yang sampai ke permukaan bumi.",
            "Kesan": "Mempengaruhi keseimbangan tenaga atmosfera melalui pantulan dan penyerapan sinaran.",
            "Fakta": "Cirrus terbentuk pada altitud tinggi dengan suhu atmosfera yang sangat rendah."
        },

        "Cirrostratus": {
            "Kod": "Cs",
            "Emoji": "🌫️",
            "Aras": "Aras tinggi",
            "Ketinggian": "Sekitar 6–13 km",
            "Definisi": "Awan nipis dan lutsinar yang membentuk lapisan luas di langit.",
            "Ciri": "Menutupi kawasan langit yang luas dan kadangkala menghasilkan lingkaran cahaya di sekitar matahari atau bulan.",
            "Warna": "Putih keputihan dan kelihatan seperti selaput nipis.",
            "Pembentukan": "Terbentuk daripada hablur ais apabila udara lembap naik dan menyejuk pada altitud tinggi.",
            "Cuaca": "Boleh menunjukkan perubahan cuaca dan kemungkinan kedatangan sistem hujan.",
            "Hujan": "Tidak menghasilkan hujan yang sampai ke permukaan bumi.",
            "Kesan": "Boleh menghasilkan fenomena halo akibat pembiasan cahaya melalui hablur ais.",
            "Fakta": "Fenomena halo berlaku apabila cahaya melalui hablur ais dalam awan."
        },

        "Cirrocumulus": {
            "Kod": "Cc",
            "Emoji": "🌤️",
            "Aras": "Aras tinggi",
            "Ketinggian": "Sekitar 6–13 km",
            "Definisi": "Awan kecil berbentuk gumpalan atau butiran putih yang tersusun dalam kelompok.",
            "Ciri": "Mempunyai corak beralun atau berderet seperti sisik ikan.",
            "Warna": "Putih dan biasanya tidak mempunyai bayang yang ketara.",
            "Pembentukan": "Terbentuk apabila udara lembap pada aras tinggi mengalami penyejukan dan pembentukan hablur ais.",
            "Cuaca": "Lazimnya berkaitan keadaan atmosfera yang stabil tetapi boleh menunjukkan perubahan cuaca.",
            "Hujan": "Tidak menghasilkan hujan yang sampai ke permukaan bumi.",
            "Kesan": "Menunjukkan keadaan kelembapan dan pergerakan udara pada altitud tinggi.",
            "Fakta": "Coraknya sering dikenali sebagai langit bersisik ikan."
        },

        "Altocumulus": {
            "Kod": "Ac",
            "Emoji": "⛅",
            "Aras": "Aras pertengahan",
            "Ketinggian": "Sekitar 2–7 km",
            "Definisi": "Awan bergumpal berwarna putih atau kelabu yang terbentuk dalam kelompok pada aras pertengahan.",
            "Ciri": "Gumpalan sederhana besar yang tersusun dalam barisan atau tompokan.",
            "Warna": "Putih, kelabu atau gabungan kedua-duanya.",
            "Pembentukan": "Terbentuk apabila udara lembap pada aras pertengahan mengalami penyejukan dan pemeluwapan.",
            "Cuaca": "Boleh menunjukkan ketidakstabilan atmosfera, khususnya apabila berkembang pada waktu pagi.",
            "Hujan": "Biasanya tidak menghasilkan hujan di permukaan bumi.",
            "Kesan": "Boleh menjadi petunjuk kepada ketidakstabilan atmosfera.",
            "Fakta": "Altocumulus castellanus boleh menjadi petunjuk kepada perkembangan ribut petir."
        },

        "Altostratus": {
            "Kod": "As",
            "Emoji": "🌥️",
            "Aras": "Aras pertengahan",
            "Ketinggian": "Sekitar 2–7 km",
            "Definisi": "Awan berlapis berwarna kelabu atau kebiruan yang meliputi kawasan langit yang luas.",
            "Ciri": "Matahari kelihatan samar-samar seperti dilihat melalui kaca berkabus.",
            "Warna": "Kelabu atau kebiruan dan kelihatan berlapis.",
            "Pembentukan": "Terbentuk apabila kawasan udara yang luas mengalami kenaikan dan penyejukan secara beransur-ansur.",
            "Cuaca": "Sering dikaitkan dengan sistem cuaca yang membawa hujan berterusan.",
            "Hujan": "Boleh menghasilkan kerpasan ringan, tetapi hujan berterusan lebih lazim apabila sistem berkembang.",
            "Kesan": "Mengurangkan jumlah cahaya matahari yang sampai ke permukaan bumi.",
            "Fakta": "Altostratus biasanya terbentuk apabila kawasan udara yang luas mengalami kenaikan secara beransur-ansur."
        },

        "Nimbostratus": {
            "Kod": "Ns",
            "Emoji": "🌧️",
            "Aras": "Asas rendah, menjangkau aras pertengahan",
            "Ketinggian": "Asas lazimnya sekitar 0.5–4 km",
            "Definisi": "Awan tebal dan gelap yang membentuk lapisan luas serta menghasilkan kerpasan berpanjangan.",
            "Ciri": "Menutupi hampir keseluruhan langit dengan rupa yang tebal dan seragam.",
            "Warna": "Kelabu gelap dan tebal.",
            "Pembentukan": "Terbentuk apabila udara lembap naik secara meluas, menyejuk dan mengalami pemeluwapan.",
            "Cuaca": "Biasanya membawa cuaca mendung serta hujan yang berterusan.",
            "Hujan": "Menghasilkan hujan atau salji yang berpanjangan.",
            "Kesan": "Mengurangkan cahaya matahari dan meningkatkan kelembapan persekitaran.",
            "Fakta": "Nimbostratus sering dikaitkan dengan sistem cuaca frontal."
        },

        "Stratocumulus": {
            "Kod": "Sc",
            "Emoji": "☁️",
            "Aras": "Aras rendah",
            "Ketinggian": "Asas lazimnya sekitar 0.5–2 km",
            "Definisi": "Awan bergumpal yang membentuk lapisan luas pada aras rendah.",
            "Ciri": "Gumpalan besar berwarna putih atau kelabu yang mempunyai ruang atau celahan di antaranya.",
            "Warna": "Putih dan kelabu dengan bahagian bawah yang lebih gelap.",
            "Pembentukan": "Terbentuk melalui pergerakan udara dan pemeluwapan dalam lapisan atmosfera rendah.",
            "Cuaca": "Biasanya menghasilkan cuaca mendung atau redup.",
            "Hujan": "Kadangkala menghasilkan gerimis atau hujan ringan.",
            "Kesan": "Mengurangkan penerimaan sinaran matahari di permukaan bumi.",
            "Fakta": "Stratocumulus merupakan antara jenis awan rendah yang biasa diperhatikan."
        },

        "Stratus": {
            "Kod": "St",
            "Emoji": "🌫️",
            "Aras": "Aras rendah",
            "Ketinggian": "Asas lazimnya sekitar 0–2 km",
            "Definisi": "Awan rendah berbentuk lapisan seragam yang menyerupai kabus di atas permukaan bumi.",
            "Ciri": "Berbentuk rata, seragam dan meliputi kawasan langit yang luas.",
            "Warna": "Kelabu atau putih kelabu.",
            "Pembentukan": "Terbentuk apabila udara lembap berhampiran permukaan bumi menyejuk sehingga mencapai tahap ketepuan.",
            "Cuaca": "Menghasilkan keadaan mendung dan kadangkala berkabus.",
            "Hujan": "Boleh menghasilkan gerimis atau hujan renyai.",
            "Kesan": "Mengurangkan jarak penglihatan dan jumlah sinaran matahari.",
            "Fakta": "Stratus yang menyentuh permukaan bumi dikenali sebagai kabus."
        },

        "Cumulus": {
            "Kod": "Cu",
            "Emoji": "☁️",
            "Aras": "Perkembangan menegak",
            "Ketinggian": "Asas lazimnya sekitar 0.5–2 km; bahagian atas boleh berkembang lebih tinggi.",
            "Definisi": "Awan bergumpal dengan dasar yang agak rata dan bahagian atas berbentuk seperti kubah.",
            "Ciri": "Berwarna putih, mempunyai bentuk seperti kapas dan sempadan yang jelas.",
            "Warna": "Putih cerah dengan dasar yang kadangkala kelabu.",
            "Pembentukan": "Terbentuk apabila udara panas naik melalui proses perolakan, menyejuk dan mengalami pemeluwapan.",
            "Cuaca": "Cumulus kecil biasanya dikaitkan dengan cuaca cerah.",
            "Hujan": "Cumulus yang berkembang lebih besar boleh menghasilkan hujan.",
            "Kesan": "Menunjukkan pergerakan udara menegak dan proses perolakan dalam atmosfera.",
            "Fakta": "Cumulus humilis sering disebut sebagai awan cuaca baik."
        },

        "Cumulonimbus": {
            "Kod": "Cb",
            "Emoji": "⛈️",
            "Aras": "Perkembangan menegak",
            "Ketinggian": "Boleh berkembang dari aras rendah sehingga sekitar 12–18 km atau lebih di kawasan tropika.",
            "Definisi": "Awan ribut yang sangat tebal dan berkembang secara menegak sehingga mencapai altitud tinggi.",
            "Ciri": "Berbentuk menara besar dengan bahagian atas yang boleh menyerupai andas.",
            "Warna": "Kelabu gelap atau putih tebal dengan bahagian bawah yang gelap.",
            "Pembentukan": "Terbentuk melalui pergerakan udara panas dan lembap yang naik dengan kuat dalam atmosfera tidak stabil.",
            "Cuaca": "Berkaitan ribut petir, kilat, angin kencang dan hujan lebat.",
            "Hujan": "Berpotensi menghasilkan hujan lebat, hujan batu dan kerpasan yang kuat.",
            "Kesan": "Boleh menyebabkan ribut petir, banjir kilat dan gangguan aktiviti manusia.",
            "Fakta": "Cumulonimbus merupakan awan utama yang menghasilkan ribut petir."
        }
    }

    # ==================================================
    # DATA PENGENALAN AWAN
    # ==================================================

    INTRO_CLOUD = {
        "Definisi Awan": """
Awan ialah himpunan titisan air halus atau hablur ais yang terapung
di atmosfera. Awan terbentuk apabila udara yang mengandungi wap air
menyejuk sehingga mencapai tahap ketepuan dan wap air mengalami
pemeluwapan atau pemendapan.
""",

        "Proses Pembentukan Awan": [
            ("1. Penyejatan",
             "Haba matahari menyebabkan air dari laut, sungai dan tasik bertukar menjadi wap air."),
            ("2. Udara naik",
             "Udara yang mengandungi wap air naik ke atmosfera melalui perolakan, pertembungan udara atau proses pengangkatan."),
            ("3. Penyejukan",
             "Udara yang naik mengembang akibat tekanan atmosfera yang semakin rendah lalu mengalami penyejukan."),
            ("4. Pemeluwapan",
             "Apabila udara mencapai tahap ketepuan, wap air memeluwap pada zarah kecil seperti habuk dan garam laut."),
            ("5. Pembentukan awan",
             "Titisan air dan hablur ais berkumpul lalu membentuk awan yang dapat diperhatikan di atmosfera.")
        ],

        "Kepentingan Awan": [
            "Membantu kitaran hidrologi melalui pembentukan hujan dan kerpasan.",
            "Mempengaruhi keseimbangan tenaga bumi melalui pantulan dan penyerapan sinaran.",
            "Mempengaruhi suhu permukaan bumi dengan mengurangkan atau memerangkap sebahagian haba.",
            "Menjadi petunjuk kepada perubahan keadaan cuaca dan atmosfera.",
            "Membekalkan air kepada ekosistem melalui proses kerpasan."
        ],

        "Faktor Pembentukan Awan": [
            ("Kelembapan udara",
             "Kandungan wap air yang mencukupi diperlukan untuk proses pembentukan awan."),
            ("Suhu udara",
             "Suhu mempengaruhi keupayaan udara menampung wap air dan proses penyejukan."),
            ("Pergerakan udara",
             "Udara yang naik akan mengembang dan menyejuk, lalu menggalakkan pembentukan awan."),
            ("Tekanan atmosfera",
             "Perubahan tekanan mempengaruhi pengembangan dan penyejukan udara."),
            ("Nukleus pemeluwapan",
             "Zarah kecil seperti habuk dan garam laut menyediakan permukaan untuk wap air memeluwap.")
        ]
    }

    # ==================================================
    # DATA KUMPULAN AWAN
    # ==================================================

    CLOUD_GROUPS = {

        "Awan Aras Tinggi": {
            "Nama Inggeris": "High Clouds",
            "Ketinggian": "Sekitar 6–13 km di kawasan latitud sederhana.",
            "Definisi": "Awan yang terbentuk pada altitud tinggi dan kebanyakannya terdiri daripada hablur ais.",
            "Ciri": "Biasanya nipis, putih dan mempunyai struktur halus atau kecil.",
            "Kandungan": "Hablur ais.",
            "Cuaca": "Boleh menunjukkan perubahan keadaan atmosfera.",
            "Jenis": ["Cirrus", "Cirrostratus", "Cirrocumulus"]
        },

        "Awan Aras Pertengahan": {
            "Nama Inggeris": "Middle Clouds",
            "Ketinggian": "Sekitar 2–7 km di kawasan latitud sederhana.",
            "Definisi": "Awan yang terbentuk pada aras pertengahan atmosfera.",
            "Ciri": "Boleh berbentuk gumpalan atau lapisan yang luas.",
            "Kandungan": "Titisan air dan kadangkala hablur ais.",
            "Cuaca": "Boleh dikaitkan dengan perubahan cuaca dan sistem hujan.",
            "Jenis": ["Altocumulus", "Altostratus"]
        },

        "Awan Aras Rendah": {
            "Nama Inggeris": "Low Clouds",
            "Ketinggian": "Asas awan lazimnya dari permukaan bumi hingga sekitar 2 km.",
            "Definisi": "Awan yang mempunyai asas pada bahagian rendah troposfera.",
            "Ciri": "Biasanya tebal, berlapis atau bergumpal.",
            "Kandungan": "Kebanyakannya titisan air.",
            "Cuaca": "Boleh menghasilkan cuaca mendung, gerimis atau hujan.",
            "Jenis": ["Nimbostratus", "Stratocumulus", "Stratus"]
        },

        "Awan Perkembangan Menegak": {
            "Nama Inggeris": "Vertical Development Clouds",
            "Ketinggian": "Bermula pada aras rendah dan boleh berkembang sehingga altitud tinggi.",
            "Definisi": "Awan yang berkembang secara menegak akibat pergerakan udara naik.",
            "Ciri": "Mempunyai struktur bergumpal atau berbentuk menara.",
            "Kandungan": "Titisan air dan, pada bahagian tinggi, hablur ais.",
            "Cuaca": "Boleh dikaitkan dengan cuaca cerah, hujan atau ribut petir bergantung pada perkembangannya.",
            "Jenis": ["Cumulus", "Cumulonimbus"]
        }
    }

    # ==================================================
    # 01 PENGENALAN AWAN
    # ==================================================

    if encyclopedia_menu == "01 | Pengenalan Awan":

        st.subheader("☁️ Definisi Awan")
        st.write(INTRO_CLOUD["Definisi Awan"])

        st.divider()

        st.subheader("🌧️ Proses Pembentukan Awan")

        for title, description in INTRO_CLOUD["Proses Pembentukan Awan"]:
            with st.expander(title, expanded=True):
                st.write(description)

        st.divider()

        st.subheader("🌍 Kepentingan Awan dalam Sistem Iklim")

        for i, item in enumerate(INTRO_CLOUD["Kepentingan Awan"], 1):
            st.markdown(f"**{i}.** {item}")

        st.divider()

        st.subheader("🌡️ Faktor yang Mempengaruhi Pembentukan Awan")

        factor_columns = st.columns(2)

        for i, (title, description) in enumerate(
            INTRO_CLOUD["Faktor Pembentukan Awan"]
        ):
            with factor_columns[i % 2]:
                st.markdown(
                    info_card("🔹", title, description),
                    unsafe_allow_html=True
                )

    # ==================================================
    # 02 GALERI 10 JENIS AWAN
    # ==================================================

    elif encyclopedia_menu == "02 | 10 Jenis Awan":

        st.subheader("☁️ Galeri 10 Jenis Awan")

        st.write(
            "Terokai sepuluh jenis awan utama berdasarkan "
            "ciri fizikal, ketinggian dan keadaan cuaca."
        )

        selected_cloud = st.selectbox(
            "🔍 Pilih jenis awan untuk diterokai",
            list(CLOUD_GALLERY.keys()),
            key="gallery_cloud"
        )

        detail = CLOUD_GALLERY[selected_cloud]

        st.divider()

        st.markdown(
            f"## {detail['Emoji']} {selected_cloud} ({detail['Kod']})"
        )

        st.markdown(f"**Kumpulan:** {detail['Aras']}")

        st.divider()

        st.markdown("### 📖 Pengenalan")
        st.info(detail["Definisi"])

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### 🔎 Ciri-ciri fizikal")
            st.write(detail["Ciri"])

        with c2:
            st.markdown("### 🎨 Warna dan bentuk")
            st.write(detail["Warna"])

        st.divider()

        st.markdown("### 📊 Maklumat saintifik")

        st.write(f"**Kod awan:** {detail['Kod']}")
        st.write(f"**Ketinggian:** {detail['Ketinggian']}")
        st.write(f"**Proses pembentukan:** {detail['Pembentukan']}")
        st.write(f"**Keadaan cuaca:** {detail['Cuaca']}")
        st.write(f"**Potensi hujan:** {detail['Hujan']}")

        st.divider()

        st.markdown("### 🌍 Kesan terhadap atmosfera")
        st.write(detail["Kesan"])

        st.success(f"💡 Fakta menarik: {detail['Fakta']}")

        st.caption(
            "Ketinggian awan merupakan anggaran dan boleh berubah "
            "mengikut latitud serta keadaan atmosfera."
        )

    # ==================================================
    # 03 MAKLUMAT TERPERINCI
    # ==================================================

    elif encyclopedia_menu == "03 | Maklumat Terperinci":

        st.subheader("📚 Maklumat Terperinci 10 Jenis Awan")

        st.write(
            "Ketahui maklumat saintifik, ciri fizikal, "
            "ketinggian dan pengaruh setiap jenis awan terhadap cuaca."
        )

        selected_cloud = st.selectbox(
            "Pilih jenis awan untuk diterokai",
            list(CLOUD_GALLERY.keys()),
            key="detailed_cloud"
        )

        detail = CLOUD_GALLERY[selected_cloud]

        st.divider()

        st.markdown(
            f"## {detail['Emoji']} {selected_cloud} ({detail['Kod']})"
        )

        st.markdown(f"**Kumpulan awan:** {detail['Aras']}")

        detailed_fields = [
            ("01", "Nama dan kod awan",
             f"{selected_cloud} ({detail['Kod']})"),

            ("02", "Definisi dan penerangan",
             detail["Definisi"]),

            ("03", "Ciri-ciri fizikal",
             detail["Ciri"]),

            ("04", "Warna dan bentuk",
             detail["Warna"]),

            ("05", "Ketinggian pembentukan",
             detail["Ketinggian"]),

            ("06", "Kumpulan atau aras awan",
             detail["Aras"]),

            ("07", "Proses pembentukan",
             detail["Pembentukan"]),

            ("08", "Keadaan cuaca",
             detail["Cuaca"]),

            ("09", "Potensi menghasilkan hujan",
             detail["Hujan"]),

            ("10", "Kesan terhadap atmosfera",
             detail["Kesan"]),

            ("11", "Fakta menarik",
             detail["Fakta"])
        ]

        for number, title, description in detailed_fields:

            with st.expander(
                f"{number} | {title}",
                expanded=(number in ["01", "02"])
            ):
                st.write(description)

        st.divider()

        st.markdown("### 🌍 Rumusan")

        st.info(
            f"{selected_cloud} merupakan jenis awan dalam kumpulan "
            f"{detail['Aras'].lower()}. "
            f"Dari aspek cuaca, {detail['Cuaca'].lower()}"
        )

    # ==================================================
    # 04 PENGELASAN AWAN
    # ==================================================

    elif encyclopedia_menu == "04 | Pengelasan Awan":

        st.subheader("🌤️ Pengelasan Awan Berdasarkan Ketinggian")

        st.write(
            "Awan dikelaskan berdasarkan ketinggian asas awan "
            "dan ciri perkembangannya dalam atmosfera."
        )

        selected_group = st.selectbox(
            "Pilih kumpulan awan",
            list(CLOUD_GROUPS.keys()),
            key="cloud_group"
        )

        group = CLOUD_GROUPS[selected_group]

        st.divider()

        st.markdown(f"## ☁️ {selected_group}")
        st.caption(group["Nama Inggeris"])

        st.info(group["Definisi"])

        st.write(f"**Ketinggian:** {group['Ketinggian']}")
        st.write(f"**Ciri-ciri:** {group['Ciri']}")
        st.write(f"**Kandungan:** {group['Kandungan']}")
        st.write(f"**Keadaan cuaca:** {group['Cuaca']}")

        st.divider()

        st.markdown("### Jenis awan dalam kumpulan ini")

        for cloud in group["Jenis"]:

            detail = CLOUD_GALLERY[cloud]

            with st.expander(
                f"{detail['Emoji']} {cloud} ({detail['Kod']})"
            ):
                st.write(detail["Definisi"])
                st.write(f"**Ketinggian:** {detail['Ketinggian']}")
                st.write(f"**Ciri:** {detail['Ciri']}")

        st.warning(
            "Nota: Ketinggian awan merupakan anggaran bagi kawasan "
            "latitud sederhana. Pengelasan awan boleh berbeza "
            "mengikut struktur dan ketinggian asas awan. "
            "Nimbostratus mempunyai asas rendah tetapi boleh "
            "menjangkau aras pertengahan."
        )

    # ==================================================
    # 05 JADUAL PERBANDINGAN
    # ==================================================

    elif encyclopedia_menu == "05 | Jadual Perbandingan":

        st.subheader("📊 Perbandingan 10 Jenis Awan")

        comparison_data = []

        for cloud, detail in CLOUD_GALLERY.items():

            comparison_data.append({
                "Jenis Awan": cloud,
                "Kod": detail["Kod"],
                "Aras Awan": detail["Aras"],
                "Ketinggian": detail["Ketinggian"],
                "Potensi Hujan": detail["Hujan"]
            })

        comparison_df = pd.DataFrame(comparison_data)

        st.dataframe(
            comparison_df,
            hide_index=True,
            use_container_width=True
        )

        st.divider()

        st.subheader("🌍 Ringkasan Pengelasan")

        c1, c2 = st.columns(2)

        with c1:

            st.markdown(
                info_card(
                    "🌤️",
                    "Awan aras tinggi",
                    "Cirrus, Cirrostratus dan Cirrocumulus."
                ),
                unsafe_allow_html=True
            )

            st.markdown(
                info_card(
                    "🌥️",
                    "Awan aras pertengahan",
                    "Altocumulus dan Altostratus."
                ),
                unsafe_allow_html=True
            )

        with c2:

            st.markdown(
                info_card(
                    "🌫️",
                    "Awan aras rendah",
                    "Stratocumulus dan Stratus. Nimbostratus mempunyai asas rendah tetapi boleh menjangkau aras pertengahan."
                ),
                unsafe_allow_html=True
            )

            st.markdown(
                info_card(
                    "⛈️",
                    "Perkembangan menegak",
                    "Cumulus dan Cumulonimbus."
                ),
                unsafe_allow_html=True
            )

        st.warning(
            "Nota saintifik: Ketinggian awan merupakan anggaran "
            "dan boleh berubah mengikut latitud serta keadaan "
            "atmosfera. Pengelasan aras merujuk terutamanya "
            "kepada ketinggian asas awan, bukan semestinya "
            "bahagian atasnya."
        )

        st.caption(
            "Rujukan pengelasan: World Meteorological Organization "
            "(WMO), International Cloud Atlas."
        )

# ==================================================
# TENTANG SISTEM
# ==================================================

elif menu == MENU_ABOUT:

    page_header(
        "ℹ️",
        "Tentang CLOUDNOVA 360°",
        "Maklumat sistem dan model AI"
    )

    a1, a2, a3 = st.columns(3)

    a1.markdown(
        stat_card("Model", "MobileNetV2"),
        unsafe_allow_html=True
    )

    a2.markdown(
        stat_card("Imej latihan", "971"),
        unsafe_allow_html=True
    )

    a3.markdown(
        stat_card("Ketepatan ujian", "60.51%"),
        unsafe_allow_html=True
    )

    show_html(
        info_card(
            "🌥️",
            "Tentang sistem",
            "CLOUDNOVA 360° merupakan sistem inovasi bagi analisis "
            "jenis dan litupan awan. Sistem ini menggunakan model "
            "MobileNetV2 dengan teknologi pembelajaran mendalam, "
            "dilatih menggunakan 971 imej daripada 10 kategori awan."
        )
    )

    st.warning(
        "Ketepatan 60.51% ialah keputusan ujian model pada dataset "
        "yang digunakan. Ia bukan jaminan ketepatan bagi semua "
        "keadaan langit."
    )

    show_html(
        info_card(
            "🎓",
            "Tujuan",
            "Sistem ini dibangunkan untuk tujuan pembelajaran, "
            "penyelidikan dan demonstrasi analisis awan."
        )
    )


# ==================================================
# FOOTER
# ==================================================

show_html(
    '<div class="cn-footer">'
    'CLOUDNOVA 360° | Sistem Analisis Jenis dan Litupan Awan'
    '</div>'
)
