# ============================================
# Streamlit App: Tes Jurusan Impianmu v4.0 🎨
# Tema: Colorful & Fun (Gaya Startup Anak Muda)
# ============================================

import streamlit as st
import random
import time

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Tes Jurusan Impianmu 🎯",
    page_icon="🚀",
    layout="wide"
)

# --- CSS CUSTOM WARNA-WARNI ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

html, body, [class*="st-"] {
    font-family: 'Poppins', sans-serif;
}

/* Background gradasi warna pastel */
.stApp {
    background: linear-gradient(135deg, #FEEBF6 0%, #E3F2FD 50%, #EDE7F6 100%);
}

/* HEADER dengan efek bayangan */
.main-header {
    text-align: center;
    padding: 40px 20px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.4);
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    margin-bottom: 30px;
}

/* Teks judul */
h1 {
    color: #FF4B91;
    font-weight: 700;
    font-size: 2.8em;
    text-shadow: 1px 1px 3px #ffffff;
}

h3 {
    color: #444;
}

/* Tombol utama */
.stButton > button {
    background: linear-gradient(90deg, #FF80AB, #80D8FF);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 12px 30px;
    font-size: 1.2em;
    font-weight: 600;
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    transition: all 0.3s ease-in-out;
}
.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 6px 16px rgba(0,0,0,0.3);
}

/* Card pertanyaan */
.question-box {
    background: rgba(255,255,255,0.6);
    backdrop-filter: blur(8px);
    padding: 15px 20px;
    border-radius: 16px;
    margin-bottom: 15px;
    border-left: 6px solid #FF80AB;
}

/* Animasi masuk */
@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}
div[data-testid="stForm"] {
    animation: fadeIn 0.6s ease-in-out;
}

/* Expander stylish */
.streamlit-expanderHeader {
    font-weight: 600;
    color: #4A148C !important;
}
</style>
""", unsafe_allow_html=True)


# --- HEADER UTAMA ---
st.markdown("""
<div class="main-header">
    <img src="https://cdn-icons-png.flaticon.com/512/3534/3534033.png" width="120">
    <h1>🚀 Tes Jurusan Impianmu v4.0 🚀</h1>
    <h3>Cari tahu takdir Saintek-mu dengan gaya yang lebih seru dan berwarna!</h3>
</div>
""", unsafe_allow_html=True)


# --- Data Pertanyaan ---
ICONS = {
    "Sains Data": "📊",
    "Sistem Informasi": "💻",
    "Kimia": "🧪",
    "Biologi": "🧬"
}
COLORS = {
    "Sains Data": "#00BFFF",
    "Sistem Informasi": "#32CD32",
    "Kimia": "#FFD700",
    "Biologi": "#9370DB"
}

questions = [
    ("📊 Saya penasaran ingin menemukan pola tersembunyi dari data besar.", "Sains Data"),
    ("📈 Saya lebih suka menganalisis grafik dan angka.", "Sains Data"),
    ("🤖 Saya tertarik dengan AI dan Machine Learning.", "Sains Data"),
    ("🧹 Saya suka membersihkan data agar rapi dan bermakna.", "Sains Data"),
    ("🎨 Saya suka membuat visualisasi data yang menarik.", "Sains Data"),

    ("💻 Saya suka memahami alur sistem dalam aplikasi atau website.", "Sistem Informasi"),
    ("🏗️ Saya tertarik merancang UI/UX agar nyaman digunakan.", "Sistem Informasi"),
    ("💼 Saya ingin tahu bagaimana teknologi membantu bisnis.", "Sistem Informasi"),
    ("🔒 Saya suka menjaga keamanan data digital.", "Sistem Informasi"),
    ("🤝 Saya senang berkolaborasi membangun proyek teknologi.", "Sistem Informasi"),

    ("🧪 Saya suka eksperimen di lab dan mencampur zat kimia.", "Kimia"),
    ("💊 Saya tertarik bahan-bahan dalam makanan atau kosmetik.", "Kimia"),
    ("🧑‍🍳 Saya teliti mengikuti langkah formula kimia.", "Kimia"),
    ("🏭 Saya ingin tahu cara membuat produk industri dari bahan mentah.", "Kimia"),
    ("⚛️ Saya suka memahami struktur molekul dan atom.", "Kimia"),

    ("🦋 Saya suka mengamati makhluk hidup dan lingkungan.", "Biologi"),
    ("❤️ Saya penasaran cara kerja organ tubuh manusia.", "Biologi"),
    ("🌳 Saya peduli terhadap isu lingkungan.", "Biologi"),
    ("🏕️ Saya suka kegiatan alam seperti berkebun atau eksplorasi.", "Biologi"),
    ("🔬 Saya tertarik dengan DNA, gen, dan evolusi.", "Biologi")
]

# Acak pertanyaan sekali
if "shuffled" not in st.session_state:
    st.session_state.shuffled = random.sample(questions, len(questions))

responses = {}

# --- FORM PERTANYAAN ---
with st.form("quiz_form"):
    st.subheader("✨ Bagian 1: Jawab Pertanyaan Ini ✨")
    st.info("Jawab dengan jujur ya, tidak ada jawaban yang salah 💖")

    col1, col2 = st.columns(2)
    for idx, (text, jur) in enumerate(st.session_state.shuffled, start=1):
        target_col = col1 if idx <= len(questions)/2 else col2
        with target_col:
            st.markdown(f"<div class='question-box'>{idx}. {text}</div>", unsafe_allow_html=True)
            ans = st.radio("", ["Belum dijawab", "Ya", "Tidak"], key=f"q{idx}", index=0)
            responses[idx] = (ans == "Ya")

    st.write("")
    submitted = st.form_submit_button("🎯 Lihat Hasil Ajaibku!")

# --- HASIL ---
if submitted:
    all_answered = all(st.session_state[f"q{i}"] != "Belum dijawab" for i in range(1, 21))
    if not all_answered:
        st.warning("⚠️ Masih ada yang belum dijawab nih, yuk lengkapi dulu!", icon="🖐️")
    else:
        with st.spinner("✨ Menganalisis kepribadian saintek-mu... ✨"):
            time.sleep(2)
        st.balloons()

        scores = {"Sains Data": 0, "Sistem Informasi": 0, "Kimia": 0, "Biologi": 0}
        for (text, jur), i in zip(st.session_state.shuffled, responses.keys()):
            if responses[i]:
                scores[jur] += 1

        persentase = {j: (scores[j] / 5) * 100 for j in scores}
        max_val = max(persentase.values())
        pilihan = [j for j, v in persentase.items() if v == max_val]

        st.header("🌟 Hasil Analisis Minatmu 🌟")

        if max_val == 0:
            st.error("Kamu belum menjawab 'Ya' sama sekali 😅")
        elif len(pilihan) == 1:
            st.success(f"🏆 Kamu paling cocok di jurusan **{pilihan[0]}**! {ICONS[pilihan[0]]}")
        else:
            st.info(f"🤩 Kamu punya minat ganda di: **{', '.join(pilihan)}**!")

        st.write("---")

        # Tampilkan Skor dengan Kartu
        col1, col2, col3, col4 = st.columns(4)
        for col, jur in zip([col1, col2, col3, col4], scores.keys()):
            with col:
                st.markdown(f"""
                <div style='background:rgba(255,255,255,0.7);
                            border-left:6px solid {COLORS[jur]};
                            border-radius:16px;
                            padding:15px;
                            margin-bottom:10px;
                            box-shadow:0 4px 12px rgba(0,0,0,0.1);'>
                    <h3 style='color:{COLORS[jur]};text-align:center;'>{ICONS[jur]} {jur}</h3>
                    <h2 style='text-align:center;'>{persentase[jur]:.0f}%</h2>
                    <p style='text-align:center;color:#666;'>{scores[jur]} dari 5 jawaban 'Ya'</p>
                </div>
                """, unsafe_allow_html=True)

        st.write("---")

        # Gambar & Deskripsi
        st.header("💡 Yuk, Kepoin Jurusanmu Lebih Dalam!")
        info = {
            "Sains Data": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800",
            "Sistem Informasi": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800",
            "Kimia": "https://images.unsplash.com/photo-1567427018141-0584cfcbf1b8?w=800",
            "Biologi": "https://images.unsplash.com/photo-1532187643623-db651dbc3ba3?w=800"
        }

        for jur in scores.keys():
            with st.expander(f"{ICONS[jur]} {jur}"):
                st.image(info[jur], use_column_width=True)
                if jur == "Sains Data":
                    st.write("Belajar mengolah data agar bisa bercerita dan memprediksi masa depan 🔮")
                elif jur == "Sistem Informasi":
                    st.write("Gabungkan teknologi dan bisnis, jadi penghubung antara manusia dan mesin 💻")
                elif jur == "Kimia":
                    st.write("Eksperimen, analisis, dan ciptakan inovasi dari zat-zat di sekitar kita 🧪")
                elif jur == "Biologi":
                    st.write("Pelajari kehidupan dari sel sampai ekosistem 🌿")

        if st.button("🔄 Ulangi Tes Lagi"):
            del st.session_state.shuffled
            st.rerun()
