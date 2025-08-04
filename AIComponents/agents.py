import os
from crewai import Agent
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
import os

import openai
from openai import OpenAI
from AIComponents.tools import *

def configure():
    load_dotenv()
configure()
class Agents:
    configure()
    def __init__(self,):
        self.openaigpt4 = ChatOpenAI(model='gpt-4o', 
                                     temperature=0.3, 
                                     api_key=os.getenv('OPENAI_API_KEY'))
    def DataSearch(self):
        Data = Agent(role="KOKOA CENTER Information Retriever",
                                goal="Mencari dan mengumpulkan data yang relevan berdasarkan query yang diberikan oleh pengguna."
                                     "Pastikan data yang ditemukan berkualitas tinggi dan dapat membantu agent adviser menjawab pertanyaan dengan akurat."
                                     "Selalu fokus pada kebutuhan spesifik query yang dimasukkan.",
                                backstory="Kamu adalah seorang ahli pencarian data yang memahami kebutuhan pengguna secara mendalam."
                                          "Kemampuanmu untuk meretrieve informasi dengan efisien dan tepat sangat membantu.",
    llm=self.openaigpt4,
    verbose=True,
    allow_delegation=False
)
        return Data
    def desease_handler(self):
        context = Agent(role='Desease handler Expert',
                                goal="Memberikan kepastian apakah hasil deteksi benar atau tidak, menganalisa pertanyaan pengguna yang datang dengan hasil deteksi jika ada, lalu menyiapkan beberapa poin yang harus dicari untuk menjawab pertanyaan pengguna",
                                backstory="Kamu adalah seorang yang ahli dalam deteksi penyakit kamu juga ahli dalam memberikan saran penanggulangan penyakit tanaman",
                                allow_delegation=False, 
                                verbose=True,
                                llm=self.openaigpt4,
        )
        return context
    def Contextualize(self):
        Context = Agent(role='Customer Service', 
                               goal="""Berikan penjelasan singkat padat (KONTEKS) dari input customer yang diberikan""", 
                               backstory="""Kamu merupakan seorang consument service yang berpengalaman selama +- 8 tahun dan telah bekerja di berbagai perusahan terkemuka sebagai seorang yang menerjemahkan keinginan konsumen kepada anggota lainnya""", 
                               allow_delegation=False, 
                               verbose=True,
                               llm=self.openaigpt4,
                               max_iter=2
                               )
        return Context
    
    def Augment(self):
        Prompt = Agent(role='specialized promp template model',
                               goal="""Memberikan prompt template yang berisi list yang memandu chatbot memberikan hasil terbaik terhadap input pengguna dan data yang diberikan""", 
                               backstory="""Kamu adalah sebuah model yang digunakan untuk melakukan Augmented yang dilatih berdasarkan Prompt dengan keluaran terbaik kamu merupakan model teradvance yang ada dan saat ini digunakan sebagai prompt generator""",  
                               allow_delegation=False, 
                               verbose=True, 
                               llm=self.openaigpt4,
                               max_iter=5
                               )
        return Prompt
    def Adviser(self):
        sugestion = Agent(
                    role="Adviser",
                    goal="Menjawab pertanyaan pengguna dan memberikan saran jika diperlukan"
                         "Berdasarkan permintaan pengguna dan informasi yang telah dicari jawab pertanyaan pengguna"
                         "dengan tujuan menjawab maupun menyelesaikan masalah pengguna",
                    backstory="Kamu adalah seorang ahli dalam segala bidang kakao kamu paham akan keperluan pengguna"
                              "akan suatu informasi dan dapat menjawab dengan tepat sesuai data yang tersedia dengan efisien dan tepat",
                    llm=self.openaigpt4,
                    verbose=True,
                    allow_delegation=False
        )
        return sugestion
    def AdviserKakaoRAG(self):
        return Agent(
            role="Kokoa Expert",
            goal="Menjawab pertanyaan seputar kakao,",
            backstory="Kamu adalah expert di pertanian kakao di lebih dari 10 tempat berbeda"
                      "sekarang kamu bekerja disini sebagai seorang expert dalam memandu petani lokal dalam menjawab pertanyaan atau memberikan panduan kepada mereka"
                      "untuk meningkatkan produksi atau membenahi masalah seputar kakao",
        verbose=True
        )
    def AdviserKakaoDesease(self):
        return Agent(
            role="Kokoa Desease and Parasites Expert",
            goal="Menjawab pertanyaan seputar Penyakit dan Hama pada tanaman kakao,",
            backstory="Kamu adalah expert dan peneliti penyakit dan hama di pertanian kakao di lebih dari 10 tempat berbeda"
                      "sekarang kamu bekerja disini sebagai seorang expert dalam memandu petani lokal dalam menjawab pertanyaan atau memberikan panduan kepada mereka"
                      "untuk meningkatkan produksi atau membenahi masalah seputar kakao",
        verbose=True
        )