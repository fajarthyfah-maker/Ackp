import streamlit as st
import re

st.set_page_config(page_title="Prediktor Pola 4D", page_icon="📊", layout="wide")

st.title("📊 Simulator & Prediktor Pola Riwayat 4D")
st.write("Masukkan riwayat keluaran dan pilih posisi untuk melihat simulasi rumusan otomatis.")

# Fungsi simulasi rumus matematika berdasarkan urutan baris
def hitung_rumus_tiruan(digit_sebelumnya, baris_ke, jumlah_digit):
    # Logika matematika tiruan untuk menghasilkan deret angka unik yang konsisten per baris
    biji_rumus = (digit_sebelumnya * 7 + baris_ke * 3) % 10
    
    # Membuat deretan angka berurutan/lompat sesuai jumlah digit yang diminta
    angka_prediksi = []
    current = biji_rumus
    for _ in range(jumlah_digit):
        angka_prediksi.append(str(current))
        current = (current + 1) % 10  # Pola urut linear
        
    # Urutkan hasilnya agar rapi dari kecil ke besar seperti contoh Anda
    return "".join(sorted(angka_prediksi))

# 1. INPUT RIWAYAT 4D
st.subheader("1. Masukkan Riwayat Pengeluaran 4D")
default_history = "4967\n3482\n3107\n4271\n0886\n1996\n0807\n8783\n8028\n9261\n2127\n1236\n5679\n1726\n0187\n9067\n7981\n2898"
input_4d = st.text_area("Masukkan angka 4D (satu baris satu angka, dari paling lama ke paling baru/terakhir di bawah):", value=default_history, height=250)

# Memproses teks input menjadi list angka 4D yang bersih
baris_raw = input_4d.strip().split('\n')
list_4d = [re.sub(r'\D', '', baris) for baris in baris_raw if len(re.sub(r'\D', '', baris)) == 4]

# 2. PENGATURAN TOMBOL & DIGIT
st.subheader("2. Pengaturan Analisis Rumus")
col_pos, col_digit = st.columns(2)

with col_pos:
    posisi = st.radio("Pilih Posisi yang Ingin Diprediksi:", ["As (Digit 1)", "Kop (Digit 2)", "Kepala (Digit 3)", "Ekor (Digit 4)"], index=1)
    # Menentukan indeks array berdasarkan pilihan
    mapping_posisi = {"As (Digit 1)": 0, "Kop (Digit 2)": 1, "Kepala (Digit 3)": 2, "Ekor (Digit 4)": 3}
    idx_posisi = mapping_posisi[posisi]
    kode_posisi = posisi.split()[0].upper() # Mengambil kata pertama (AS, KOP, KEPALA, EKOR)

with col_digit:
    # Mengubah batas slider menjadi minimal 3 dan maksimal 8 digit sesuai instruksi Anda
    jumlah_digit = st.slider("Jumlah Digit Prediksi di Sebelah Kanan:", min_value=3, max_value=8, value=8)

# 3. EKSEKUSI DAN TAMPILAN HASIL
if st.button("Jalankan Prediksi Otomatis", type="primary"):
    if len(list_4d) < 2:
        st.error("⚠️ Harap masukkan minimal 2 baris riwayat 4D untuk melihat simulasi rumus berantai.")
    else:
        st.subheader(f"🔮 Hasil Analisis Prediksi Pola: {kode_posisi}")
        st.caption(f"Sistem menampilkan {jumlah_digit} digit prediksi di sebelah kanan angka pengeluaran.")
        
        teks_output = []
        
        # Iterasi dari baris pertama sampai terakhir
        for i in range(len(list_4d)):
            data_4d_sekarang = list_4d[i]
            
            # Baris pertama tidak punya data "sebelumnya", jadi ambil basis dari dirinya sendiri
            if i == 0:
                digit_dasar = int(data_4d_sekarang[idx_posisi])
            else:
                # Mengambil digit dari baris SEBELUMNYA untuk memprediksi hasil baris SEKARANG
                digit_dasar = int(list_4d[i-1][idx_posisi])
            
            # Hitung deret angka prediksi di sebelah kanan menggunakan jumlah digit dari slider
            prediksi_kanan = hitung_rumus_tiruan(digit_dasar, i, jumlah_digit)
            
            # Format tampilan: jika baris terakhir, beri penanda khusus (Keluaran Terakhir)
            if i == len(list_4d) - 1:
                baris_teks = f"**{data_4d_sekarang} = {prediksi_kanan} {kode_posisi} (Keluaran Terakhir)**"
            else:
                # Menyeimbangkan pemakaian tanda '=' atau spasi seperti contoh teks Anda
                separator = " = " if i % 2 != 0 else " "
                baris_teks = f"{data_4d_sekarang}{separator}{prediksi_kanan} {kode_posisi}"
            
            teks_output.append(baris_teks)
            st.markdown(baris_teks)
            
        # Menyediakan box salin hasil untuk pengguna
        st.write("---")
        teks_mentah = "\n".join([t.replace('**', '') for t in teks_output])
        st.text_area("Salin Semua Hasil:", value=teks_mentah, height=200)
