# Come si fanno i caroselli del giorno

1. Scrivi i nuovi post in un file come `posts2.py` (es. `settimana_2027_01_18.py`) con la funzione `post(...)`:
   id, data (AAAA-MM-GG, un giorno nuovo), titolo, slide, parola da commentare, didascalia, hashtag.
2. Disegna le slide: `cd caroselli-giorno/strumenti && python3 slides.py settimana_2027_01_18 /tmp/slide`
   (servono Playwright con Chromium e i font Poppins e DM Sans).
3. Guarda le immagini, poi aggiungile al calendario con i video TikTok:
   `python3 aggiungi.py settimana_2027_01_18 /tmp/slide`
4. Fai commit e push su main: il workflow "Caroselli del giorno" le pubblica alle 20:07.

Regole: dati solo verificati e con la fonte sulla slide; dati fiscali con "per i contratti con i requisiti";
leggi non ancora approvate scritte come proposte; testi senza frasi da AI; finale "Commenta PAROLA".
