from components.subcomponents.Options.OptionPage import *
import streamlit as st

def inputBahasa():
    bahasa = st.selectbox(
        "Bahasa",
        (
            "Bahasa Indonesia",
            "Bahasa Inggris",
            "Bahasa Jawa",
            "Bahasa Sunda",
        ),index=None
    )
    return bahasa

def Option(option, nama, telp, identitas,lokasi) :
    name = nama
    phone = telp
    id = identitas
    if option == None :
        OptionPage("","","","","",name,phone,id,"",lokasi).StartPage()
    elif option == "Informasi Umum Kakao":
        bahasa = inputBahasa()
        OptionPage("Masukkan Pertanyaan disini!",
                   """##### Informasi Umum Kakao 
menyediakan Informasi yang umum mengenai berbagai hal tentang kakao    """,
                    "Pusat Informasi Umum Kakao",
                    bahasa,
                    KokoaCrew.BaseCrew, name, phone, id, option,lokasi).BaseIO()
    elif option == "Cluster Tanaman Kakao":
        bahasa = inputBahasa()
        OptionPage("Cari Informasi Seputar Tanaman Kakao disini!",
                   """##### Cluster Tanaman Kakao
Memberikan informasi terkait:
- Pembibitan
- Sambung Pucuk
- Sambung Samping
- Pemupukan
- Pemeliharaan
- Panen""",
                    "Pusat Informasi Tanaman Kakao Perawatan atau Pembibitan atau panen atau pemupukan atau sambung pucuk dan sambung samping tergantung pertanyaan sesuaikan untuk menjawab pertanyaan!",
                    bahasa,
                    KokoaCrew.BaseCrew,
                    name,
                    phone,
                    id,
                    option,
                    lokasi).BaseIO()
    elif option == "Cluster Penyakit Kakao":
        bahasa = inputBahasa()
        OptionPage("Penyakit atau Hama apa yang ingin di cari tahu?",
                   """##### Cluster Penyakit Kakao
Memberikan informasi terkait penyakit dan Hama kakao serta langkah-langkah penanggulangan, pembasmian, maupun pencegahannya.
""", 
                   "Pusat Informasi dan Penanganan Penyakit Kakao",
                   bahasa, 
                   KokoaCrew.desease_crew,name,phone,id, option, lokasi).DeseasesDetect()
    elif option == "Cluster Pasca Panen":
        bahasa = inputBahasa()
        OptionPage("Proses Pasca Panen apa yang membuat anda tertarik?",
                   """##### Cluster Pasca Panen
Memberikan informasi terkait:
- Proses Lapangan
- Distribusi
- Harga Jual""", 
                   "Pusat Informasi Lengkap pasca panen seperti harga transportasi dan distribusi", 
                   bahasa,
                   KokoaCrew.BaseCrew,name,phone,id,option, lokasi).BaseIO()
    elif option == "Info Kakao di beberapa daerah *BETA*":
        bahasa = inputBahasa()
        OptionPage("Apa yang anda ingin tahu dari perkembangan kakao di masing masing daerah ?",
                   """##### Cluster Informasi per daerah
Memberikan informasi terkait:
Perkembangan kakao di beberapa daerah
- Kalimantan
- Sumatra
- Jawa
- Sulawesi
- Maluku
- NTT""", 
                   "Pusat Informasi Kakao Saja)", 
                   bahasa,
                   KokoaCrew.RAGCrew,name,phone,id,option, lokasi).BaseIO()
    else:
        st.write("Masih dalam pengembangan")
