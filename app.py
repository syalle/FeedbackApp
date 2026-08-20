import streamlit as st


# Lista este păstrată pe durata sesiunii, chiar dacă pagina se reîncarcă.
if "feedbackuri" not in st.session_state:
    st.session_state.feedbackuri = []

# Titlul aplicației
st.title("Feedbackul studenților")
st.write("Completează formularul de mai jos pentru a trimite feedbackul tău.")
st.caption("✨ Versiune nouă: panou cu statistici și grafic")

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
        feedback_nou = {
            "nume": nume,
            "curs": curs,
            "evaluare": evaluare,
            "comentariu": comentariu,
        }
        st.session_state.feedbackuri.append(feedback_nou)

        st.success(f"Mulțumim, {nume}! Feedbackul tău a fost trimis.")

        # O mică animație pentru evaluarea maximă.
        if evaluare == 5:
            st.balloons()
    else:
        st.warning("Te rugăm să introduci numele înainte de trimitere.")

# Panoul este vizibil permanent.
st.divider()
st.subheader("📊 Rezultatele sesiunii")

if st.session_state.feedbackuri:
    evaluari = [item["evaluare"] for item in st.session_state.feedbackuri]
    media = sum(evaluari) / len(evaluari)

    coloana_1, coloana_2 = st.columns(2)
    coloana_1.metric("Feedbackuri primite", len(evaluari))
    coloana_2.metric("Media evaluărilor", f"{media:.1f} / 5")

    st.write("Evoluția evaluărilor:")
    st.bar_chart({"Evaluare": evaluari}, y_label="Stele")

    # Detaliile pot fi deschise doar atunci când sunt necesare.
    with st.expander("Vezi feedbackurile trimise"):
        for numar, item in enumerate(st.session_state.feedbackuri, start=1):
            st.write(
                f"**{numar}. {item['nume']}** — {item['curs']} "
                f"({'⭐' * item['evaluare']})"
            )
            st.write(item["comentariu"] or "Fără comentariu")
else:
    st.info("Panoul se va completa după trimiterea primului feedback.")
