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
# Warna teks diwarisi daripada tema Streamlit.
# Kad menggunakan latar lut sinar supaya sesuai kedua-dua mod.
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

# ID fail sahaja (tanpa "/view?usp=drive_link")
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

# Ikon dan kumpulan aras untuk paparan sahaja
CLOUD_META = {
    "Altocumulus":   {"emoji": "⛅", "level": "Aras pertengahan"},
    "Altostratus":   {"emoji": "🌥️", "level": "Aras pertengahan"},
    "Cirrocumulus":  {"emoji": "🌤️", "level": "Aras tinggi"},
    "Cirrostratus":  {"emoji": "🌫️", "level": "Aras tinggi"},
    "Cirrus":        {"emoji": "🪽", "level": "Aras tinggi"},
    "Cumulonimbus":  {"emoji": "⛈️", "level": "Pembangunan menegak"},
    "Cumulus":       {"emoji": "☁️", "level": "Aras rendah"},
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
# Fungsi ini sengaja melemparkan ralat (bukan memulangkan None)
# supaya kegagalan TIDAK disimpan dalam cache dan boleh dicuba semula.
# Tiada elemen UI (st.info / st.error) di dalam fungsi cache.

@st.cache_resource(show_spinner="Sedang memuat turun / membuka model AI CLOUDNOVA...")
def load_cloud_model():

    # 1) Cari fail model dalam folder yang sama dengan app.py (repo GitHub)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    local_path = os.path.join(base_dir, MODEL_PATH)

    model_file = None

    if os.path.exists(local_path) and os.path.getsize(local_path) > 1_000_000:
        model_file = local_path

    # 2) Jika tiada, cuba muat turun daripada Google Drive
    if model_file is None:

        download_path = os.path.join("/tmp", MODEL_PATH)

        if os.path.exists(download_path) and os.path.getsize(download_path) > 1_000_000:
            model_file = download_path

        else:
            attempts = [
                lambda: gdown.download(
                    id=DRIVE_FILE_ID, output=download_path, quiet=True
                ),
                lambda: gdown.download(
                    f"https://drive.google.com/uc?id={DRIVE_FILE_ID}",
                    download_path, quiet=True, use_cookies=False
                ),
                lambda: gdown.download(
                    f"https://drive.google.com/file/d/{DRIVE_FILE_ID}/view",
                    download_path, quiet=True, fuzzy=True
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
                    "'Anyone with the link' dan cuba lagi (kuota muat turun "
                    "Drive mungkin sudah habis).\n\n"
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


# Serasi dengan versi Streamlit lama (use_container_width)
# dan baharu (width="stretch").
def _stretch_args():
    try:
        major, minor = [int(x) for x in st.__version__.split(".")[:2]]
        if (major, minor) >= (1, 50):
            return {"width": "stretch"}
    except Exception:
        pass
    return {"use_container_width": True}


STRETCH = _stretch_args()


# ==================================================
# KOMPONEN PAPARAN (HTML)
# Nota: HTML ditulis tanpa baris kosong dan tanpa
# lekukan supaya tidak ditafsir sebagai blok kod.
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
        + meter("🎯 Keyakinan AI", confidence, "linear-gradient(90deg,#1e78c8,#4fb3e8)")
        + meter("🌤️ Anggaran litupan awan", cover, cover_color)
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

    show_html(top5_html(result["Semua Ramalan"]))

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

    col1.markdown(stat_card("Kategori awan", "10"), unsafe_allow_html=True)
    col2.markdown(stat_card("Saiz input AI", "160×160"), unsafe_allow_html=True)
    col3.markdown(stat_card("Model AI", "MobileNetV2"), unsafe_allow_html=True)
    col4.markdown(stat_card("Imej latihan", "971"), unsafe_allow_html=True)

    st.markdown("### Fungsi Sistem")

    f1, f2, f3 = st.columns(3)

    f1.markdown(
        info_card(
            "🔍", "Analisis Jenis Awan",
            "Model AI mengelaskan imej kepada salah satu daripada "
            "10 jenis awan beserta skor keyakinan."
        ),
        unsafe_allow_html=True
    )

    f2.markdown(
        info_card(
            "🌤️", "Anggaran Litupan",
            "Peratus litupan awan dianggar menggunakan pemprosesan "
            "imej HSV."
        ),
        unsafe_allow_html=True
    )

    f3.markdown(
        info_card(
            "🕘", "Sejarah dan CSV",
            "Setiap analisis direkodkan mengikut sesi dan boleh "
            "dimuat turun dalam format CSV."
        ),
        unsafe_allow_html=True
    )

    st.markdown("### Cara Guna")

    s1, s2, s3 = st.columns(3)

    s1.markdown(
        info_card("1️⃣", "Pilih menu", "Buka menu Analisis Awan di sebelah kiri."),
        unsafe_allow_html=True
    )
    s2.markdown(
        info_card("2️⃣", "Muat naik gambar", "Gunakan gambar langit berformat JPG atau PNG."),
        unsafe_allow_html=True
    )
    s3.markdown(
        info_card("3️⃣", "Mula analisis", "Tekan butang dan tunggu keputusan dipaparkan."),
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

            # Muat model (ralat tidak dicache, boleh cuba semula)
            try:
                model = load_cloud_model()

            except Exception as error:

                st.error("GAGAL MEMUAT TURUN ATAU MEMBUKA MODEL AI.")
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

        c1.markdown(stat_card("Jumlah analisis", str(len(df))), unsafe_allow_html=True)
        c2.markdown(stat_card("Jenis paling kerap", most_common), unsafe_allow_html=True)
        c3.markdown(stat_card("Purata litupan", f"{average_cover:.1f}%"), unsafe_allow_html=True)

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
# ENSIKLOPEDIA AWAN INTERAKTIF V2
# ==================================================

elif menu == MENU_ENCYCLOPEDIA:
    st.header("☁️ Ensiklopedia Awan CLOUDNOVA 360°")

    st.write("""
    Terokai dunia awan melalui maklumat saintifik,
    gambar, pengelasan, galeri dan pembelajaran interaktif.
    """)

    # ----------------------------------------------
    # DATA 10 JENIS AWAN
    # ----------------------------------------------

    CLOUD_DATA = {

        "Cirrus": {
            "Kod": "Ci",
            "Aras": "Tinggi",
            "Ketinggian": "Sekitar 6–18 km di kawasan tropika",
            "Definisi": "Awan nipis, halus dan berserabut yang terbentuk pada aras tinggi.",
            "Ciri": "Kelihatan seperti helaian rambut, bulu atau jalur halus.",
            "Warna": "Putih dan kadangkala sedikit kekuningan ketika matahari terbit atau terbenam.",
            "Pembentukan": "Terbentuk daripada hablur ais pada atmosfera yang sangat sejuk.",
            "Cuaca": "Lazimnya muncul ketika cuaca baik tetapi boleh menandakan perubahan cuaca.",
            "Hujan": "Tidak menghasilkan hujan yang sampai ke permukaan bumi.",
            "Atmosfera": "Menunjukkan kewujudan kelembapan dan pergerakan udara pada aras tinggi.",
            "Fakta": "Cirrus terdiri terutamanya daripada hablur ais."
        },

        "Cirrostratus": {
            "Kod": "Cs",
            "Aras": "Tinggi",
            "Ketinggian": "Sekitar 6–18 km di kawasan tropika",
            "Definisi": "Awan nipis dan lut sinar yang membentuk lapisan luas di langit.",
            "Ciri": "Menutupi sebahagian besar langit seperti selaput nipis.",
            "Warna": "Putih susu dan lut sinar.",
            "Pembentukan": "Terbentuk daripada hablur ais yang tersebar pada aras tinggi.",
            "Cuaca": "Boleh dikaitkan dengan perubahan cuaca dan kedatangan sistem hujan.",
            "Hujan": "Tidak menghasilkan hujan yang sampai ke permukaan bumi.",
            "Atmosfera": "Boleh menghasilkan fenomena halo di sekeliling matahari atau bulan.",
            "Fakta": "Fenomena halo berlaku apabila cahaya dibiaskan oleh hablur ais."
        },

        "Cirrocumulus": {
            "Kod": "Cc",
            "Aras": "Tinggi",
            "Ketinggian": "Sekitar 6–18 km di kawasan tropika",
            "Definisi": "Awan aras tinggi yang terdiri daripada gumpalan kecil atau corak beralun.",
            "Ciri": "Kelihatan seperti sisik ikan atau butiran kecil yang tersusun.",
            "Warna": "Putih tanpa bayang kelabu yang ketara.",
            "Pembentukan": "Terbentuk daripada hablur ais atau campuran titisan air lampau sejuk dan hablur ais.",
            "Cuaca": "Boleh muncul dalam keadaan atmosfera yang berubah-ubah.",
            "Hujan": "Kebiasaannya tidak menghasilkan hujan di permukaan bumi.",
            "Atmosfera": "Menunjukkan corak gelombang dan pergerakan udara pada aras tinggi.",
            "Fakta": "Cirrocumulus sering dikenali melalui corak kecil seperti sisik ikan."
        },

        "Altocumulus": {
            "Kod": "Ac",
            "Aras": "Sederhana",
            "Ketinggian": "Sekitar 2–8 km di kawasan tropika",
            "Definisi": "Awan bergumpal yang terbentuk pada aras pertengahan atmosfera.",
            "Ciri": "Mempunyai gumpalan berbentuk bulat, bertompok atau berlapis.",
            "Warna": "Putih hingga kelabu.",
            "Pembentukan": "Terbentuk daripada titisan air dan kadangkala hablur ais.",
            "Cuaca": "Boleh muncul ketika cuaca baik atau ketika atmosfera tidak stabil.",
            "Hujan": "Biasanya tidak menghasilkan hujan di permukaan bumi.",
            "Atmosfera": "Sesetengah bentuk Altocumulus menunjukkan ketidakstabilan atmosfera.",
            "Fakta": "Altocumulus castellanus boleh menjadi petunjuk kepada perkembangan ribut petir."
        },

        "Altostratus": {
            "Kod": "As",
            "Aras": "Sederhana",
            "Ketinggian": "Sekitar 2–8 km di kawasan tropika; boleh menjangkau lebih tinggi.",
            "Definisi": "Awan berlapis yang meliputi kawasan langit yang luas.",
            "Ciri": "Mempunyai lapisan yang agak seragam dan matahari kelihatan samar-samar.",
            "Warna": "Kelabu atau kebiruan.",
            "Pembentukan": "Terbentuk apabila udara lembap naik secara meluas dan mengalami penyejukan.",
            "Cuaca": "Sering dikaitkan dengan sistem cuaca yang membawa hujan berterusan.",
            "Hujan": "Boleh menghasilkan kerpasan, khususnya apabila semakin tebal.",
            "Atmosfera": "Menunjukkan kewujudan lapisan udara lembap yang luas.",
            "Fakta": "Matahari biasanya kelihatan seperti cakera kabur di sebalik awan ini."
        },

        "Nimbostratus": {
            "Kod": "Ns",
            "Aras": "Sederhana dan merentasi aras lain",
            "Ketinggian": "Biasanya aras sederhana; boleh meluas ke aras rendah dan tinggi.",
            "Definisi": "Awan tebal dan gelap yang meliputi kawasan langit yang luas.",
            "Ciri": "Berbentuk lapisan tebal dan biasanya menutupi matahari.",
            "Warna": "Kelabu gelap hingga kelabu kebiruan.",
            "Pembentukan": "Terbentuk apabila udara lembap naik dan mengalami pemeluwapan secara meluas.",
            "Cuaca": "Berkait dengan hujan atau salji yang berterusan.",
            "Hujan": "Berpotensi menghasilkan hujan berterusan dalam tempoh yang lama.",
            "Atmosfera": "Menunjukkan kewujudan sistem kerpasan yang meluas.",
            "Fakta": "Nimbostratus merupakan salah satu awan utama yang menghasilkan hujan berterusan."
        },

        "Stratocumulus": {
            "Kod": "Sc",
            "Aras": "Rendah",
            "Ketinggian": "Biasanya dari permukaan hingga sekitar 2 km.",
            "Definisi": "Awan rendah yang terdiri daripada gumpalan besar dan lapisan yang luas.",
            "Ciri": "Gumpalan awan kelihatan bersambung atau tersusun dalam kelompok.",
            "Warna": "Putih hingga kelabu.",
            "Pembentukan": "Terbentuk melalui percampuran udara dan proses pemeluwapan pada aras rendah.",
            "Cuaca": "Lazimnya berkait dengan cuaca mendung tetapi tidak semestinya hujan.",
            "Hujan": "Boleh menghasilkan renyai atau gerimis.",
            "Atmosfera": "Mempengaruhi jumlah cahaya matahari yang sampai ke permukaan bumi.",
            "Fakta": "Stratocumulus merupakan antara jenis awan rendah yang kerap diperhatikan."
        },

        "Stratus": {
            "Kod": "St",
            "Aras": "Rendah",
            "Ketinggian": "Dari permukaan bumi hingga sekitar 2 km.",
            "Definisi": "Awan rendah yang membentuk lapisan seragam seperti kabus yang terangkat.",
            "Ciri": "Kelihatan rata, menyeluruh dan tidak mempunyai gumpalan yang jelas.",
            "Warna": "Kelabu atau putih kusam.",
            "Pembentukan": "Terbentuk apabila udara lembap berhampiran permukaan bumi mengalami penyejukan.",
            "Cuaca": "Berkait dengan cuaca mendung dan keadaan berkabus.",
            "Hujan": "Boleh menghasilkan gerimis ringan.",
            "Atmosfera": "Mengurangkan jarak penglihatan dan jumlah cahaya matahari.",
            "Fakta": "Stratus yang menyentuh permukaan bumi dikenali sebagai kabus."
        },

        "Cumulus": {
            "Kod": "Cu",
            "Aras": "Perkembangan menegak",
            "Ketinggian": "Asas biasanya di bawah 2 km; puncak boleh mencapai aras lebih tinggi.",
            "Definisi": "Awan bergumpal yang mempunyai dasar agak rata dan bahagian atas membulat.",
            "Ciri": "Bentuk seperti kapas dengan sempadan yang jelas.",
            "Warna": "Putih terang dengan bahagian dasar kelabu.",
            "Pembentukan": "Terbentuk apabila udara panas dan lembap naik melalui proses perolakan.",
            "Cuaca": "Cumulus kecil lazimnya dikaitkan dengan cuaca baik.",
            "Hujan": "Cumulus yang berkembang lebih besar boleh menghasilkan hujan.",
            "Atmosfera": "Menunjukkan pergerakan udara menegak dan proses perolakan.",
            "Fakta": "Cumulus humilis sering dikenali sebagai awan cuaca baik."
        },

        "Cumulonimbus": {
            "Kod": "Cb",
            "Aras": "Perkembangan menegak",
            "Ketinggian": "Asas biasanya di bawah 2 km; puncak boleh mencapai aras tinggi.",
            "Definisi": "Awan tebal yang berkembang secara menegak dan berkait dengan ribut petir.",
            "Ciri": "Bentuk menjulang tinggi dan bahagian atas kadangkala menyerupai landasan.",
            "Warna": "Putih terang pada bahagian atas dan kelabu gelap pada bahagian bawah.",
            "Pembentukan": "Terbentuk melalui pergerakan udara panas dan lembap yang naik dengan kuat.",
            "Cuaca": "Berkait dengan ribut petir, hujan lebat dan angin kencang.",
            "Hujan": "Berpotensi menghasilkan hujan lebat, hujan batu dan kerpasan lain.",
            "Atmosfera": "Boleh menghasilkan kilat, guruh, arus udara menaik dan menurun yang kuat.",
            "Fakta": "Bahagian atas Cumulonimbus boleh membentuk struktur seperti landasan yang dikenali sebagai anvil."
        }
    }

    # ----------------------------------------------
    # FUNGSI PAPARAN GAMBAR
    # ----------------------------------------------

    def show_cloud_image(cloud_name, width=None):

        image_path = os.path.join(
            "cloud_images",
            cloud_name + ".jpg"
        )

        if os.path.exists(image_path):
            st.image(
                image_path,
                caption=cloud_name,
                use_container_width=True
            )
        else:
            st.info(
                "Gambar belum dimasukkan. "
                "Simpan gambar sebagai "
                + cloud_name + ".jpg "
                "dalam folder cloud_images."
            )

    # ----------------------------------------------
    # MENU ENSIKLOPEDIA
    # ----------------------------------------------

    encyclopedia_menu = st.tabs([
        "Pengenalan Awan",
        "10 Jenis Awan",
        "Pengelasan Ketinggian",
        "Galeri Awan",
        "Pembelajaran Interaktif",
        "Pengetahuan Klimatologi",
        "Rujukan"
    ])

    # ==============================================
    # A. PENGENALAN AWAN
    # ==============================================

    with encyclopedia_menu[0]:

        st.subheader("A. Pengenalan Awan")

        st.markdown("### 1. Definisi Awan")

        st.write("""
        Awan merupakan himpunan titisan air yang sangat kecil,
        hablur ais atau gabungan kedua-duanya yang terapung
        di atmosfera.

        Awan terbentuk apabila wap air mengalami proses
        pemeluwapan dan membentuk titisan air atau hablur ais.
        """)

        st.markdown("### 2. Proses Pembentukan Awan")

        st.write("""
        Proses pembentukan awan melibatkan beberapa peringkat:

        1. Penyejatan air daripada laut, sungai, tasik dan permukaan bumi.
        2. Wap air naik ke atmosfera bersama pergerakan udara.
        3. Udara mengalami penyejukan apabila naik.
        4. Wap air mengalami pemeluwapan pada zarah kecil di atmosfera.
        5. Titisan air atau hablur ais berkumpul lalu membentuk awan.
        """)

        st.markdown("### 3. Kepentingan Awan dalam Sistem Iklim")

        st.write("""
        - Membantu mengawal keseimbangan tenaga bumi.
        - Mempengaruhi suhu permukaan bumi.
        - Terlibat dalam proses pembentukan hujan.
        - Menyumbang kepada kitaran hidrologi.
        - Mempengaruhi keadaan cuaca dan iklim.
        """)

        st.markdown("### 4. Faktor yang Mempengaruhi Pembentukan Awan")

        factors = {
            "Kelembapan udara":
                "Jumlah wap air dalam atmosfera mempengaruhi pembentukan awan.",

            "Suhu udara":
                "Penyejukan udara boleh menyebabkan wap air mengalami pemeluwapan.",

            "Pergerakan udara":
                "Udara yang naik membantu proses penyejukan dan pembentukan awan.",

            "Tekanan atmosfera":
                "Perubahan tekanan mempengaruhi pengembangan dan penyejukan udara.",

            "Zarah pemeluwapan":
                "Zarah kecil seperti habuk dan garam laut boleh menjadi permukaan pemeluwapan."
        }

        for factor, description in factors.items():
            with st.expander(factor):
                st.write(description)

    # ==============================================
    # B. 10 KATEGORI JENIS AWAN
    # ==============================================

    with encyclopedia_menu[1]:

        st.subheader("B. 10 Kategori Jenis Awan")

        search_cloud = st.text_input(
            "🔍 Cari nama jenis awan",
            placeholder="Contoh: Cirrus"
        )

        level_filter = st.selectbox(
            "Tapis berdasarkan pengelasan",
            [
                "Semua kategori",
                "Tinggi",
                "Sederhana",
                "Rendah",
                "Perkembangan menegak"
            ]
        )

        for cloud_name, info in CLOUD_DATA.items():

            if search_cloud.lower() not in cloud_name.lower():
                continue

            if (
                level_filter != "Semua kategori"
                and level_filter.lower() not in info["Aras"].lower()
            ):
                continue

            with st.expander(
                f'{cloud_name} ({info["Kod"]})'
            ):

                show_cloud_image(cloud_name)

                st.markdown("### Maklumat Terperinci")

                st.write("**Nama awan:**", cloud_name)
                st.write("**Kod antarabangsa:**", info["Kod"])
                st.write("**Definisi:**", info["Definisi"])
                st.write("**Ciri-ciri fizikal:**", info["Ciri"])
                st.write("**Warna dan bentuk:**", info["Warna"])
                st.write("**Ketinggian:**", info["Ketinggian"])
                st.write("**Kumpulan aras:**", info["Aras"])
                st.write("**Proses pembentukan:**", info["Pembentukan"])
                st.write("**Keadaan cuaca:**", info["Cuaca"])
                st.write("**Potensi hujan:**", info["Hujan"])
                st.write("**Kesan atmosfera:**", info["Atmosfera"])

                st.info(
                    "FAKTA MENARIK: " + info["Fakta"]
                )

    # ==============================================
    # D. PENGELASAN BERDASARKAN KETINGGIAN
    # ==============================================

    with encyclopedia_menu[2]:

        st.subheader("D. Pengelasan Awan Berdasarkan Ketinggian")

        level_groups = {
            "Awan Aras Tinggi": [
                "Cirrus",
                "Cirrostratus",
                "Cirrocumulus"
            ],

            "Awan Aras Sederhana": [
                "Altocumulus",
                "Altostratus",
                "Nimbostratus"
            ],

            "Awan Aras Rendah": [
                "Stratocumulus",
                "Stratus"
            ],

            "Awan Perkembangan Menegak": [
                "Cumulus",
                "Cumulonimbus"
            ]
        }

        st.info("""
        Nota: Julat ketinggian awan berubah mengikut latitud.
        Julat di bawah ialah gambaran umum bagi kawasan tropika.
        """)

        for group, clouds in level_groups.items():

            with st.expander(group, expanded=True):

                for cloud in clouds:

                    st.write(
                        f'**{cloud} ({CLOUD_DATA[cloud]["Kod"]})**'
                    )

                    st.caption(
                        CLOUD_DATA[cloud]["Ketinggian"]
                    )

        st.markdown("### Perkara yang Perlu Diketahui")

        st.write("""
        Awan perkembangan menegak seperti Cumulus dan
        Cumulonimbus biasanya mempunyai asas pada aras rendah,
        tetapi bahagian puncaknya boleh mencapai aras sederhana
        dan tinggi.

        Nimbostratus pula lazimnya berada pada aras sederhana
        tetapi boleh meluas merentasi beberapa aras atmosfera.
        """)

    # ==============================================
    # E. GALERI AWAN
    # ==============================================

    with encyclopedia_menu[3]:

        st.subheader("E. Galeri Awan")

        st.write("""
        Galeri ini memaparkan contoh gambar bagi 10 kategori awan.
        """)

        gallery_filter = st.selectbox(
            "Pilih kategori galeri",
            [
                "Semua gambar",
                "Awan aras tinggi",
                "Awan aras sederhana",
                "Awan aras rendah",
                "Awan perkembangan menegak"
            ],
            key="gallery_filter"
        )

        for cloud_name, info in CLOUD_DATA.items():

            if gallery_filter == "Awan aras tinggi" and info["Aras"] != "Tinggi":
                continue

            if gallery_filter == "Awan aras sederhana" and info["Aras"] != "Sederhana":
                continue

            if (
    gallery_filter == "Awan aras sederhana"
    and "Sederhana" not in info["Aras"]
):
    continue

            if (
                gallery_filter == "Awan perkembangan menegak"
                and info["Aras"] != "Perkembangan menegak"
            ):
                continue

            with st.container():

                st.markdown(f"### {cloud_name}")

                show_cloud_image(cloud_name)

                st.caption(info["Definisi"])

                st.divider()

        st.markdown("### Perbandingan Keadaan Langit")

        st.write("""
        **Cuaca cerah:** Lazimnya boleh diperhatikan awan Cumulus
        kecil dan awan Cirrus.

        **Cuaca mendung:** Awan seperti Stratus, Stratocumulus
        dan Altostratus boleh meliputi kawasan langit.

        **Cuaca hujan:** Awan Nimbostratus dan Cumulonimbus
        mempunyai kaitan dengan kejadian hujan.
        """)

    # ==============================================
    # F. PEMBELAJARAN INTERAKTIF
    # ==============================================

    with encyclopedia_menu[4]:

        st.subheader("F. Pembelajaran Interaktif")

        learning_tabs = st.tabs([
            "Kuiz Awan",
            "Padanan Awan",
            "Perbandingan",
            "Fakta Menarik"
        ])

        # ------------------------------------------
        # 1. KUIZ
        # ------------------------------------------

        with learning_tabs[0]:

            st.markdown("### Kuiz Pengenalan Jenis Awan")

            quiz_questions = {
                "Awan yang berkait dengan ribut petir ialah?":
                    ("Cumulonimbus", ["Cirrus", "Stratus", "Cumulonimbus", "Altocumulus"]),

                "Awan nipis dan berserabut pada aras tinggi ialah?":
                    ("Cirrus", ["Cirrus", "Cumulus", "Nimbostratus", "Stratus"]),

                "Awan yang lazim menghasilkan hujan berterusan ialah?":
                    ("Nimbostratus", ["Cirrocumulus", "Nimbostratus", "Cirrus", "Cumulus"]),

                "Awan yang berbentuk seperti kapas ialah?":
                    ("Cumulus", ["Altostratus", "Stratus", "Cumulus", "Cirrostratus"]),

                "Awan yang boleh menghasilkan fenomena halo ialah?":
                    ("Cirrostratus", ["Cirrostratus", "Cumulonimbus", "Stratocumulus", "Cumulus"])
            }

            question = st.selectbox(
                "Pilih soalan kuiz",
                list(quiz_questions.keys())
            )

            correct_answer, options = quiz_questions[question]

            answer = st.radio(
                "Pilih jawapan anda:",
                options,
                key="cloud_quiz_answer"
            )

            if st.button("SEMAK JAWAPAN", key="check_cloud_quiz"):

                if answer == correct_answer:
                    st.success("Betul! Tahniah!")
                else:
                    st.error(
                        f"Jawapan kurang tepat. Jawapan yang betul ialah {correct_answer}."
                    )

        # ------------------------------------------
        # 2. PERMAINAN PADANAN
        # ------------------------------------------

        with learning_tabs[1]:

            st.markdown("### Permainan Padanan Nama Awan")

            matching_cloud = st.selectbox(
                "Pilih jenis awan yang mempunyai ciri berikut:",
                list(CLOUD_DATA.keys()),
                key="matching_cloud"
            )

            st.info(
                CLOUD_DATA[matching_cloud]["Ciri"]
            )

            matching_answer = st.selectbox(
                "Apakah nama awan tersebut?",
                list(CLOUD_DATA.keys()),
                key="matching_answer"
            )

            if st.button("SEMAK PADANAN", key="check_matching"):

                if matching_cloud == matching_answer:
                    st.success("Padanan betul!")
                else:
                    st.error(
                        "Belum tepat. Cuba perhatikan ciri-ciri awan sekali lagi."
                    )

        # ------------------------------------------
        # 3. PERBANDINGAN
        # ------------------------------------------

        with learning_tabs[2]:

            st.markdown("### Perbandingan Dua Jenis Awan")

            col1, col2 = st.columns(2)

            with col1:
                cloud_a = st.selectbox(
                    "Pilih awan pertama",
                    list(CLOUD_DATA.keys()),
                    key="compare_a"
                )

            with col2:
                cloud_b = st.selectbox(
                    "Pilih awan kedua",
                    list(CLOUD_DATA.keys()),
                    index=1,
                    key="compare_b"
                )

            if cloud_a == cloud_b:
                st.warning("Sila pilih dua jenis awan yang berbeza.")

            else:

                comparison_fields = [
                    "Kod",
                    "Aras",
                    "Ketinggian",
                    "Definisi",
                    "Ciri",
                    "Warna",
                    "Cuaca",
                    "Hujan"
                ]

                comparison_df = pd.DataFrame({
                    "Aspek": comparison_fields,
                    cloud_a: [
                        CLOUD_DATA[cloud_a][field]
                        for field in comparison_fields
                    ],
                    cloud_b: [
                        CLOUD_DATA[cloud_b][field]
                        for field in comparison_fields
                    ]
                })

                st.dataframe(
                    comparison_df,
                    use_container_width=True,
                    hide_index=True
                )

        # ------------------------------------------
        # 4. FAKTA MENARIK
        # ------------------------------------------

        with learning_tabs[3]:

            st.markdown("### Fakta Menarik Berkaitan Awan")

            for cloud_name, info in CLOUD_DATA.items():

                st.write(
                    f"☁️ **{cloud_name}:** {info['Fakta']}"
                )

    # ==============================================
    # G. PENGETAHUAN KLIMATOLOGI
    # ==============================================

    with encyclopedia_menu[5]:

        st.subheader("G. Pengetahuan Klimatologi")

        climate_topics = {

            "1. Hubungan Awan dengan Suhu Atmosfera":
                """
                Awan mempengaruhi keseimbangan tenaga bumi.
                Pada waktu siang, awan boleh mengurangkan jumlah
                sinaran matahari yang sampai ke permukaan bumi.
                Pada waktu malam, awan boleh menyerap dan
                memancarkan semula sebahagian radiasi inframerah,
                lalu mempengaruhi kadar penyejukan permukaan.
                """,

            "2. Hubungan Awan dengan Hujan":
                """
                Awan terbentuk melalui proses pemeluwapan.
                Apabila titisan air atau hablur ais membesar
                sehingga cukup berat, kerpasan boleh berlaku.
                Jenis awan dan keadaan atmosfera mempengaruhi
                bentuk serta intensiti kerpasan.
                """,

            "3. Peranan Awan dalam Kitaran Hidrologi":
                """
                Awan merupakan sebahagian daripada kitaran hidrologi.
                Wap air yang tersejat naik ke atmosfera, mengalami
                pemeluwapan dan membentuk awan. Air kemudiannya
                boleh kembali ke permukaan bumi sebagai hujan.
                """,

            "4. Peranan Awan dalam Keseimbangan Tenaga Bumi":
                """
                Awan memantulkan dan menyerap sebahagian tenaga
                matahari serta menyerap dan memancarkan radiasi
                inframerah bumi. Kesan keseluruhannya bergantung
                pada ketinggian, ketebalan, jenis dan sifat awan.
                """,

            "5. Pengaruh Awan terhadap Cuaca dan Iklim":
                """
                Litupan dan jenis awan mempengaruhi jumlah
                cahaya matahari, suhu, pembentukan hujan serta
                keadaan atmosfera. Perubahan corak awan juga
                berkait dengan variasi cuaca dan sistem iklim.
                """
        }

        for topic, description in climate_topics.items():

            with st.expander(topic):

                st.write(description)

    # ==============================================
    # H. RUJUKAN ILMIAH
    # ==============================================

    with encyclopedia_menu[6]:

        st.subheader("H. Rujukan Ilmiah")

        st.write("""
        Maklumat ensiklopedia ini disediakan untuk tujuan
        pendidikan dan pembelajaran Klimatologi.
        Rujukan berikut boleh digunakan untuk bacaan lanjut:
        """)

        st.markdown("""
        1. World Meteorological Organization (WMO).
           International Cloud Atlas.

           https://cloudatlas.wmo.int/

        2. World Meteorological Organization (WMO).
           Principles of Cloud Classification.

           https://cloudatlas.wmo.int/en/principles-of-cloud-classification-genera.html

        3. Hong Kong Observatory.
           The Classification and Nomenclature of Clouds.

           https://www.hko.gov.hk/en/education/weather/clouds/00099-the-classification-and-nomenclature-of-clouds-1.html

        4. National Weather Service.
           Cloud Classification.

           https://www.weather.gov/lmk/cloud_classification
        """)

    # ----------------------------------------------
    # NOTA PENDIDIKAN
    # ----------------------------------------------

    st.divider()

    st.caption("""
    CLOUDNOVA 360° | Ensiklopedia Awan Interaktif

    Nota: Ketinggian awan merupakan julat anggaran dan
    boleh berubah mengikut latitud serta keadaan atmosfera.
    Maklumat ini disediakan untuk tujuan pendidikan.
    """)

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

    a1.markdown(stat_card("Model", "MobileNetV2"), unsafe_allow_html=True)
    a2.markdown(stat_card("Imej latihan", "971"), unsafe_allow_html=True)
    a3.markdown(stat_card("Ketepatan ujian", "60.51%"), unsafe_allow_html=True)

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
