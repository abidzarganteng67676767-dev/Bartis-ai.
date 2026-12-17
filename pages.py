import streamlit as st

from components.supabase_client import supabase


st.set_page_config(
    page_title="Bartis AI Chat",
    page_icon="🔵",
    layout="wide"
)


# CEK LOGIN

if not st.session_state.get("user"):

    st.warning("Silakan login terlebih dahulu.")

    st.switch_page("app.py")


# USER

user = st.session_state.user


# SIDEBAR

with st.sidebar:

    st.title("🔵 BARTIS")

    st.caption("Your AI, Your World.")

    st.divider()

    st.write("👤", user.user_metadata.get(
        "username",
        "Pengguna"
    ))

    st.caption(user.email)

    if st.button("Logout"):

    from components.auth_storage import clear_session

    supabase.auth.sign_out()

    clear_session()

    st.session_state.user = None

    st.switch_page("app.py")


# MAIN

st.title("BARTIS AI")

st.subheader(
    f"Halo, {user.user_metadata.get('username', 'Pengguna')}!"
)

st.write("Selamat datang di halaman utama Bartis.")

st.info(
    "Sistem AI akan kita hubungkan di tahap berikutnya."
)