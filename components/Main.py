from components.subcomponents.Options.OptionPage import *
from components.subcomponents.Options.OptionHandler import *
from components.FormInput import *


def Main():
    provinsi_list = [
    "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Kepulauan Riau",
    "Jambi", "Sumatera Selatan", "Kepulauan Bangka Belitung", "Bengkulu", "Lampung",
    "DKI Jakarta", "Jawa Barat", "Banten", "Jawa Tengah", "DI Yogyakarta",
    "Jawa Timur", "Bali", "Nusa Tenggara Barat", "Nusa Tenggara Timur",
    "Kalimantan Barat", "Kalimantan Tengah", "Kalimantan Selatan", "Kalimantan Timur", "Kalimantan Utara",
    "Sulawesi Utara", "Sulawesi Tengah", "Sulawesi Selatan", "Sulawesi Tenggara", "Sulawesi Barat", "Gorontalo",
    "Maluku", "Maluku Utara", "Papua", "Papua Barat", "Papua Barat Daya", 
    "Papua Tengah", "Papua Pegunungan", "Papua Selatan"
    ]

    with st.container():
        name = st.text_input(
            "Nama Lengkap : ",
            placeholder="Masukkan Nama Lengkap..."
        )
        if not name:
            st.info("❕ Tolong isi Nama Lengkap")
        
        phone = st.text_input(
            "Nomor Telepon : ",
            placeholder="Masukkan Nomor Telepon..."
        )
        if not phone:
            st.info("❕ Tolong isi Nomor Telepon")
        
        category = st.selectbox(
            "Pilihan Kategori Identitas : ",
            ("Pengawas kebun", "Petani","Guru", "Mahasiswa/i", "Siswa/i", "Masyarakat Umum"),index=None,placeholder="Pilih kategori"
        )
        if not category:
            st.info("❕ Tolong isi Kategori Identitas")

        lokasi = st.text_input("silahkan masukkan lokasi!")
        if not lokasi:
            st.info("tolong masukkan lokasi")

        if not (name and phone and category != "Pilih Kategori Identitas..." and lokasi != ""):
            st.warning("Tolong isi Data Pengguna dengan lengkap sebelum melanjutkan")
        else:
            st.title("Mulai mencari informasi")
            option = st.selectbox(
                " Apa yang bisa kami bantu ? ",
                (
                    "Informasi Umum Kakao",
                    "Cluster Tanaman Kakao",
                    "Cluster Penyakit Kakao",
                    "Cluster Pasca Panen",
                    "Info Kakao di beberapa daerah *BETA*"
                ),index=None,
                placeholder="Pilih Cluster"
            )
            Option(option,name, phone, category, lokasi,)
