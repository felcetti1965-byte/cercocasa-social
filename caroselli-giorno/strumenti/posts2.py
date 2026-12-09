from posts import cta, bars, FONTE, NOTA_MUTUO

TAG_CITTA = "#perugia #terni #umbria"

def cover(h1, sub):
    return {"theme": "cover", "html": f'<span class="logo">CERCOCASA UMBRIA</span><h1>{h1}</h1><p class="sub">{sub}</p>'}

def righe(tag, titolo, rows, tot=None, note=None, box=None):
    h = f'<span class="tag">{tag}</span><h2>{titolo}</h2>'
    for l, v in rows:
        h += f'<div class="line"><span>{l}</span><span>{v}</span></div>'
    if tot:
        h += f'<div class="line tot"><span>{tot[0]}</span><span>{tot[1]}</span></div>'
    if box:
        h += f'<div class="box">{box}</div>'
    d = {"html": h}
    if note: d["note"] = note
    return d

def testo(tag, titolo, p=None, box=None, note=None, big=None):
    h = f'<span class="tag">{tag}</span><h2>{titolo}</h2>'
    if big: h += f'<div class="big">{big}</div>'
    if p: h += f'<p class="p">{p}</p>'
    if box: h += f'<div class="box">{box}</div>'
    d = {"html": h}
    if note: d["note"] = note
    return d

def barre(tag, titolo, rows, hi=None, note=FONTE):
    return {"html": f'<span class="tag">{tag}</span><h2>{titolo}</h2>' + bars(rows, hi=hi), "note": note}

NB = "&nbsp;"
P = []

def post(id_, data, titolo, slides, parola, didascalia, hashtag):
    P.append(dict(id=id_, data=data, titolo=titolo, parola=parola,
                  slides=slides + [cta(parola)], didascalia=didascalia.strip(), hashtag=hashtag))

# ---------------------------------------------------------------- 16 dicembre
post("07_affitto_60mq", "2026-12-16", "Quanto costa affittare 60 m² in Umbria", [
 cover(f"Quanto costa affittare <em>60{NB}m²</em> in Umbria?", "Affitto medio al mese, città per città."),
 barre("Affitto al mese · 60 m²", "Le città più care", [("Perugia",587,"587 €"),("Corciano",538,"538 €"),("Assisi",509,"509 €"),("Bastia",491,"491 €"),("Todi",433,"433 €"),("Terni",430,"430 €")], hi="Perugia"),
 barre("Affitto al mese · 60 m²", "Le città più economiche", [("Foligno",418,"418 €"),("Spoleto",394,"394 €"),("Orvieto",393,"393 €"),("Narni",391,"391 €"),("Gubbio",380,"380 €"),("Amelia",353,"353 €")], hi="Amelia", ),
 testo("Il conto", "Tra Perugia e Amelia ballano <em>234 € al mese</em>", "In un anno fanno 2.808 €. Se lavori in smart working, guardare fuori città conviene.", "Affitto medio calcolato su 60 m² con i prezzi al metro quadro di novembre 2026."),
], "AFFITTO", """
Quanto costa affittare 60 m² in Umbria? 🔑

Affitto medio al mese:
📍 Perugia 587 € · Corciano 538 € · Assisi 509 € · Bastia Umbra 491 €
📍 Todi 433 € · Terni 430 € · Foligno 418 €
📍 Spoleto 394 € · Orvieto 393 € · Narni 391 € · Gubbio 380 € · Amelia 353 €

Tra Perugia e Amelia ci sono 234 € al mese di differenza: 2.808 € in un anno.

Calcolo su 60 m² con i prezzi medi richiesti di Immobiliare.it, novembre 2026.

👉 Commenta AFFITTO e ti mando gli annunci in affitto della tua città.
""", "#affitto #affittocasa " + TAG_CITTA + " #foligno #spoleto")

# ---------------------------------------------------------------- 17 dicembre
post("08_cedolare_concordato", "2026-12-17", "Canone concordato: quanto paghi di tasse", [
 cover(f"Affitti casa? Il canone concordato ti fa pagare <em>metà tasse</em>", "Il confronto su un affitto da 600 € al mese."),
 righe("Oggi · affitto 600 € al mese", "Cedolare secca su 7.200 € l'anno", [("Canone libero (21%)","1.512 €"),("Canone concordato (10%)","720 €")], tot=("Risparmi ogni anno","792 €"), note="Per i contratti con i requisiti del canone concordato."),
 righe("Manovra 2027 · in approvazione", "Il Governo propone di tagliare ancora", [("Concordato (5%)","360 €"),("Concordato, inquilino giovane (1%)","72 €")], box="Il ddl di Bilancio 2027 porta la cedolare sul concordato dal <b>10% al 5%</b>, e all'<b>1%</b> con inquilini giovani. Il Parlamento può ancora cambiarla.", note="Aggiornato al 9/12/2026. Ti aggiorno appena la legge è approvata."),
 testo("Chi ti aiuta", "A Perugia c'è <em>UPPI</em>", "L'associazione dei piccoli proprietari ti segue nel contratto a canone concordato.", "Via San Bartolomeo 61, Ponte San Giovanni<br><b>349 846 0761</b> · perugia.uppi@gmail.com"),
], "CONCORDATO", """
Affitti casa? Con il canone concordato paghi metà tasse 💶

Esempio con un affitto da 600 € al mese (7.200 € l'anno):
🔹 Canone libero, cedolare al 21%: 1.512 €
🔹 Canone concordato, cedolare al 10%: 720 €
Risparmi 792 € l'anno.

La Manovra 2027 propone di portare la cedolare sul concordato al 5%, e all'1% con inquilini giovani. Il Parlamento la sta ancora votando: ti aggiorno appena esce.

Per i contratti con i requisiti del canone concordato.
A Perugia ti segue UPPI: Via San Bartolomeo 61, Ponte San Giovanni · 349 846 0761.

👉 Commenta CONCORDATO e ti scrivo come funziona.
""", "#canoneconcordato #cedolaresecca #affitto #proprietari #uppi " + TAG_CITTA)

# ---------------------------------------------------------------- 18 dicembre
post("09_detrazione_interessi", "2026-12-18", "Mutuo prima casa: fino a 760 € l'anno indietro", [
 cover(f"Hai un mutuo prima casa? Ti ridanno fino a <em>760{NB}€</em> l'anno", "La detrazione degli interessi nel 730."),
 testo("La regola", "Recuperi il <em>19%</em> degli interessi", big="760 €", p="Il tetto è 4.000 € di interessi l'anno: il 19% di 4.000 € fa 760 €."),
 righe("Esempio", "Mutuo di 120.000 € a 25 anni", [("Interessi del primo anno","circa 3.900 €"),("Detrazione al 19%","circa 740 €")], note=NOTA_MUTUO, box="Li recuperi nel <b>730</b> o nel modello Redditi, come sconto sull'IRPEF."),
 testo("Attenzione", "Vale solo per l'<em>abitazione principale</em>", "Il mutuo deve essere ipotecario e servire a comprare la casa dove vivi.", "Per costruzione o ristrutturazione il tetto scende a <b>2.582,28 €</b>."),
], "730", """
Hai un mutuo per la prima casa? Ogni anno puoi recuperare fino a 760 € 💰

Nel 730 detrai il 19% degli interessi passivi, fino a 4.000 € l'anno.
Esempio: mutuo di 120.000 € a 25 anni al 3,3%. Il primo anno paghi circa 3.900 € di interessi e recuperi circa 740 €.

Vale per il mutuo ipotecario con cui compri la casa dove vivi. Per costruzione o ristrutturazione il tetto è 2.582,28 €.

Conserva la certificazione degli interessi che ti manda la banca.

👉 Commenta 730 e ti mando la lista dei documenti da tenere.
""", "#mutuo #730 #detrazioni #primacasa #mutuoprimacasa " + TAG_CITTA)

# ---------------------------------------------------------------- 19 dicembre
post("10_seconda_casa", "2026-12-19", "Seconda casa: quanto paghi di imposte", [
 cover(f"Seconda casa: il registro passa dal <em>2% al 9%</em>", "Stessa casa, due conti diversi."),
 righe("Acquisto da privato", "Registro sul valore catastale", [("Prima casa","2%"),("Seconda casa","9%")], box="In entrambi i casi aggiungi <b>50 €</b> di imposta ipotecaria e <b>50 €</b> di catastale. Minimo di registro: 1.000 €."),
 righe("Esempio · rendita 500 €", "Valore catastale 57.750 €", [("Prima casa","1.255 €"),("Seconda casa","5.298 €")], tot=("Differenza","4.043 €"), note="Imposte totali: registro + ipotecaria + catastale. Prima casa solo con i requisiti."),
 testo("Consiglio", "Cerchi una casa per le vacanze in Umbria?", "Chiedi la rendita catastale prima di fare l'offerta. Con quella calcoli le imposte al centesimo.", "La trovi nella <b>visura catastale</b>: costa pochi euro e la chiede anche l'agenzia."),
], "SECONDACASA", """
Seconda casa in Umbria? Il registro passa dal 2% al 9% 🏡

Se compri da un privato paghi il registro sul valore catastale:
🔹 Prima casa: 2%
🔹 Seconda casa: 9%
Più 50 € di ipotecaria e 50 € di catastale.

Esempio con rendita catastale di 500 € (valore catastale 57.750 €):
Prima casa 1.255 € · Seconda casa 5.298 €

Prima casa solo per chi ha i requisiti. Chiedi la visura catastale prima dell'offerta.

👉 Commenta SECONDACASA e ti mando le case vacanza in Umbria.
""", "#secondacasa #casavacanze #imposte #comprarecasa " + TAG_CITTA)

# ---------------------------------------------------------------- 20 dicembre
post("11_costruttore_iva", "2026-12-20", "Casa nuova dal costruttore: IVA al 4% o al 10%", [
 cover(f"Compri casa <em>nuova</em> dal costruttore? Paghi l'IVA", "Il conto cambia, e di molto."),
 righe("Prezzo 150.000 €", "IVA sul prezzo intero", [("Prima casa (4%)","6.000 €"),("Non prima casa (10%)","15.000 €")], box="Poi aggiungi registro, ipotecaria e catastale: <b>200 € ciascuna</b>.", note="Per i requisiti prima casa. Case di lusso (A/1, A/8, A/9): IVA al 22%."),
 righe("Confronto", "Usato da privato contro nuovo", [("Usato, prima casa","registro 2% sul catastale"),("Nuovo, prima casa","IVA 4% sul prezzo")], box="Sull'usato da privato paghi quasi sempre meno imposte. Sul nuovo spendi meno in bollette e lavori."),
 testo("Consiglio", "Chiedi la <em>classe energetica</em>", "Una casa in classe A o B ti costa meno di gas e luce. Molte banche ti danno anche il mutuo green, con tasso più basso."),
], "NUOVO", """
Casa nuova dal costruttore? Paghi l'IVA sul prezzo intero 🏗️

Esempio su 150.000 €:
🔹 Prima casa, IVA al 4%: 6.000 €
🔹 Non prima casa, IVA al 10%: 15.000 €
Più registro, ipotecaria e catastale da 200 € ciascuna.

Sull'usato da privato paghi il registro sul valore catastale, quasi sempre meno. Sul nuovo risparmi in bollette e lavori.

Prima casa solo con i requisiti. Per le case di lusso l'IVA è al 22%.

👉 Commenta NUOVO e ti mando le nuove costruzioni in Umbria.
""", "#nuovacostruzione #iva #primacasa #comprarecasa " + TAG_CITTA)

# ---------------------------------------------------------------- 21 dicembre
post("12_classifica_pg", "2026-12-21", "Le città più care della provincia di Perugia", [
 cover(f"La città più cara della provincia di Perugia non è <em>Perugia</em>", "Prezzo medio al metro quadro, novembre 2026."),
 barre("€ al metro quadro", "Dalla più cara", [("Corciano",1894,"1.894 €"),("Assisi",1519,"1.519 €"),("Perugia",1432,"1.432 €"),("Bastia",1404,"1.404 €"),("Città di C.",1320,"1.320 €")], hi="Corciano"),
 barre("€ al metro quadro", "Le più economiche", [("Todi",1263,"1.263 €"),("Spoleto",1179,"1.179 €"),("Foligno",1125,"1.125 €"),("Gubbio",1040,"1.040 €")], hi="Gubbio", ),
 testo("Il conto", "Stessa casa da 90 m²", "A Corciano costa circa <b>170.500 €</b>, a Gubbio circa <b>93.600 €</b>.", "Quasi <b>77.000 €</b> di differenza a 40 minuti di strada."),
], "CLASSIFICA", """
La città più cara della provincia di Perugia è Corciano 📍

Prezzo medio al metro quadro:
1️⃣ Corciano 1.894 €
2️⃣ Assisi 1.519 €
3️⃣ Perugia 1.432 €
4️⃣ Bastia Umbra 1.404 €
5️⃣ Città di Castello 1.320 €
Poi Todi 1.263 €, Spoleto 1.179 €, Foligno 1.125 €, Gubbio 1.040 €.

Una casa da 90 m² costa circa 170.500 € a Corciano e 93.600 € a Gubbio.

Prezzi medi richiesti, Immobiliare.it, novembre 2026.

👉 Commenta CLASSIFICA e ti mando gli annunci della tua città.
""", "#corciano #assisi #perugia #bastiaumbra #cittadicastello #gubbio #umbria")

# ---------------------------------------------------------------- 22 dicembre
post("13_prezzi_salgono", "2026-12-22", "Dove i prezzi delle case salgono e dove scendono", [
 cover(f"Dove salgono i prezzi delle case in <em>Umbria</em>?", "Le variazioni dell'ultimo anno."),
 righe("In salita · un anno", "Dove le case costano di più", [("Corciano","+14,3%"),("Bastia Umbra","+8,6%"),("Perugia","+7,35%"),("Todi","+6,1%")], note="Novembre 2026 rispetto a novembre 2025. " + FONTE),
 righe("In discesa · un anno", "Dove costano un po' meno", [("Terni","−1,47%"),("Assisi","−1,4%"),("Gubbio","−1,3%"),("Città di Castello","−1,2%")], note="Novembre 2026 rispetto a novembre 2025. " + FONTE),
 testo("Cosa significa", "Vuoi comprare vicino a <em>Perugia</em>?", "Intorno a Perugia i prezzi corrono. A Terni e a Gubbio trovi prezzi fermi e più margine per trattare."),
], "PREZZI", """
Dove salgono i prezzi delle case in Umbria? 📈

In un anno (novembre 2026 su novembre 2025):
⬆️ Corciano +14,3% · Bastia Umbra +8,6% · Perugia +7,35% · Todi +6,1%
⬇️ Terni −1,47% · Assisi −1,4% · Gubbio −1,3% · Città di Castello −1,2%

Intorno a Perugia i prezzi corrono. A Terni e Gubbio hai più margine per trattare.

Prezzi medi richiesti, Immobiliare.it.

👉 Commenta PREZZI e ti mando il prezzo medio della tua zona.
""", "#prezzicase #mercatoimmobiliare #corciano #bastiaumbra " + TAG_CITTA)

# ---------------------------------------------------------------- 23 dicembre
post("14_caparra", "2026-12-23", "Caparra confirmatoria o penitenziale", [
 cover(f"Caparra: <em>confirmatoria</em> o penitenziale?", "La differenza che ti fa perdere, o raddoppiare, i soldi."),
 testo("Confirmatoria", "Se ti tiri indietro, la perdi", "Se rinuncia chi compra, il venditore tiene la caparra. Se rinuncia il venditore, restituisce il <b>doppio</b>.", "È quella più usata nei preliminari di compravendita."),
 testo("Penitenziale", "È il prezzo per poter recedere", "Chi vuole uscire dall'accordo paga la caparra e chiude lì. Nessuno può chiedere di più."),
 testo("Consiglio", "Leggi la parola scritta nel <em>preliminare</em>", "Prima di firmare chiedi quale caparra è prevista e quanto vale. Di solito si versa con assegno o bonifico tracciabile.", "Hai dubbi? Fallo leggere al notaio prima della firma."),
], "CAPARRA", """
Caparra confirmatoria o penitenziale? Leggi bene prima di firmare ✍️

🔹 Confirmatoria: se rinunci tu che compri, il venditore la tiene. Se rinuncia il venditore, ti restituisce il doppio.
🔹 Penitenziale: è il prezzo per poter uscire dall'accordo. Paghi quella e basta.

Nei preliminari si usa di solito la confirmatoria. Versala sempre con assegno o bonifico e falla leggere al notaio se hai dubbi.

👉 Commenta CAPARRA e ti mando i passaggi dalla proposta al rogito.
""", "#caparra #preliminare #compromesso #comprarecasa #rogito " + TAG_CITTA)

# ---------------------------------------------------------------- 24 dicembre
post("15_regalo_casa", "2026-12-24", "Comprare casa nel 2027: 4 cose da fare a gennaio", [
 cover(f"Nel 2027 vuoi comprare casa? Inizia da <em>queste 4 cose</em>", "Il regalo di Natale più utile: un piano."),
 testo("1 e 2", "Fai i conti, poi chiedi alla banca", "Calcola quanto puoi pagare di rata: circa un terzo dello stipendio netto. Poi chiedi una <b>prevalutazione</b> del mutuo, anche a più banche."),
 testo("3", "Metti da parte l'<em>anticipo</em>", "La banca copre di solito l'80% del prezzo. Su una casa da 120.000 € ti servono circa 24.000 € più le spese."),
 testo("4", "Scegli 2 zone e attiva gli avvisi", "Guarda i prezzi medi al metro quadro e salva le ricerche: quando esce una casa giusta, la vedi per primo.", "Su cercocasaumbria.it gli avvisi sono gratuiti."),
], "PIANO", """
Nel 2027 vuoi comprare casa? Inizia da queste 4 cose 🎄

1️⃣ Calcola la rata che puoi pagare: circa un terzo dello stipendio netto.
2️⃣ Chiedi una prevalutazione del mutuo a più banche.
3️⃣ Metti da parte l'anticipo: su 120.000 € servono circa 24.000 € più le spese.
4️⃣ Scegli 2 zone e attiva gli avvisi gratuiti su cercocasaumbria.it.

Buona Vigilia da Cercocasa Umbria 🏡

👉 Commenta PIANO e ti mando la lista completa.
""", "#natale #comprarecasa #primacasa #mutuo " + TAG_CITTA)

# ---------------------------------------------------------------- 25 dicembre
post("16_proposta", "2026-12-25", "Proposta d'acquisto: cosa controllare", [
 cover(f"Firmi una proposta d'acquisto? <em>Controlla 4 cose</em>", "Una firma che ti impegna sul serio."),
 testo("1", "Il prezzo e la <em>scadenza</em>", "Scrivi fino a quando il venditore può accettare. Dopo quella data la proposta non vale più."),
 testo("2", "La clausola del <em>mutuo</em>", "Se ti serve il mutuo, scrivi che la proposta vale solo se la banca te lo concede. Così, se non arriva, recuperi i soldi."),
 testo("3 e 4", "Caparra e documenti", "Indica quanto versi e come. Chiedi visura, planimetria, APE e conformità urbanistica prima del rogito.", "Una volta accettata, la proposta ti vincola: fatti aiutare se hai dubbi."),
], "PROPOSTA", """
Firmi una proposta d'acquisto? Controlla 4 cose prima 🖊️

1️⃣ Prezzo e scadenza: fino a quando il venditore può accettare.
2️⃣ Clausola del mutuo: la proposta vale solo se la banca ti concede il mutuo.
3️⃣ Caparra: quanto versi e come, sempre tracciabile.
4️⃣ Documenti: visura, planimetria, APE e conformità urbanistica.

Quando il venditore accetta, la proposta ti vincola.

Buon Natale da Cercocasa Umbria 🎄

👉 Commenta PROPOSTA e ti mando la checklist.
""", "#proposta #comprarecasa #primacasa #rogito " + TAG_CITTA)

# ---------------------------------------------------------------- 26 dicembre
post("17_documenti_vendere", "2026-12-26", "Vendi casa? I documenti da preparare", [
 cover(f"Vuoi vendere casa nel 2027? Prepara <em>questi documenti</em>", "Così non perdi il compratore all'ultimo."),
 righe("Da avere subito", "Prima di pubblicare l'annuncio", [("Atto di provenienza","rogito o successione"),("Visura e planimetria","catasto"),("APE","classe energetica")]),
 righe("Prima del rogito", "Li chiede il notaio", [("Conformità urbanistica","tecnico"),("Certificato impianti","se c'è"),("Spese condominiali","amministratore")], box="Se la planimetria non corrisponde alla casa, sistemala <b>prima</b>: al rogito blocca tutto."),
 testo("Consiglio", "Fai controllare la casa da un <em>geometra</em>", "Un controllo prima della vendita costa poco e ti evita di ridurre il prezzo all'ultimo momento."),
], "VENDO", """
Vuoi vendere casa nel 2027? Prepara questi documenti 📂

Subito:
🔹 Atto di provenienza (rogito o successione)
🔹 Visura e planimetria catastale
🔹 APE con la classe energetica

Prima del rogito:
🔹 Conformità urbanistica
🔹 Certificati degli impianti, se ci sono
🔹 Situazione delle spese condominiali

Se la planimetria non corrisponde alla casa, sistemala prima di firmare il preliminare.

👉 Commenta VENDO e ti spiego come pubblicare l'annuncio su cercocasaumbria.it.
""", "#vendocasa #vendere #documenti #ape " + TAG_CITTA)

# ---------------------------------------------------------------- 27 dicembre
post("18_ape", "2026-12-27", "APE: cos'è e quanto rischi senza", [
 cover(f"Vendi o affitti senza <em>APE</em>? Rischi la multa", "L'attestato della classe energetica."),
 testo("Cos'è", "La <em>pagella energetica</em> della casa", "Lo firma un tecnico abilitato, vale 10 anni e dà alla casa una classe dalla A4 alla G."),
 righe("Le multe", "Cosa rischi", [("Classe non nell'annuncio","500-3.000 €"),("Vendita senza APE","3.000-18.000 €")], note="D.Lgs. 192/2005."),
 testo("Quanto costa", "Per un appartamento", big="120-250 €", p="Per una casa indipendente si sale verso i 250-500 €. Chiedi se il prezzo comprende IVA e sopralluogo."),
], "APE", """
Vendi o affitti casa senza APE? Rischi la multa ⚡

L'APE è la pagella energetica della casa: lo firma un tecnico, vale 10 anni e assegna una classe dalla A4 alla G.

Le multe:
🔹 Classe energetica non scritta nell'annuncio: da 500 a 3.000 €
🔹 Vendita senza APE: da 3.000 a 18.000 €

Per un appartamento l'APE costa di solito 120-250 €.

👉 Commenta APE e ti spiego cosa scrivere nell'annuncio.
""", "#ape #classeenergetica #vendocasa #affitto " + TAG_CITTA)

# ---------------------------------------------------------------- 28 dicembre
post("19_fisso_variabile", "2026-12-28", "Mutuo fisso o variabile a fine 2026", [
 cover(f"Mutuo <em>fisso</em> o variabile? I numeri di dicembre", "Gli indici a cui le banche agganciano il tasso."),
 righe("Indici al 3/12/2026", "Da qui parte il tuo tasso", [("Fisso · IRS 25 anni","3,37%"),("Variabile · Euribor 3 mesi","2,787%")], box="La banca aggiunge il suo <b>spread</b>: il tasso che paghi è indice + spread.", note="Fonte: Facile.it, fixing del 3/12/2026."),
 testo("Fisso", "Paghi la stessa rata per sempre", "Parti con un tasso più alto, ma sai sempre quanto spendi. Adatto se hai un solo stipendio o poco margine."),
 testo("Variabile", "Parti più basso, ma la rata si muove", "Se l'Euribor sale, sale anche la rata. Valuta il <b>variabile con tetto</b> (CAP): la rata non supera un limite fissato.", "Chiedi alla banca di simulare la rata se il tasso sale di 2 punti."),
], "TASSO", """
Mutuo fisso o variabile? I numeri di dicembre 📊

Gli indici al 3 dicembre 2026:
🔹 Fisso, IRS 25 anni: 3,37%
🔹 Variabile, Euribor 3 mesi: 2,787%
Il tasso che paghi è indice + spread della banca.

Fisso: rata uguale per tutta la durata, parti più alto.
Variabile: parti più basso, ma la rata segue l'Euribor. Il variabile con tetto (CAP) mette un limite alla rata.

Chiedi sempre la simulazione con il tasso più alto di 2 punti.

👉 Commenta TASSO e ti mando le domande da fare in banca.
""", "#mutuo #tassofisso #tassovariabile #euribor #primacasa " + TAG_CITTA)

# ---------------------------------------------------------------- 29 dicembre
post("20_surroga", "2026-12-29", "Surroga del mutuo: cambi banca gratis", [
 cover(f"Hai un mutuo caro? Puoi <em>cambiare banca</em> gratis", "Si chiama surroga."),
 testo("Come funziona", "Porti il mutuo in un'altra banca", "La nuova banca paga il debito residuo alla vecchia e tu continui a pagare con un tasso migliore."),
 righe("Quanto costa", "Per legge, a te niente", [("Notaio","paga la banca"),("Perizia e istruttoria","nessuna spesa"),("Penale di estinzione","nessuna")], note="Legge 40/2007 (decreto Bersani)."),
 testo("Quando conviene", "Se il tuo tasso è più alto di quelli <em>di oggi</em>", "Confronta il tuo tasso con le offerte attuali e chiedi più preventivi. Puoi cambiare anche durata o passare dal variabile al fisso."),
], "SURROGA", """
Hai un mutuo con un tasso alto? Puoi cambiare banca senza spese 🔄

Con la surroga la nuova banca paga il debito alla vecchia, e tu continui con un tasso migliore.
Per legge (decreto Bersani, L. 40/2007) non paghi notaio, perizia, istruttoria e penali.

Conviene se il tuo tasso supera le offerte di oggi. Puoi anche passare dal variabile al fisso o cambiare durata.

👉 Commenta SURROGA e ti mando i documenti da preparare.
""", "#surroga #mutuo #risparmio #banca " + TAG_CITTA)

# ---------------------------------------------------------------- 30 dicembre
post("21_consap", "2026-12-30", "Fondo Consap: la garanzia dello Stato sul mutuo", [
 cover(f"Under 36? Lo Stato ti fa da <em>garante</em> sul mutuo", "Il Fondo di garanzia prima casa Consap."),
 righe("Chi può", "Le categorie con garanzia all'80%", [("Under 36","ISEE fino a 40.000 €"),("Giovani coppie","ISEE fino a 40.000 €"),("Genitori soli","ISEE fino a 40.000 €")], note="Con le altre condizioni del Fondo. Garanzia sulla quota capitale."),
 righe("I limiti", "Come funziona", [("Mutuo massimo","250.000 €"),("Garanzia","fino all'80%"),("Scadenza","31/12/2027")], box="La Manovra 2027 propone di allungare il Fondo fino al <b>2029</b>."),
 testo("Cosa ti dà", "La banca rischia meno", "Con la garanzia la banca può finanziarti una quota più alta del prezzo. Chiedila tu: non tutte la propongono."),
], "CONSAP", """
Hai meno di 36 anni? Lo Stato può farti da garante sul mutuo 🏠

Il Fondo Consap prima casa garantisce fino all'80% della quota capitale per:
🔹 under 36
🔹 giovani coppie
🔹 genitori soli
con ISEE fino a 40.000 €.

Mutuo massimo: 250.000 €. Il Fondo resta attivo fino al 31/12/2027 e la Manovra 2027 propone di allungarlo al 2029.

Con la garanzia la banca può finanziarti una quota più alta. Chiedila tu.

👉 Commenta CONSAP e ti mando i requisiti completi.
""", "#consap #under36 #mutuogiovani #primacasa " + TAG_CITTA)

# ---------------------------------------------------------------- 31 dicembre
post("22_bilancio_2026", "2026-12-31", "Il 2026 delle case in Umbria", [
 cover(f"Com'è andato il <em>2026</em> delle case in Umbria", "Perugia corre, Terni sta ferma."),
 righe("Perugia", "In un anno", [("Prezzo di vendita","+7,35%"),("Affitti","+2,94%")], tot=("Media oggi","1.432 €/m²"), note=FONTE),
 righe("Terni", "In un anno", [("Prezzo di vendita","−1,47%"),("Affitti","+2,14%")], tot=("Media oggi","1.070 €/m²"), note=FONTE),
 testo("Per il 2027", "Compri o affitti a Terni?", "A Terni gli affitti salgono e i prezzi di vendita no. Se hai l'anticipo, comprare può costarti meno dell'affitto."),
], "2027", """
Com'è andato il 2026 delle case in Umbria? 🥂

📍 Perugia: prezzi di vendita +7,35%, affitti +2,94%. Media 1.432 €/m².
📍 Terni: prezzi di vendita −1,47%, affitti +2,14%. Media 1.070 €/m².

A Terni gli affitti salgono e i prezzi no: con l'anticipo, comprare può costare meno dell'affitto.

Prezzi medi richiesti, Immobiliare.it, novembre 2026 su novembre 2025.

Buon anno da Cercocasa Umbria!
👉 Commenta 2027 e ti mando gli annunci più interessanti di gennaio.
""", "#capodanno #mercatoimmobiliare #prezzicase " + TAG_CITTA)

# ---------------------------------------------------------------- 1 gennaio
post("23_risparmio_anticipo", "2027-01-01", "Quanto mettere da parte ogni mese per l'anticipo", [
 cover(f"Obiettivo 2027: mettere da parte <em>l'anticipo</em>", "Quanto risparmiare ogni mese."),
 righe("Anticipo di 20.000 €", "Ogni mese ti servono", [("In 2 anni","833 €"),("In 3 anni","556 €"),("In 4 anni","417 €")]),
 testo("Perché 20.000 €", "Il 20% di una casa da <em>100.000 €</em>", "Con 100.000 € compri in media 70 m² a Perugia o 93 m² a Terni.", note=FONTE),
 testo("Consiglio", "Imposta un <em>bonifico automatico</em>", "Il giorno dello stipendio sposta la cifra su un conto separato. Così non la vedi e non la spendi."),
], "ANTICIPO", """
Obiettivo 2027: mettere da parte l'anticipo per la casa 🎯

Per 20.000 € di anticipo ti servono:
🔹 833 € al mese per 2 anni
🔹 556 € al mese per 3 anni
🔹 417 € al mese per 4 anni

20.000 € sono il 20% di una casa da 100.000 €: in media 70 m² a Perugia o 93 m² a Terni (Immobiliare.it, novembre 2026).

Imposta un bonifico automatico il giorno dello stipendio verso un conto separato.

Buon 2027!
👉 Commenta ANTICIPO e ti mando le case sotto i 100.000 €.
""", "#risparmio #anticipo #primacasa #obiettivi2027 " + TAG_CITTA)

# ---------------------------------------------------------------- 2 gennaio
post("24_aste_passi", "2027-01-02", "Comprare casa all'asta: i passi", [
 cover(f"Comprare casa <em>all'asta</em>: da dove inizi", "I passi prima di fare un'offerta."),
 testo("1", "Leggi la <em>perizia</em>", "Trovi tutto: stato della casa, abusi, occupanti, spese condominiali non pagate. È gratis sul Portale delle Vendite Pubbliche."),
 testo("2", "Visita la casa con il <em>custode</em>", "La visita è gratuita: la prenoti sul portale. Controlla tu quello che hai letto."),
 testo("3", "Prepara la <em>cauzione</em>", "Di solito vale il 10% del prezzo offerto e la versi con l'offerta. Se non vinci, ti torna indietro.", "Il saldo va pagato entro i termini dell'avviso, di solito 90-120 giorni."),
], "ASTA", """
Vuoi comprare casa all'asta in Umbria? Parti da qui ⚖️

1️⃣ Leggi la perizia: stato della casa, abusi, occupanti, spese non pagate. È gratis sul Portale delle Vendite Pubbliche.
2️⃣ Visita la casa con il custode: la prenoti gratis sul portale.
3️⃣ Prepara la cauzione: di solito il 10% dell'offerta. Se non vinci, ti torna indietro.

Il saldo si paga entro i termini dell'avviso.

👉 Commenta ASTA e ti mando le aste della settimana in Umbria.
""", "#asteimmobiliari #astegiudiziarie #casaallasta " + TAG_CITTA)

# ---------------------------------------------------------------- 3 gennaio
post("25_aste_costi", "2027-01-03", "Aste: le spese che non vedi nel prezzo", [
 cover(f"Casa all'asta a <em>20.000 €</em>? Aggiungi queste spese", "Il prezzo base non è tutto."),
 testo("1", "Le imposte", "Paghi registro, ipotecaria e catastale come in una vendita normale. Con i requisiti prima casa paghi il 2% sul valore catastale."),
 testo("2", "Il condominio <em>arretrato</em>", "Se il vecchio proprietario non ha pagato, l'amministratore può chiederti le spese dell'anno in corso e di quello prima."),
 testo("3", "Lavori e liberazione", "Molte case all'asta vanno sistemate. Se è occupata, controlla nella perizia chi la libera e in quanto tempo.", "Calcola un margine del <b>10-20%</b> sopra il prezzo d'asta."),
], "ASTA", """
Casa all'asta a 20.000 €? Aggiungi queste spese 💶

1️⃣ Imposte: registro, ipotecaria e catastale come in una vendita normale.
2️⃣ Condominio arretrato: l'amministratore può chiederti le spese dell'anno in corso e di quello precedente.
3️⃣ Lavori e liberazione: se la casa è occupata, leggi nella perizia chi la libera.

Tieni un margine del 10-20% sopra il prezzo d'asta.

👉 Commenta ASTA e ti mando le aste della settimana in Umbria.
""", "#asteimmobiliari #astegiudiziarie #casaallasta " + TAG_CITTA)

# ---------------------------------------------------------------- 4 gennaio
post("26_imu", "2027-01-04", "IMU: chi la paga e chi no", [
 cover(f"<em>IMU</em> sulla casa: la paghi o no?", "Le regole base."),
 testo("Non la paghi", "Sulla casa dove <em>vivi</em>", "L'abitazione principale è esente, con le sue pertinenze (una per categoria: C/2, C/6, C/7).", "Fanno eccezione le case di lusso: A/1, A/8 e A/9."),
 testo("La paghi", "Su seconde case, negozi e terreni", "L'aliquota la decide il tuo Comune. Le scadenze sono due: acconto a giugno e saldo a dicembre."),
 testo("Affitti a canone concordato?", "L'IMU scende del <em>25%</em>", "Sulla casa affittata a canone concordato paghi il 75% dell'IMU.", "Per i contratti con i requisiti."),
], "IMU", """
IMU: la paghi o no? 🏠

✅ Non la paghi sulla casa dove vivi (abitazione principale) e sulle pertinenze, una per categoria. Fanno eccezione le case di lusso A/1, A/8 e A/9.
❌ La paghi su seconde case, negozi e terreni. L'aliquota la decide il Comune: acconto a giugno, saldo a dicembre.
💡 Se affitti a canone concordato paghi il 75% dell'IMU (per i contratti con i requisiti).

👉 Commenta IMU e ti mando dove trovare le aliquote del tuo Comune.
""", "#imu #tasse #secondacasa #canoneconcordato " + TAG_CITTA)

# ---------------------------------------------------------------- 5 gennaio
post("27_studenti", "2027-01-05", "Affittare a studenti a Perugia", [
 cover(f"Affitti casa a <em>studenti</em> a Perugia?", "Il contratto giusto è il transitorio per studenti."),
 righe("Il contratto", "Transitorio per studenti universitari", [("Durata","da 6 a 36 mesi"),("Canone","concordato"),("Dove","città sede universitaria")], note="Legge 431/1998, art. 5."),
 testo("Perché conviene", "Paghi meno tasse", "Il canone è concordato: puoi scegliere la cedolare secca al 10% invece del 21%.", "Per i contratti con i requisiti."),
 testo("Consiglio", "Fatti aiutare da <em>UPPI</em>", "Ti aiuta a scrivere il contratto con i valori giusti dell'accordo territoriale di Perugia.", "349 846 0761 · perugia.uppi@gmail.com"),
], "STUDENTI", """
Affitti casa a studenti a Perugia? Usa il contratto giusto 🎓

Il transitorio per studenti universitari:
🔹 dura da 6 a 36 mesi
🔹 segue il canone concordato
🔹 vale nelle città sede di università, come Perugia

Con il concordato puoi scegliere la cedolare secca al 10% invece del 21%, per i contratti con i requisiti.

UPPI Perugia ti aiuta con il contratto: 349 846 0761 · perugia.uppi@gmail.com

👉 Commenta STUDENTI e ti spiego come pubblicare l'annuncio.
""", "#studenti #affittostudenti #perugia #unipg #canoneconcordato #uppi #umbria")

# ---------------------------------------------------------------- 6 gennaio
post("28_monolocale", "2027-01-06", "Quanto costa un monolocale in affitto", [
 cover(f"Quanto costa un <em>monolocale</em> in affitto?", "40 m², affitto medio al mese."),
 barre("Affitto al mese · 40 m²", "Città per città", [("Perugia",392,"392 €"),("Corciano",359,"359 €"),("Assisi",340,"340 €"),("Terni",286,"286 €"),("Foligno",278,"278 €"),("Spoleto",263,"263 €"),("Gubbio",253,"253 €")], hi="Perugia"),
 testo("Attenzione", "Aggiungi le <em>spese</em>", "Condominio, bollette e TARI non sono nel canone. Chiedile prima di firmare."),
 testo("Cauzione", "Al massimo <em>3 mensilità</em>", "Per legge il proprietario non può chiederti una cauzione più alta di 3 mesi di affitto."),
], "MONOLOCALE", """
Quanto costa un monolocale in affitto in Umbria? 🗝️

40 m², affitto medio al mese:
📍 Perugia 392 € · Corciano 359 € · Assisi 340 €
📍 Terni 286 € · Foligno 278 € · Spoleto 263 € · Gubbio 253 €

Condominio, bollette e TARI di solito si pagano a parte. La cauzione non può superare 3 mensilità.

Calcolo su 40 m² con i prezzi medi richiesti di Immobiliare.it, novembre 2026.

👉 Commenta MONOLOCALE e ti mando gli annunci in affitto.
""", "#monolocale #affitto #affittocasa " + TAG_CITTA + " #foligno")

# ---------------------------------------------------------------- 7 gennaio
post("29_due_stipendi", "2027-01-07", "Due stipendi: quanto mutuo vi danno", [
 cover(f"Due stipendi, <em>1.400 + 1.600 €</em>: quanto mutuo vi danno?", "Il conto per le coppie."),
 testo("La rata", "Un terzo di <em>3.000 €</em>", big="1.000 €", p="Insieme guadagnate 3.000 € netti: la rata può arrivare a circa 1.000 € al mese."),
 righe("Il mutuo", "Con 1.000 € di rata", [("A 25 anni","204.100 €"),("A 30 anni","228.300 €")], box="Con il 20% di anticipo, a 25 anni potete guardare case fino a circa <b>255.000 €</b>.", note=NOTA_MUTUO),
 testo("Attenzione", "Mutuo cointestato, <em>casa cointestata</em>", "Rispondete tutti e due per l'intera rata. Se non siete sposati, scrivete bene le quote di proprietà al rogito."),
], "COPPIA", """
Due stipendi, 1.400 + 1.600 €: quanto mutuo vi danno? 💑

Insieme fate 3.000 € netti: la rata può arrivare a circa 1.000 € al mese.
Con quella rata, al 3,3% fisso:
🔹 204.100 € in 25 anni
🔹 228.300 € in 30 anni
Con il 20% di anticipo arrivate a case da circa 255.000 €.

Con il mutuo cointestato rispondete tutti e due per l'intera rata. Se non siete sposati, scrivete bene le quote al rogito.

Esempio indicativo: decide la banca.

👉 Commenta COPPIA e ti mando le case dentro questo budget.
""", "#mutuo #coppia #primacasa #mutuocointestato " + TAG_CITTA)

# ---------------------------------------------------------------- 8 gennaio
post("30_durata_mutuo", "2027-01-08", "Mutuo a 20, 25 o 30 anni: quanto paghi di interessi", [
 cover(f"Mutuo a 20, 25 o 30 anni: quanto <em>paghi davvero</em>?", "Esempio su 120.000 €."),
 righe("Rata al mese", "120.000 € al 3,3%", [("20 anni","684 €"),("25 anni","588 €"),("30 anni","526 €")], note=NOTA_MUTUO),
 righe("Interessi totali", "Quanto dai in più alla banca", [("20 anni","44.100 €"),("25 anni","56.400 €"),("30 anni","69.200 €")], box="Da 20 a 30 anni risparmi <b>158 € al mese</b>, ma paghi <b>25.100 €</b> di interessi in più."),
 testo("Consiglio", "Scegli una durata e <em>rimborsa prima</em>", "Puoi estinguere in parte il mutuo prima della scadenza, senza penali sui mutui prima casa delle persone fisiche."),
], "DURATA", """
Mutuo a 20, 25 o 30 anni? Guarda gli interessi 📉

Esempio: 120.000 € al 3,3% fisso
🔹 20 anni: rata 684 €, interessi 44.100 €
🔹 25 anni: rata 588 €, interessi 56.400 €
🔹 30 anni: rata 526 €, interessi 69.200 €

Passando da 20 a 30 anni risparmi 158 € al mese, ma dai 25.100 € in più alla banca.

Sul mutuo prima casa puoi rimborsare in anticipo senza penali.

👉 Commenta DURATA e ti mando la tabella completa.
""", "#mutuo #interessi #rata #primacasa " + TAG_CITTA)

# ---------------------------------------------------------------- 9 gennaio
post("31_spese_condominio", "2027-01-09", "Spese condominiali: inquilino o proprietario", [
 cover(f"Spese di condominio: le paga <em>l'inquilino</em> o il proprietario?", "La regola generale."),
 righe("Inquilino", "Le spese di tutti i giorni", [("Pulizia scale","sì"),("Luce e acqua comuni","sì"),("Ascensore, uso","sì")]),
 righe("Proprietario", "Le spese straordinarie", [("Rifacimento facciata","sì"),("Tetto e impianti nuovi","sì"),("Compenso amministratore","di solito a metà")]),
 testo("Consiglio", "Scrivilo nel <em>contratto</em>", "Allega la tabella di ripartizione al contratto di affitto. Così eviti discussioni a fine anno.", "Con il canone concordato la tabella è già prevista dagli accordi."),
], "CONDOMINIO", """
Spese di condominio: chi le paga, inquilino o proprietario? 🏢

🔹 Inquilino: spese ordinarie di tutti i giorni (pulizia scale, luce e acqua comuni, uso dell'ascensore).
🔹 Proprietario: spese straordinarie (facciata, tetto, impianti nuovi).

Allega la tabella di ripartizione al contratto di affitto: eviti discussioni a fine anno.

👉 Commenta CONDOMINIO e ti mando la tabella completa.
""", "#condominio #affitto #inquilino #proprietari #uppi " + TAG_CITTA)

# ---------------------------------------------------------------- 10 gennaio
post("32_100mila_borghi", "2027-01-10", "Cosa compri con 100.000 € fuori città", [
 cover(f"Cosa compri con <em>100.000{NB}€</em> nei centri dell'Umbria?", "Metri quadri in media."),
 barre("Metri quadri con 100.000 €", "Città per città", [("Orvieto",63,"63 m²"),("Città di C.",76,"76 m²"),("Todi",79,"79 m²"),("Gubbio",96,"96 m²"),("Amelia",104,"104 m²"),("Narni",115,"115 m²")], hi="Narni"),
 righe("Prezzo al metro", "Orvieto contro Narni", [("Orvieto","1.576 €/m²"),("Narni","868 €/m²")], box="A Narni, con lo stesso budget, hai quasi il <b>doppio</b> dei metri quadri.", note=FONTE),
 testo("E tu?", "Dove vivresti con <em>100.000&nbsp;€</em>?", "Scrivi la tua città nei commenti: preparo un post sulle più votate."),
], "BORGHI", """
Cosa compri con 100.000 € nei centri dell'Umbria? 🏘️

Metri quadri in media:
📍 Orvieto 63 m²
📍 Città di Castello 76 m²
📍 Todi 79 m²
📍 Gubbio 96 m²
📍 Amelia 104 m²
📍 Narni 115 m²

A Narni (868 €/m²) hai quasi il doppio dei metri quadri di Orvieto (1.576 €/m²).

Prezzi medi richiesti, Immobiliare.it, novembre 2026.

💬 Tu dove vivresti con 100.000 €?
👉 Commenta BORGHI e ti mando gli annunci.
""", "#orvieto #narni #todi #gubbio #amelia #cittadicastello #umbria")

# ---------------------------------------------------------------- 11 gennaio
post("33_hinterland", "2027-01-11", "Corciano, Perugia o Bastia: quanto costa 90 m²", [
 cover(f"90 m² vicino a Perugia: <em>Corciano</em>, Perugia o Bastia?", "Tre comuni a 15 minuti uno dall'altro."),
 righe("90 m², prezzo medio", "Quanto spendi", [("Corciano","170.460 €"),("Perugia","128.880 €"),("Bastia Umbra","126.360 €")], note=FONTE),
 righe("In un anno", "Come si muovono i prezzi", [("Corciano","+14,3%"),("Bastia Umbra","+8,6%"),("Perugia","+7,35%")], note="Novembre 2026 su novembre 2025. " + FONTE),
 testo("Consiglio", "Guarda le <em>frazioni</em>", "Dentro Perugia le zone cambiano molto: Ponte Pattoli costa circa 1.008 €/m², il Centro e Elce circa 1.845 €/m²."),
], "PERUGIA", """
90 m² vicino a Perugia: Corciano, Perugia o Bastia? 🧭

Prezzo medio per 90 m²:
📍 Corciano 170.460 €
📍 Perugia 128.880 €
📍 Bastia Umbra 126.360 €

In un anno: Corciano +14,3%, Bastia +8,6%, Perugia +7,35%.
Dentro Perugia, Ponte Pattoli costa circa 1.008 €/m² e il Centro-Elce circa 1.845 €/m².

Prezzi medi richiesti, Immobiliare.it, novembre 2026.

👉 Commenta PERUGIA e ti mando gli annunci nella zona che preferisci.
""", "#corciano #perugia #bastiaumbra #ellera #pontesangiovanni #umbria")

# ---------------------------------------------------------------- 12 gennaio
post("34_cauzione", "2027-01-12", "Cauzione dell'affitto: le regole", [
 cover(f"Cauzione dell'affitto: <em>quanto</em> ti possono chiedere?", "Le regole della legge."),
 testo("Il limite", "Al massimo <em>3 mensilità</em>", big="3 mesi", p="Su un affitto da 500 € la cauzione può arrivare a 1.500 €, non di più."),
 testo("Gli interessi", "La cauzione ti frutta <em>interessi</em>", "Il proprietario deve riconoscerti gli interessi legali sulla cauzione, alla fine di ogni anno o alla fine del contratto."),
 testo("Alla fine", "Ti torna indietro", "Il proprietario la restituisce quando lasci la casa, togliendo solo i danni documentati o i canoni non pagati.", "Fai foto della casa all'ingresso e all'uscita."),
], "CAUZIONE", """
Cauzione dell'affitto: quanto ti possono chiedere? 🔐

🔹 Al massimo 3 mensilità: su 500 € di affitto, non più di 1.500 €.
🔹 Sulla cauzione ti spettano gli interessi legali.
🔹 Quando lasci la casa ti torna indietro, meno i danni documentati o i canoni non pagati.

Fai foto della casa quando entri e quando esci.

👉 Commenta CAUZIONE e ti mando la checklist per l'ingresso in casa.
""", "#affitto #cauzione #inquilino #proprietari " + TAG_CITTA)

# ---------------------------------------------------------------- 13 gennaio
post("35_registrazione", "2027-01-13", "Contratto d'affitto: registrarlo entro 30 giorni", [
 cover(f"Contratto d'affitto: hai <em>30 giorni</em> per registrarlo", "Chi lo fa e quanto costa."),
 testo("Chi", "Lo registra il <em>proprietario</em>", "Entro 30 giorni dalla firma, all'Agenzia delle Entrate, anche online. Poi dà copia all'inquilino."),
 righe("Quanto costa", "Dipende dalla tassazione", [("Con cedolare secca","zero registro e bollo"),("Senza cedolare","2% del canone annuo")], note="Imposta di registro minima 67 € senza cedolare."),
 testo("Attenzione", "Il contratto non registrato è <em>nullo</em>", "Senza registrazione il contratto non vale e il proprietario rischia sanzioni.", "Hai dubbi? A Perugia ti aiuta UPPI: 349 846 0761."),
], "CONTRATTO", """
Contratto d'affitto: va registrato entro 30 giorni 📝

🔹 Lo registra il proprietario all'Agenzia delle Entrate, anche online.
🔹 Con la cedolare secca non paghi imposta di registro e bollo.
🔹 Senza cedolare paghi il 2% del canone annuo (minimo 67 €).

Un contratto non registrato è nullo e il proprietario rischia sanzioni.

A Perugia ti aiuta UPPI: 349 846 0761 · perugia.uppi@gmail.com

👉 Commenta CONTRATTO e ti mando i passaggi per registrarlo online.
""", "#affitto #contratto #cedolaresecca #proprietari #uppi " + TAG_CITTA)

# ---------------------------------------------------------------- 14 gennaio
post("36_visita", "2027-01-14", "Visiti una casa? 6 cose da controllare", [
 cover(f"Visiti una casa? <em>Controlla questo</em>", "Quello che nelle foto non vedi."),
 righe("Dentro casa", "Guarda bene", [("Muffa e macchie","angoli e soffitti"),("Infissi","spifferi e condensa"),("Pressione dell'acqua","apri i rubinetti")]),
 righe("Fuori casa", "Chiedi e osserva", [("Esposizione","luce a che ora?"),("Rumori","vai anche di sera"),("Spese di condominio","quanto e cosa")]),
 testo("Consiglio", "Torna una <em>seconda volta</em>", "Visita la casa in un altro orario e portati un tecnico se pensi di fare lavori."),
], "VISITA", """
Visiti una casa? Controlla quello che nelle foto non vedi 👀

Dentro:
🔹 muffa e macchie su angoli e soffitti
🔹 infissi: spifferi e condensa
🔹 pressione dell'acqua: apri i rubinetti

Fuori:
🔹 esposizione: quando entra la luce?
🔹 rumori: torna anche di sera
🔹 spese di condominio: quanto e per cosa

Se pensi di fare lavori, porta un tecnico alla seconda visita.

👉 Commenta VISITA e ti mando la checklist da stampare.
""", "#visita #comprarecasa #primacasa #consigli " + TAG_CITTA)

# ---------------------------------------------------------------- 15 gennaio
post("37_mutuo_100", "2027-01-15", "Mutuo al 100%: come funziona", [
 cover(f"Mutuo al <em>100%</em>: si può comprare senza anticipo?", "Sì, ma non per tutti."),
 testo("Di solito", "La banca finanzia l'<em>80%</em>", "Il resto lo metti tu. Su 120.000 € sono 24.000 €, più le spese."),
 righe("Con la garanzia Consap", "Alcune banche arrivano al 100%", [("Mutuo 80% · 96.000 €","rata 470 €"),("Mutuo 100% · 120.000 €","rata 588 €")], note="Esempio a 25 anni, tasso fisso 3,3%. Requisiti Consap: under 36 e altre categorie con ISEE fino a 40.000 €."),
 testo("Attenzione", "Le spese restano a te", "Anche con il mutuo al 100% paghi imposte, notaio e agenzia. Non tutte le banche lo offrono: confronta più offerte."),
], "100", """
Mutuo al 100%: si può comprare casa senza anticipo? 🏠

Di solito la banca finanzia l'80% del prezzo. Con la garanzia del Fondo Consap alcune banche arrivano al 100%.

Esempio su 120.000 € a 25 anni, al 3,3% fisso:
🔹 Mutuo all'80% (96.000 €): rata 470 €
🔹 Mutuo al 100% (120.000 €): rata 588 €

Imposte, notaio e agenzia restano a tuo carico. Non tutte le banche lo offrono.

👉 Commenta 100 e ti mando i requisiti Consap.
""", "#mutuo100 #consap #under36 #primacasa #mutuo " + TAG_CITTA)
