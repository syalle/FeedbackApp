import streamlit as st


# Titlul aplicației
st.title("Feedbackul studenților")
st.write("Completează formularul de mai jos pentru a trimite feedbackul tău.")

# Formularul grupează toate câmpurile și butonul de trimitere.
with st.form("formular_feedback"):
    nume = st.text_input("Nume")

    curs = st.selectbox(
        "Alege cursul",
        ["Python", "Matematică", "Baze de date", "Inteligență artificială"],
    )

    evaluare = st.slider("Evaluare", min_value=1, max_value=5, value=5)
    comentariu = st.text_area("Comentariu")

    trimis = st.form_submit_button("Trimite feedbackul")

# Mesajul apare după apăsarea butonului.
if trimis:
    if nume.strip():
        st.success(f"Mulțumim, {nume}! Feedbackul tău a fost trimis.")
    else:
        st.warning("Te rugăm să introduci numele înainte de trimitere.")
