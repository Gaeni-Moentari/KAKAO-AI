import streamlit as st
from AIComponents.Crew import *
from dotenv import load_dotenv
from pathlib import Path
from PIL import Image
from llama_index.core import SimpleDirectoryReader
from llama_index.multi_modal_llms.openai import OpenAIMultiModal
from database import saveSurvey

openai_mm_llm = OpenAIMultiModal(
    model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"), max_new_tokens=1500
)

upload_folder = Path("uploads")
upload_folder.mkdir(exist_ok=True)

def handle_image_upload(image_file):
    upload_folder = Path("uploads")  # Folder untuk menyimpan gambar
    # Hapus gambar sebelumnya jika ada
    for file_path in upload_folder.iterdir():
        try:
            if file_path.is_file():
                file_path.unlink()  # Menghapus file
                print(f"{file_path} berhasil dihapus.")
        except Exception as e:
            print(f"Error saat menghapus file: {file_path}. Error: {e}")

    # Simpan gambar baru
    new_image_path = upload_folder / image_file.name
    with open(new_image_path, "wb") as f:
        f.write(image_file.getbuffer())  # Menyimpan file baru
    print(f"Gambar baru disimpan di {new_image_path}")
    return new_image_path


def images_context():
    image_documents = SimpleDirectoryReader(f"./uploads").load_data()
    response_1 = openai_mm_llm.complete(
        prompt="""Tugas 1 : klasifikasikan penyakit yang dialami oleh bagian tanaman kakao dengan salah satu dari klasifikasi berikut :
                  - VSD oncobasidium theobromae **
                  - Kangker Batang Phythophthora palmivora **
                  - busuk buah Phythophthora palmivora **
                  - coca mild mosaic virus
                  - serangan helopeltis **
                  - Jamur Akar **
                  - penyakit lainnya 
                  - Hama pemakan buah
                  - Hama PBK Penggerek Buah Kakao **
                  Tugas 2 : berikan deskripsi penyakit dan kondisi pohon kakao pada setiap gambar dengan format :
                  Penyakit : [Penyakit yang dialami] 
                  Deskripsi : [isi deskripsi]
                  gambar 2 :
                  Penyakit : [Penyakit yang dialami] 
                  Deskripsi : [isi deskripsi]

                  Outputs yang diharapkan =
                  Penyakit : [Penyakit yang dialami]
                  Deskripsi : [isi deskripsi]
                """,
        image_documents=image_documents,
    )
    return response_1

class OptionPage:
    def __init__(self,question : str, info : str, Context, lang, crew_method, name, phone, id, bagian, lokasi):
        self.crew_method = crew_method
        self.question = question
        self.Context = Context
        self.info = info
        self.lang = lang
        self.name = name
        self.phone = phone
        self.id = id
        self.bagian = bagian
        self.lokasi = lokasi

    def BaseIO(self) :
        st.markdown(self.info)
        UserQueries = st.text_input(self.question)
        Konteks = self.Context
        language = self.lang
        submit = st.button("Tanyakan !")
        if  submit and UserQueries != "":
            st.write('**Your Query:**')
            st.write(f"> {UserQueries}")
            with st.spinner("Model sedang memproses Pertanyaan!") : 
                kokoa_instance = KokoaCrew(UserQueries, Konteks, language)
                results = self.crew_method(kokoa_instance)

            st.success("Here are the results:")
            st.markdown(results)
            saveSurvey(self.name, self.phone, self.id, UserQueries,language,self.bagian, self.lokasi,str(results))
            

        elif submit and UserQueries == "":
            st.warning("Please enter a query to get started.")
    
    def DeseasesDetect(self) :
        st.markdown(self.info)
        UserQueries = st.text_input(self.question)
        
        upload_option = st.selectbox(
            "Masukkan Foto! (Opsional)",(
                "Upload",
                "Camera"),
                index = None,
                placeholder="Masukkan gambar"
        )
        uploaded_file = None
        if upload_option == "Upload" :
            uploaded_file = st.file_uploader("Upload gambar", type=["png", "jpg", "jpeg"])
        elif upload_option == "Camera":
            uploaded_file = st.camera_input("ambil gambar")
            
        Konteks = self.Context
        language = self.lang
        submit = st.button("Tanyakan !")

        if submit and uploaded_file and UserQueries is not None:
            handle_image_upload(uploaded_file)
            file_path = upload_folder / uploaded_file.name
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            img = Image.open(uploaded_file)
            st.image(img, caption='Gambar yang diunggah', use_column_width=True)

            with st.spinner("Model sedang memproses gambar!"):
                response = images_context()
                print(response)
                queries = f"Konteks dari gambar penyakit coklat yang diberikan: {response} \npertanyaan pengguna : {UserQueries}"
                kokoa_instance = KokoaCrew(queries, Konteks, language)
                results = kokoa_instance.desease_crew()

            st.success("Here are the results:")
            st.markdown(results)
            saveSurvey(self.name, self.phone, self.id, queries,language,self.bagian, self.lokasi,str(results))
        elif submit and uploaded_file is not None:
            handle_image_upload(uploaded_file)
            file_path = upload_folder / uploaded_file.name
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            img = Image.open(uploaded_file)
            st.image(img, caption='Gambar yang diunggah', use_column_width=True)

            with st.spinner("Model sedang memproses gambar!"):
                response = images_context()
                print(response)
                queries = f"Konteks dari gambar penyakit coklat yang diberikan: {response}"
                kokoa_instance = KokoaCrew(queries, Konteks, language)
                results = kokoa_instance.desease_crew()

            st.success("Here are the results:")
            st.markdown(results)
            saveSurvey(self.name, self.phone, self.id, queries,language,self.bagian, self.lokasi,str(results))
        elif submit and UserQueries == "" and uploaded_file is None:
            st.warning("Please enter a query or upload an image to get started.")



        elif submit and UserQueries != "":
            st.write('**Your Query:**')
            st.write(f"> {UserQueries}")
            
            with st.spinner("Model sedang memproses Pertanyaan!"):
                response = images_context()  # You might want to check if this function is processing the query correctly
                queries = f"Pertanyaan pengguna: {UserQueries}\nKonteks dari gambar penyakit coklat yang diberikan: {response}"
                kokoa_instance = KokoaCrew(queries, Konteks, language)
                results = kokoa_instance.desease_crew()

            st.success("Here are the results:")
            st.markdown(results)
    def StartPage(self) : 
        st.info("Silahkan memilih menu diatas untuk memulai berikut penjelasan setiap menu yang tersedia!")
        st.markdown("""##### Informasi Umum Kakao 
menyediakan Informasi yang umum mengenai berbagai hal tentang kakao        
##### Cluster Tanaman Kakao
Memberikan informasi terkait:
- Pembibitan
- Sambung Pucuk
- Sambung Samping
- Pemupukan
- Pemeliharaan
- Panen

##### Cluster Penyakit Kakao
Memberikan informasi terkait penyakit kakao dan langkah-langkah penanggulangan, pembasmian, maupun pencegahannya.

##### Cluster Pasca Panen
Memberikan informasi terkait:
- Proses Lapangan
- Distribusi
- Harga Jual
""")