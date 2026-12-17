import streamlit as st
from components.supabase_client import supabase

st.title("BARTIS AI - Supabase Test")

try:
    result = supabase.auth.get_session()
    st.success("Supabase berhasil terhubung!")
    st.write("Auth berhasil dipanggil.")
except Exception as e:
    st.error("Koneksi gagal!")
    st.write(str(e))