# Aplicație pentru feedbackul studenților

Aceasta este o aplicație Streamlit simplă prin care studenții pot trimite feedback despre un curs.

Aplicația conține:

- un câmp pentru nume;
- o listă pentru alegerea cursului;
- o evaluare de la 1 la 5;
- un câmp pentru comentariu;
- un buton de trimitere;
- un mesaj de confirmare.

## Feature suplimentar

Feedbackurile sunt memorate pe durata sesiunii curente. După prima trimitere,
aplicația afișează un mini-panou cu:

- numărul de feedbackuri primite;
- media evaluărilor;
- un grafic al notelor;
- lista feedbackurilor trimise;
- o animație cu baloane pentru evaluările de 5 stele.

Datele sunt temporare și se șterg atunci când sesiunea aplicației este închisă.

## Instalare

Deschide un terminal în folderul proiectului și instalează dependențele:

```powershell
py -m pip install -r requirements.txt
```

## Rulare

Pornește aplicația cu următoarea comandă:

```powershell
py -m streamlit run app.py
```

Aplicația se va deschide automat în browser. Pentru a o opri, apasă `Ctrl+C` în terminal.
