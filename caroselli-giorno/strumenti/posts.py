FONTE = "Prezzi medi richiesti, Immobiliare.it, novembre 2026."
NOTA_MUTUO = "Esempio indicativo: tasso fisso 3,3%. L'importo vero lo decide la banca."

def cta(word):
    return {"theme": "dark", "cta": True, "html": f"""
<span class="tag">Ti è stato utile?</span>
<h2>Salvalo e mandalo a chi sta cercando casa in Umbria</h2>
<div class="pill">Commenta “{word}” e ti scrivo in DM</div>
<p class="p" style="opacity:.85">Case, appartamenti, affitti e aste: tutti gli annunci su cercocasaumbria.it</p>"""}

def bars(rows, hi=None, maxv=None):
    maxv = maxv or max(v for _, v, _ in rows)
    out = '<div class="rows">'
    for name, v, label in rows:
        w = int(140 + 520 * v / maxv)
        out += f'<div class="row{" hi" if name == hi else ""}"><span class="n">{name}</span><span class="bar" style="width:{w}px">{label}</span></div>'
    return out + "</div>"

POSTS = [
 {"id": "01_mutuo_1600", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Guadagni <em>1.600&nbsp;€</em> al mese.<br>Quanto mutuo ti danno?</h1>
<p class="sub">Il conto che fa la banca, con i prezzi veri dell'Umbria.</p>"""},
  {"html": """<span class="tag">Regola 1</span>
<h2>La rata può arrivare a <em>1/3</em> dello stipendio</h2>
<div class="big">533 €</div>
<p class="p">Con 1.600 € netti, la banca accetta di solito una rata fino a circa 533 € al mese.</p>""", "note": "Molte banche usano il limite del 30-35% del reddito netto."},
  {"html": """<span class="tag">Il calcolo</span>
<h2>Con 533 € di rata puoi chiedere circa:</h2>
<div class="line"><span>Mutuo a 25 anni</span><span>108.800 €</span></div>
<div class="line"><span>Mutuo a 30 anni</span><span>121.800 €</span></div>
<div class="box">Di solito la banca copre l'<b>80%</b> del prezzo. Con 25 anni e il 20% di anticipo puoi guardare case fino a circa <b>136.000 €</b>.</div>""", "note": NOTA_MUTUO},
  {"html": "<span class=\"tag\">Cosa compri con 136.000 €</span><h2>Metri quadri in media, per città</h2>" + bars([("Perugia",95,"95 m²"),("Spoleto",115,"115 m²"),("Foligno",121,"121 m²"),("Terni",127,"127 m²")], hi="Terni"), "note": FONTE},
  cta("MUTUO")]},

 {"id": "02_casa_120mila", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Una casa da <em>120.000&nbsp;€</em> non costa 120.000 €</h1>
<p class="sub">Le spese che devi mettere da parte prima del rogito.</p>"""},
  {"html": """<span class="tag">Prima casa, da privato</span>
<h2>Paghi il <em>2%</em> di registro sul valore catastale</h2>
<div class="box">Esempio: rendita catastale <b>500 €</b><br>500 × 1,05 × 110 = <b>57.750 €</b> di valore catastale<br>Registro al 2% = <b>1.155 €</b> (minimo 1.000 €)</div>
<p class="p">Poi aggiungi 50 € di imposta ipotecaria e 50 € di catastale.</p>""", "note": "Per chi ha i requisiti prima casa. Se compri da un costruttore paghi l'IVA al 4%."},
  {"html": """<span class="tag">Il conto</span>
<h2>Esempio su 120.000 €</h2>
<div class="line"><span>Prezzo</span><span>120.000 €</span></div>
<div class="line"><span>Imposte</span><span>1.255 €</span></div>
<div class="line"><span>Agenzia 3% + IVA</span><span>4.392 €</span></div>
<div class="line"><span>Notaio e mutuo</span><span>preventivo</span></div>
<div class="line tot"><span>Totale</span><span>oltre 125.600 €</span></div>""", "note": "La provvigione cambia da agenzia ad agenzia: chiedila prima della proposta."},
  {"html": """<span class="tag">Consiglio</span>
<h2>Chiedi <em>2 preventivi</em> al notaio</h2>
<p class="p">Fallo prima di firmare la proposta d'acquisto. Così sai quanta liquidità ti serve davvero oltre all'anticipo.</p>
<div class="box">Con il mutuo aggiungi anche <b>perizia</b> e <b>istruttoria</b> della banca.</div>"""},
  cta("SPESE")]},

 {"id": "03_120mila_mq", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Cosa compri con <em>120.000&nbsp;€</em> in Umbria?</h1>
<p class="sub">Da Corciano a Gubbio la differenza supera i 50 m².</p>"""},
  {"html": "<span class=\"tag\">Metri quadri in media</span><h2>Stesso budget, 7 città</h2>" + bars([("Corciano",63,"63 m²"),("Assisi",79,"79 m²"),("Perugia",84,"84 m²"),("Spoleto",102,"102 m²"),("Foligno",107,"107 m²"),("Terni",112,"112 m²"),("Gubbio",115,"115 m²")], hi="Gubbio"), "note": FONTE},
  {"html": """<span class="tag">Prezzo al metro</span>
<h2>Corciano costa quasi il <em>doppio</em> di Terni</h2>
<div class="line"><span>Corciano</span><span>1.894 €/m²</span></div>
<div class="line"><span>Perugia</span><span>1.432 €/m²</span></div>
<div class="line"><span>Foligno</span><span>1.125 €/m²</span></div>
<div class="line"><span>Terni</span><span>1.070 €/m²</span></div>""", "note": FONTE},
  {"html": """<span class="tag">E tu?</span>
<h2>Dove compreresti con <em>120.000&nbsp;€</em>?</h2>
<p class="p">Scrivi la tua città nei commenti: preparo il prossimo post sulle zone più votate.</p>"""},
  cta("CASA")]},

 {"id": "04_affitto_o_mutuo", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Affitto o mutuo?<br><em>70&nbsp;m²</em> a Perugia e a Terni</h1>
<p class="sub">I numeri, città per città.</p>"""},
  {"html": """<span class="tag">Perugia</span>
<h2>70 m² in affitto o in acquisto</h2>
<div class="line"><span>Affitto medio</span><span>685 €/mese</span></div>
<div class="line"><span>Prezzo medio</span><span>100.240 €</span></div>
<div class="line"><span>Rata mutuo 80%, 25 anni</span><span>393 €/mese</span></div>
<div class="line tot"><span>Anticipo da avere</span><span>20.050 €</span></div>""", "note": NOTA_MUTUO + " " + FONTE},
  {"html": """<span class="tag">Terni</span>
<h2>70 m² in affitto o in acquisto</h2>
<div class="line"><span>Affitto medio</span><span>501 €/mese</span></div>
<div class="line"><span>Prezzo medio</span><span>74.900 €</span></div>
<div class="line"><span>Rata mutuo 80%, 25 anni</span><span>294 €/mese</span></div>
<div class="line tot"><span>Anticipo da avere</span><span>14.980 €</span></div>""", "note": NOTA_MUTUO + " " + FONTE},
  {"html": """<span class="tag">Attenzione</span>
<h2>La rata più bassa non basta per decidere</h2>
<p class="p">Se compri, aggiungi le imposte, il notaio, l'agenzia, il condominio e la manutenzione.</p>
<div class="box">Se pensi di cambiare città entro <b>3-4 anni</b>, con l'affitto resti libero di spostarti.</div>"""},
  cta("AFFITTO")]},

 {"id": "05_zone_care", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Stessa città,<br><em>prezzo quasi doppio</em></h1>
<p class="sub">Le zone più care e più economiche di Perugia e Terni.</p>"""},
  {"html": """<span class="tag">Perugia · 80 m²</span>
<h2>Centro ed Elce contro Ponte Pattoli</h2>
<div class="line"><span>Centro, Elce</span><span>147.600 €</span></div>
<div class="line"><span>Ponte Pattoli, Cordigliano</span><span>80.640 €</span></div>
<div class="box">In un anno Perugia è salita del <b>7,35%</b> al metro quadro.</div>""", "note": "Calcolo su 1.845 e 1.008 €/m². " + FONTE},
  {"html": """<span class="tag">Terni · 80 m²</span>
<h2>Tuillo e Villa Palma contro Borgo Bovio</h2>
<div class="line"><span>Tuillo, Villa Palma, Piedimonte</span><span>104.080 €</span></div>
<div class="line"><span>Borgo Bovio, Brin</span><span>65.920 €</span></div>
<div class="box">A Terni i prezzi sono scesi dell'<b>1,47%</b> in un anno.</div>""", "note": "Calcolo su 1.301 e 824 €/m². " + FONTE},
  {"html": """<span class="tag">La tua zona</span>
<h2>Vuoi sapere quanto costa <em>la tua</em> zona?</h2>
<p class="p">Scrivi il quartiere nei commenti. Rispondo con il prezzo medio al metro quadro.</p>"""},
  cta("ZONA")]},

 {"id": "06_under36_2027", "slides": [
  {"theme": "cover", "html": """<span class="logo">CERCOCASA UMBRIA</span>
<h1>Hai meno di 36 anni e vuoi comprare casa nel <em>2027</em>?</h1>
<p class="sub">Cosa vale oggi e cosa propone la Manovra.</p>"""},
  {"html": """<span class="tag">Vale già</span>
<h2>Garanzia dello Stato fino all'<em>80%</em> del mutuo</h2>
<p class="p">Il Fondo Consap prima casa copre fino all'80% del mutuo per under 36 con ISEE fino a 40.000 €.</p>
<div class="box">Oggi il fondo resta attivo fino al <b>31 dicembre 2027</b>. La Manovra 2027 propone di allungarlo al <b>2029</b>.</div>""", "note": "Aggiornato al 9/12/2026. La Legge di Bilancio 2027 è ancora in approvazione."},
  {"html": """<span class="tag">In arrivo</span>
<h2>Più tempo per spostare la <em>residenza</em></h2>
<div class="line"><span>Oggi</span><span>18 mesi</span></div>
<div class="line"><span>Con la Manovra 2027</span><span>24 mesi</span></div>
<p class="p">Il ddl allunga a 2 anni anche il riacquisto e il credito d'imposta.</p>""", "note": "Art. 41 del ddl di Bilancio 2027, se approvato."},
  {"html": """<span class="tag">Non c'è più</span>
<h2>L'esenzione dalle imposte per gli under 36</h2>
<p class="p">Lo sconto su registro, ipotecaria e catastale è finito. Il Governo sta valutando un ritorno con ISEE sotto 40.000 €.</p>
<div class="box">Paghi il normale <b>2%</b> di registro prima casa.</div>""", "note": "Ti aggiorno appena la legge è approvata."},
  cta("UNDER36")]},
]
