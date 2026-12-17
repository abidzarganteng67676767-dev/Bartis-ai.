import streamlit as st

from components.supabase_client import supabase


st.set_page_config(
    page_title="BARTIS AI",
    page_icon="🔵",
    layout="centered"
)


# CSS

st.markdown("""
<style>

.stApp {
    background: #080b16;
    color: white;
}

h1 {
    color: #4b91ff;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #9aaac5;
}

div.stButton > button {
    background: #246bff;
    color: white;
    border-radius: 12px;
    border: none;
    width: 100%;
}

input {
    background: #111a2c;
}

</style>
""", unsafe_allow_html=True)


# SESSION

if "user" not in st.session_state:
    st.session_state.user = None


# CEK LOGIN

if st.session_state.user:

    st.success("Kamu sudah login!")

    st.write(
        "Email:",
        st.session_state.user.email
    )

    st.switch_page("pages/chat.py")


# LOGO

st.markdown(
    "<h1>🔵 BARTIS AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your AI, Your World.</p>',
    unsafe_allow_html=True
)


st.divider()


# TAB

login_tab, register_tab = st.tabs(
    ["Log In", "Create Account"]
)


# LOGIN

with login_tab:

    st.subheader("Welcome Back!")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Log In"):

        if not email or not password:

            st.warning("Isi email dan password dulu.")

        else:

            try:

                result = supabase.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                st.session_state.user = result.user

                st.success("Login berhasil!")

                st.switch_page("pages/chat.py")

            except Exception:

                st.error(
                    "Login gagal. Periksa email, password, "
                    "atau verifikasi email kamu."
                )


# CREATE ACCOUNT

with register_tab:

    st.subheader("Create Account")

    username = st.text_input(
        "Username",
        key="register_username"
    )

    email = st.text_input(
        "Email",
        key="register_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="register_password"
    )

    confirm_password = st.text_input(
        "Konfirmasi Password",
        type="password",
        key="register_confirm"
    )

    if st.button("Create Account"):

        if not username or not email or not password:

            st.warning("Semua kolom harus diisi.")

        elif password != confirm_password:

            st.error("Password tidak sama!")

        elif len(password) < 8:

            st.error("Password minimal 8 karakter.")

        else:

            try:

                result = supabase.auth.sign_up({
                    "email": email,
                    "password": password,
                    "options": {
                        "data": {
                            "username": username
                        }
                    }
                })

                if result.session:

                    st.session_state.user = result.user

                    st.success("Akun berhasil dibuat!")

                    st.switch_page("pages/chat.py")

                else:

                    st.success(
                        "Akun berhasil didaftarkan! "
                        "Silakan cek email untuk verifikasi."
                    )

            except Exception as e:

                st.error(
                    "Pendaftaran gagal. "
                    "Email mungkin sudah digunakan "
                    "atau ada kesalahan koneksi."
                )


st.divider()

st.caption("BARTIS AI © 2026")