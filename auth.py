import streamlit as st
import hashlib

# Módulo de autenticación simple.
# En un entorno real, estos usuarios estarían en una base de datos 
# y se usaría bcrypt o argon2. Para este reto empleamos SHA256 hardcodificado.

# Las contraseñas en texto claro son:
# admin -> admin123
# user1 -> user123
# user2 -> user123
USERS_DB = {
    "admin": {
        "password_hash": hashlib.sha256("admin123".encode()).hexdigest(),
        "role": "admin",
        "name": "Administrador Principal"
    },
    "user1": {
        "password_hash": hashlib.sha256("user123".encode()).hexdigest(),
        "role": "user",
        "name": "Usuario Uno"
    },
    "user2": {
        "password_hash": hashlib.sha256("user123".encode()).hexdigest(),
        "role": "user",
        "name": "Usuario Dos"
    }
}

def verify_password(plain_password, hashed_password):
    """Verifica la contraseña ingresada con el hash guardado."""
    return hashlib.sha256(plain_password.encode()).hexdigest() == hashed_password

def login_form():
    """Renderiza el formulario de inicio de sesión de Streamlit."""
    with st.container():
        st.markdown("<h2 style='text-align: center; color: #00E676;'>Inicio de Sesión</h2>", unsafe_allow_html=True)
        st.write("")
        
        # Ocupamos columnas para centrar el form
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with st.form("login_form"):
                username = st.text_input("Usuario")
                password = st.text_input("Contraseña", type="password")
                submit_button = st.form_submit_button("Entrar")

                if submit_button:
                    if not username or not password:
                        st.warning("Por favor ingresa usuario y contraseña.")
                    else:
                        user_info = USERS_DB.get(username)
                        if user_info and verify_password(password, user_info["password_hash"]):
                            st.session_state['authenticated'] = True
                            st.session_state['username'] = username
                            st.session_state['role'] = user_info['role']
                            st.session_state['name'] = user_info['name']
                            st.rerun()
                        else:
                            st.error("Usuario o contraseña incorrectos.")

def logout():
    """Limpia el estado de sesión."""
    st.session_state['authenticated'] = False
    st.session_state['username'] = None
    st.session_state['role'] = None
    st.session_state['name'] = None
    st.rerun()

def get_current_user():
    """Retorna la info del usuario autenticado si existe en sesión."""
    return {
        "username": st.session_state.get('username'),
        "role": st.session_state.get('role'),
        "name": st.session_state.get('name')
    } if st.session_state.get('authenticated') else None
