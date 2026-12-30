# Video automatici Cercocasa Umbria – Guida

**Dove pubblica**
- Facebook: Pagina https://www.facebook.com/cercocasadovecome
- Instagram: profilo "Cercocasa Dove&Come Umbria" (deve essere Business e collegato alla Pagina Facebook qui sopra)
- TikTok: @cercocasa2020

**Ogni mattina 10 post** (dal 13/11/2026: i 6 di base + un secondo post per vendita Terni, vendita Perugia, affitto Perugia, asta Perugia; 10 è il limite sicuro per TikTok) (dal 27/10/2026), su Facebook, Instagram e TikTok:
vendita Terni, vendita Perugia, affitto Terni, affitto Perugia, asta Terni, asta Perugia.
Ogni video: apertura Cercocasa → post con le foto dell'annuncio (grafica nella cartella `grafica/`) → chiusura con i contatti.
Video verticale 1080x1920 per Instagram Reel e TikTok, quadrato 1080x1080 per Facebook. TikTok arriva come bozza nella Posta in arrivo dell'app sul telefono (Notifiche di sistema), da pubblicare scegliendo "Tutti".

**TikTok (28/10/2026):** app "Cercocasa Social" su developers.tiktok.com, per ora in Sandbox (account di prova @cercocasa2020). In Sandbox TikTok non rinnova la chiave: dura 24 ore, poi va rifatta l'autorizzazione (workflow "Collega TikTok"). Quando l'app viene approvata in Produzione, mettere in GitHub le chiavi di Produzione (`TIKTOK_CLIENT_KEY`, `TIKTOK_CLIENT_SECRET`) e ricollegare una volta. Per ripubblicare su un altro social gli annunci già usciti oggi: "Run workflow" con social = es. `tiktok` e "Ripubblica gli annunci di oggi" spuntato.
Il programma è `sei_post.py`; pubblica un post ogni 3 minuti (variabile `PAUSA_MINUTI`).
- Pubblicare a mano: Actions → Video giornaliero Cercocasa → Run workflow → togli "Solo prova" e scegli quanti post (1–6).
- Tornare al vecchio sistema (1 annuncio al giorno delle agenzie della rivista, anche su TikTok): crea la variabile `MODO_GIORNALIERO` = `uno`.

**Vecchio sistema (`MODO_GIORNALIERO` = `uno`):** uno su Facebook, uno su Instagram, uno su TikTok, ognuno con l'annuncio di **un'agenzia diversa** delle riviste, alternando Perugia e Terni.
Se preferisci lo stesso video su tutti e tre: GitHub → Settings → Secrets and variables → Actions → scheda **Variables** → crea `MODO_POST` = `uguale`.

Ogni giorno, da solo, il programma:
1. sceglie un annuncio nuovo dal sito (ruotando tra le agenzie, mai lo stesso due volte);
2. scarica le foto e crea un video verticale di circa 15 secondi;
3. scrive il testo del post con gli hashtag;
4. lo pubblica come Reel su Instagram e Facebook e lo manda a TikTok.

Ogni giorno tocca a **un'agenzia delle riviste**, alternando Perugia e Terni.

Gira gratis su **GitHub** (non serve toccare il server del sito).

---

## Passo 1 – Metti il programma su GitHub (10 minuti)

1. Crea un account gratuito su https://github.com (puoi usare casadovecome@gmail.com).
2. In alto a destra **+ → New repository**. Nome: `cercocasa-social`. Scegli **Private**. Clicca **Create repository**.
3. Clicca **uploading an existing file** e trascina tutti i file della cartella `cercocasa-social` (anche le cartelle `font` e `musica`). Clicca **Commit changes**.
4. La cartella `.github` a volte non viene caricata perché è "nascosta". Per sicurezza: **Add file → Create new file**, come nome scrivi
   `.github/workflows/video-giornaliero.yml`
   e incolla dentro il contenuto del file con lo stesso nome. **Commit changes**.

## Passo 2 – Fai una prova (senza pubblicare)

1. Nel repository apri la scheda **Actions** (se chiede di attivarle, conferma).
2. A sinistra clicca **Video giornaliero Cercocasa → Run workflow**, lascia la spunta su "Solo prova" → **Run workflow**.
3. Dopo 2–3 minuti apri l'esecuzione: in fondo, alla voce **Artifacts**, scarichi il video e il testo del post.

Se il video ti piace, passa al Passo 3. Fino a quel momento puoi già scaricare il video ogni giorno e pubblicarlo a mano.

## Passo 3 – Collega Instagram

Serve una sola volta. Requisiti: account Instagram **professionale (Business)** collegato alla **Pagina Facebook** "cercocasadovecome".

1. Su Instagram: Impostazioni → Tipo di account e strumenti → **Passa a un account professionale** → Business. Poi collegalo alla Pagina Facebook.
2. Vai su https://developers.facebook.com → **Le mie app → Crea app** → tipo **Business**.
3. Nell'app aggiungi il prodotto **Instagram** (API con accesso tramite Facebook).
4. Su https://business.facebook.com → Impostazioni → **Utenti di sistema** → aggiungi un utente di sistema (Amministratore), assegnagli la Pagina, l'account Instagram e l'app, poi **Genera token** con i permessi:
   `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`, `business_management`.
   Questo token **non scade**.
5. Per trovare il numero dell'account Instagram: apri https://developers.facebook.com/tools/explorer, incolla il token e chiedi
   `me/accounts?fields=instagram_business_account`. Il numero che compare in `instagram_business_account → id` è il tuo **IG_USER_ID**.
6. Su GitHub: **Settings → Secrets and variables → Actions → New repository secret**, crea:
   - `IG_USER_ID` = il numero del punto 5
   - `IG_TOKEN` = il token del punto 4

## Passo 3b – Collega Facebook

Usa lo stesso token di Instagram (il token dell'utente di sistema deve avere anche la Pagina assegnata e i permessi `pages_manage_posts` e `publish_video`).
Su GitHub crea il secret `FB_PAGE_ID` = il numero della Pagina Facebook (lo trovi in Pagina → Informazioni → Trasparenza della Pagina, oppure nello stesso risultato di `me/accounts`, alla voce `id`).

## Passo 4 – Collega TikTok

1. Vai su https://developers.tiktok.com, accedi con l'account TikTok e crea un'app.
2. Aggiungi il prodotto **Content Posting API** e i permessi `video.upload` (e `video.publish`).
3. Copia **Client key** e **Client secret** e mettili nei Secrets di GitHub come `TIKTOK_CLIENT_KEY` e `TIKTOK_CLIENT_SECRET`.
4. Il `TIKTOK_REFRESH_TOKEN` si ottiene facendo una volta il login con l'app: questo passaggio lo facciamo insieme.

**Come arriva su TikTok:** all'inizio il video arriva come **bozza** nelle notifiche dell'app TikTok: la apri, aggiungi un suono di tendenza (aiuta molto le visualizzazioni) e pubblichi. Quando TikTok approva la tua app, si può passare alla pubblicazione completamente automatica creando in GitHub la variabile `TIKTOK_MODO` = `diretto`.

## Le agenzie delle riviste

L'elenco è nel file `agenzie_rivista.json`. Per ogni agenzia servono:
- `id`: il numero che vedi nell'indirizzo della sua pagina sul sito (es. `agenzia.php?id=144` → 144);
- `nome`;
- `rivista`: `Perugia` oppure `Terni`.

Ogni mese, quando esce la rivista nuova, aggiorni l'elenco su GitHub (apri il file → matita ✏️ → modifica → Commit). Per sospendere un'agenzia metti `"attiva": false`.

## Musica

Metti 3–5 brani **senza diritti d'autore** (file .mp3) nella cartella `musica` del repository: il programma ne sceglie uno a caso per ogni video. Li trovi gratis su Pixabay Music o nella YouTube Audio Library. Senza brani il video viene creato muto.

## Orario

Pubblica ogni mattina verso le 8 (ora italiana). Per cambiarlo, modifica la riga `cron` nel file `.github/workflows/video-giornaliero.yml` (l'orario è quello inglese: d'estate 2 ore indietro, d'inverno 1 ora).

## Da sapere

- Il file `pubblicati.json` è la memoria degli annunci già usati: non cancellarlo.
- Controlla che nelle condizioni del portale le agenzie accettino la promozione dei loro annunci sui social.
- Per pubblicare un annuncio preciso: `python cercocasa_social.py --id 4586`.

**TikTok – REQUISITI FISSI (decisi da Felice il 02/11/2026, da rispettare sempre):**
- Il collegamento TikTok deve essere **permanente**: niente ricollegamenti a mano ogni giorno. L'unica strada è l'app in **Produzione** (in Sandbox TikTok non rinnova la chiave).
- Ogni annuncio su TikTok deve avere **la sua descrizione** (prezzo, zona, locali, agenzia, codice, hashtag della città) e **la sua copertina** (la foto/copertina dell'annuncio, non la sigla). Mai la stessa descrizione o la stessa copertina per annunci diversi.
- Descrizione e copertina automatiche funzionano solo con `TIKTOK_MODO=diretto` (variabile del repository). In modo `bozza` TikTok non accetta né testo né copertina via API: per questo esiste `tiktok-descrizioni.md`. Appena l'app è approvata: mettere `TIKTOK_MODO=diretto`.
- **06/11/2026: TikTok ha RIFIUTATO l'app "Cercocasa Social"** ("Applications intended for personal use or internal company use are not eligible for approval"). Con una nostra app la Produzione non si ottiene. Strada scelta (10/11): **Zernio** (zernio.com, gratis per i primi 2 account, post illimitati, API inclusa): secret `ZERNIO_KEY` (ed eventualmente `ZERNIO_TIKTOK_ACCOUNT`; se manca il sistema trova da solo l'account TikTok collegato). In alternativa, a pagamento: **Upload-Post** (upload-post.com, servizio già approvato da TikTok, piano Basic): collegamento permanente, pubblicazione diretta con descrizione (`tiktok_title`) e copertina (`cover_timestamp` sulla foto dell'annuncio). Il sistema lo usa da solo quando su GitHub ci sono i secret `UPLOADPOST_KEY` (chiave API) e `UPLOADPOST_USER` (nome del profilo creato su Upload-Post con TikTok collegato).
- Se la chiave scade (errore `invalid_grant`): lanciare "Collega TikTok" senza indirizzo, scaricare il reperto `link-tiktok`, autorizzare, poi rilanciare "Collega TikTok" con l'indirizzo `https://www.cercocasaumbria.it/?code=...`.

## Situazione dal 19/11/2026
- Facebook e Instagram: 6 post al giorno (vendita, affitto, asta a Terni e Perugia). Facebook quadrato 1080x1080, Instagram Reel verticale 1080x1920.
- TikTok: 1 video al giorno, ogni giorno un tipo diverso (rotazione sui 6 slot). Grafica = la stessa gabbia dei post (TIKTOK_STILE=gabbia), in verticale, SENZA sigla (dal 30/12/2026: parte subito con IN VENDITA/IN AFFITTO grande e il titolo; per tornare alla sigla SIGLA_APERTURA=si), sottotitoli abbinati alle foto, QR e chiusura.
- Altri stili TikTok rimasti nel codice: TIKTOK_STILE=editoriale (stile Trebbi), tour, voce.
- Le richieste al sito sono rallentate (0,7 s) per non far scattare fail2ban sui server di GitHub.

## Post del pomeriggio (dal 23/11/2026)
- Un Reel in più al giorno, solo Instagram, alle 18:30: workflow `post-strategia.yml`, programma `post_strategia.py`, grafica `grafica/strategia.html`. I post della mattina non cambiano.
- Tema del giorno: lunedì mercato (prezzi degli annunci sul portale), martedì un immobile, mercoledì consigli, giovedì un'agenzia, venerdì 5 proposte, sabato prestigio, domenica borghi umbri.
- Video 1080x1920, 20-35 secondi, titolo nel primo fotogramma (senza sigla), sottotitoli sincronizzati con la voce, logo sempre visibile, chiusura "Segui Cercocasa Umbria".
- Consigli e borghi si modificano nei file `strategia/consigli.json` e `strategia/borghi.json`. Foto dei borghi: metterle in `strategia/foto/` e scriverne i nomi nel campo `foto`.
- Reel in collaborazione: in `agenzie_rivista.json` aggiungi all'agenzia `"instagram": "nomeprofilo"`; il giovedì viene invitata come collaboratore (deve accettare).
- Memoria dei post usciti: `strategia.json`. Prova senza pubblicare: Actions → Post del pomeriggio → Run workflow con "Solo prova"; il video finisce nel ramo `prova-strategia`.

## Caroselli del giorno (dal 10/12/2026)
- Un carosello di consigli al giorno alle 20:07 (riserva 21:37), su Instagram (carosello), Facebook (post con più foto) e TikTok (video a scorrimento 9:16 via Zernio). Stile preso da Immobiliare.it Mutui: domanda sui soldi, numeri veri, "Commenta PAROLA".
- Workflow `caroselli-giorno.yml`, programma `caroselli_giorno.py`, contenuti in `caroselli-giorno/` (cartella con le jpg 1080x1350, video .mp4, `calendario.json`).
- Ogni social si segna a parte nel calendario (`instagram`, `facebook`, `tiktok`): se uno fallisce, il giro dopo riprova solo quello.
- Prova senza pubblicare: Actions → Caroselli del giorno → Run workflow con "Solo prova".
- Calendario pronto fino al 15/01/2027 (37 caroselli). Come farne di nuovi: `caroselli-giorno/strumenti/LEGGIMI.md`.
- Testi dei reel con l'avatar fino a metà gennaio: `reel-programmati/testi-avatar-dicembre-gennaio.md`.

## Annunci con Alvaro in stile presentatore (dall'11/12/2026)
- Approvato da Alvaro l'11/12: d'ora in poi gli annunci con Alvaro escono così. Alvaro scontornato davanti a una parete chiara, alternato alle foto a tutto schermo; all'inizio un segnaposto con la zona; schede grandi con metri, prezzo e sito; sottotitoli; chiusura Cercocasa.
- Programma: `reel-programmati/reel_presentatore.py ID` (parte da `annuncio-ID.mp4` e dalle foto in `caroselli/ID/`). Le frasi da tenere, la zona, la parete e le inquadrature di ogni annuncio sono nel `CONFIG` in cima al file. Serve il modello di scontorno RVM (link nel file).
- Ogni reel ha una parete, un'inquadratura e una musica diverse, per non sembrare sempre uguali. Abiti e gesti nuovi si ottengono solo con video nuovi da HeyGen (look invernali: cappotto, giacca pesante, maglione pesante).
- **Nome "Alvaro"**: l'avatar non lo dice più (la voce lo pronuncia male, richiesta di Alvaro 11/12). Al suo posto "sono di Cercocasa Ùmbria". Il nome resta solo scritto nelle didascalie.
- **Pronuncia "cercocasaumbria"**: in diversi video HeyGen l'accento cade sulla i ("umbrìa"). Il programma usa sempre la frase del sito presa dal reel 5564, che ha l'accento giusto (Ùmbria). Nei testi per HeyGen scrivere "Cercocasa Ùmbria punto it" e riascoltare prima di montare.
