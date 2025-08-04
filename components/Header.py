import components.subcomponents.Logo as Img
from components.subcomponents.Logo import *
import streamlit as st
import streamlit as st
from static import *

def Header() :
    Img.image(["./Image/gema.png", "./Image/pkn.png"])
    Static.pageTitle()