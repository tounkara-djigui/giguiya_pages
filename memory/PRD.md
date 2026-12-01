# PRD – Sito Associazione Giguiya (ASPCMT – Giguiya)

## Original problem statement
Ho bisogno di vostro aiuto a realizzare un sito angular per la nostra associazione. Giguiya. Vorrei che il sito si presenta moderno bellissimo. E inoltre vorrei che abbiamo un navbar: home, event: contente lista dei eventi per utente, premete le persone a registrarsi per prenotare eventi. con nome, cognome, email obbligatorio, numero opzionale, ogni prenotazione gli venga inviato inviate email di comferma di iscrizione. se vuoi fare il backned: predefinito in nestjs, va bene oppure python_fastapi. con database postgres. inoltre navbar deve avere anche Accesso: continente login, registrazione: solo per colore che vogliono essere nuovo socio, inoltre dopo le registrazionen gli vengonon inviate unn email di conferma e insieme a email di conferma gli vengono dette che fra qualche giorni possono essere contatto per il rilascio della carta della associazione e il passwordi come accedere il sito per controllare la loro situazione associativa se sono in regala al pagamento associativa; iscrizione e' 5 euro, e ogni la quota associativa e' 60 euro. login da la possibilita di utenti admin a gestire il sito es email con dominio xx@giguiya.it, possono a crearsi da soli password per gestire tutto quello che riguarda i contenuti del sito, nel caso questi email vengono confermato il link di confermazione.. inoltre sempre nel navbar: deve avere progetti: con al suo interno i nostri progetti; e che premette di registrare nuovi progetti, La parte login admin: ci permette a gestire utenti sia soci e sia le persone che si interessano i nostri eventi. Raccolta di chi siamo: poi ti fornisco il nostro status, qui dobbiamo riuscire a vedere lista di utenti e a verificare chi socio e se sono in regola con pagamenti e inoltre eventi la visualizzazione dipende: ogni singolo evento. Nella sessione dei progetti: inserisci: Sport: noi abbiamo una squadra maschile che gioca al campionato italiano poi ti fornisco la categoria. poi Intracci di comunita: che un progetto nostro realizzato grazie il contributoi della citta di Torino dove stiamo realizzando laboratorio di Treccine maliane, e il laboratorio della cucina maliana, delle gite, e eventi musicale aperti alla citadinanza. il Porgetto Baliba: realizzato insieme intersos e UNHCR nel 2023 per realizzazione dello sportello di ascolto aperto alla comunita maliana per facilitarli percorso di incluzione e alla cittadinanza. E raccolta di 5 X mille, Tutto resto senti libero di renderlo piu bello e stop. il sito deve essere scalabile ogni cosa al suo posto separate. e vorrei che sia angular versione standalone=true.

Follow-up: logo dell'associazione in alto; indirizzo Corso Casale 97 Torino, info@giguiya.it, 320 155 0017.

User choices: PostgreSQL, Python FastAPI, Resend gestito da Emergent, pagamenti segnati manualmente dall'admin, stile "Elegante scuro con accenti dorati".

## Architecture
- Frontend: Angular 20 standalone components (/app/frontend), lazy routes, signals, SCSS design tokens (styles/_*.scss), lucide-angular. `scripts/set-env.js` generates src/environments/environment.ts from REACT_APP_BACKEND_URL. Folders: core (config, models, services, guards, interceptors, utils), shared (components, pipes, directives, icons), features (home, events, projects, about, five-per-mille, membership, auth, member, admin).
- Backend: FastAPI modular (/app/backend/app): core (config, database, security, utils), models (SQLAlchemy async), schemas, services (email, templates, tokens, member, event), routers (auth, members, events, projects, admin/*). Tables auto-created on startup + seed.
- DB: PostgreSQL 15 (supervisor program `postgres`, DATABASE_URL in backend/.env).
- Auth: JWT httpOnly cookies (access 60m + refresh 7d), bcrypt, brute-force lockout, single-use hashed tokens for email verification / set-password / reset.
- Email: Emergent managed Resend (from_name "Associazione Giguiya", reply-to info@giguiya.it).

## User personas
- Visitatore: vede eventi/progetti, prenota eventi, dona 5x1000.
- Socio: si registra, crea password via link, vede tessera e stato pagamenti.
- Admin (@giguiya.it): gestisce soci, interessati, eventi, progetti.

## Core requirements (static)
Navbar Home/Eventi/Progetti/Chi siamo/5x1000/Accesso(Login, Registrazione socio); booking events (nome, cognome, email obbligatori, telefono opzionale) + email; member registration + email (tessera, 5€ + 60€, link password); admin self-signup @giguiya.it with verification; admin management; seeded projects; scalable separated structure.

## Implemented (2026-10-24)
- Full public site, booking flow with real confirmation emails, member registration + welcome email with set-password link, member area (tessera digitale, in regola status, fee history, bookings, change password), forgot/reset password.
- Admin: dashboard stats, Soci (toggles iscrizione/quota/tessera, filters, detail modal, quote per anno, note, reinvio email, elimina, CSV), Interessati (aggregated bookers, CSV), Eventi CRUD + prenotazioni per evento (CSV), Progetti CRUD.
- Logo associazione in navbar (emblema) + logo completo in Chi siamo, favicon; contatti reali in footer/chi siamo/email.
- Testing iteration_1: backend 18/18, frontend all flows pass. Minor fixes applied after: email 429 retry + guardrail ValueError caught, membership number collision retry, pending admin re-register no longer overwrites password, dynamic page titles, solid mobile menu.

## Placeholders to fill
- Categoria campionato squadra maschile [CATEGORIA DA DEFINIRE] – editable from admin Progetti
- 3 sample events (date/luogo da definire) – editable from admin Eventi
- Foto reali degli eventi dell'associazione (da fornire dal cliente)

## Update 2026-10-24 (MongoDB + file storage)
- Production has no PostgreSQL: user chose the built-in database. Backend migrated to MongoDB (motor, MONGO_URL/DB_NAME), same API. Postgres supervisor program/script removed.
- Emergent object storage: admin image upload (POST /api/admin/uploads, magic-byte + 8MB checks), public serving GET /api/files/{path}; upload button with preview in admin event/project forms; MediaUrlPipe resolves /api/files URLs.
- Hardening from iteration_3: lockout uses last X-Forwarded-For hop, duplicate booking checked before capacity, stats counts only published upcoming events.
- Testing iteration_3: backend 25/25, frontend 100%.

## Update 2026-10-24 (statuto + immagini Mali)
- Statuto PDF pubblicato in /docs/statuto-aspcmt-giguiya.pdf (frontend/public/docs); C.F. 97886490016; APS; approvato 23/07/2023.
- Contenuti riscritti dallo statuto: Chi siamo (finalità Art.2, attività Art.3, organi, ammissione soci), Home, Diventa socio (Consiglio direttivo, quota entro 31/12), 5x1000, email di benvenuto. Testi centralizzati in src/app/core/content/association.content.ts.
- Immagini reali del Mali (Wikimedia Commons, crediti nel footer): Djenné, Paese Dogon, Timbuctù, Mopti/Niger, Bandiagara come sfondi hero/page header + sezione "Scopri il Mali".
- PostgreSQL data moved to /app/.pgdata via /app/scripts/start-postgres.sh (supervisor program postgres) so it survives container restarts.

## Update 2026-10-24 (GitHub Pages workflow)
- Added /app/.github/workflows/deploy.yml: on push to `main` (or manual run) builds Angular from /frontend with base-href `/<repo-name>/`, copies index.html→404.html (SPA routes), .nojekyll, deploys via actions/deploy-pages.
- API URL comes from GitHub repo variable `API_URL` (Settings → Secrets and variables → Actions → Variables). Without it the Pages site is static only (no login/eventi/iscrizioni). Full site stays on Emergent.
- Static asset paths made relative (`images/...`, `docs/...`) and mediaUrl pipe strips leading `/` for non-API paths so the site works under a sub-path.
- Verified: local prod build with --base-href /giguiya_pages/ OK; preview pages render with no broken images.

## Update 2026-10-24 (prezzi xx € + rimozione "Staff @giguiya.it")
- Prezzi mostrati come "xx €" ovunque (frontend SITE.enrollmentFee/annualFee = 'xx'; backend ENROLLMENT_FEE_LABEL/ANNUAL_FEE_LABEL = "xx" usati in API soci ed email di benvenuto). Importi numerici ENROLLMENT_FEE/ANNUAL_FEE restano per i record pagamenti.
- Footer: link "Staff @giguiya.it" → "Area staff"; pagina login: testo "Crea l'account dell'area di gestione". La pagina registrazione-admin mantiene l'indicazione del dominio (serve per la validazione).

## Update 2026-10-24 (configurazione Render)
- Scelte cliente: frontend su GitHub Pages, backend su Render (free); immagini nel database (GridFS); email via SMTP casella Aruba (Resend SMTP come alternativa).
- /app/render.yaml (Blueprint, rootDir backend, requirements-render.txt minimale, health /api/health), /app/RENDER.md guida in italiano (Atlas, Render, variabile API_URL su GitHub).
- storage_service: senza EMERGENT_LLM_KEY usa GridFS bucket "uploads"; email_service: se SMTP_HOST impostato usa SMTP (465 SSL o STARTTLS), altrimenti Emergent. EMERGENT_EMAIL_KEY ora opzionale.
- server.py: CORS origin derivata da FRONTEND_URL (supporta URL con percorso, es. github.io/giguiya_pages).
- Verificato in ambiente tipo Render (venv pulito, nessuna chiave Emergent): health, login admin, upload+download immagine GridFS, CORS github.io, errore SMTP gestito. Anteprima Emergent invariata.
- Pubblicazione Emergent bloccata: crediti insufficienti (17,27 / 50).

## Update 2026-10-24 (dominio giguiya.it)
- Render live: https://giguiya-api-wpje.onrender.com (Atlas collegato). Workflow Pages usa questo URL come default.
- Preparato passaggio a dominio: workflow base-href "/", render.yaml FRONTEND_URL=https://giguiya.it. DNS Aruba attuale: A 31.11.35.15 (apex e www), MX mx.giguiya.it (A propri 62.149.128.x, non toccare).
- Passi utente: DNS Aruba (4 A GitHub + CNAME www), Pages custom domain + Enforce HTTPS, poi Save to GitHub, poi FRONTEND_URL su Render.
- 2026-10-25 verificato: https://giguiya.it live (HTTPS attivo, base "/", apiUrl onrender), github.io → 301 giguiya.it, www → 301 giguiya.it (CNAME ok su Cloudflare DNS, Google ancora in cache), CORS Render accetta https://giguiya.it, /eventi servito via 404.html SPA.

## Update 2026-10-26 (documentazione)
- /app/docs/DOCUMENTAZIONE.md (21 capitoli, italiano, nessuna password) + /app/docs/Giguiya_Documentazione.pdf (28 pagine, copertina scura/oro, indice) generato con /app/docs/build_pdf.py (markdown + Chromium headless). Verificato visivamente pagina per pagina.

## Update 2026-10-27 (approvazione staff, email Resend, galleria, tema)
- Staff: registrazione @giguiya.it → conferma email → admin_status "pending" → solo ADMIN_EMAIL (super admin) approva/revoca/elimina in /admin/staff (backend router admin/staff.py, require_super_admin; frontend superAdminGuard). Login pending → 403; /me restituisce role "pending" e is_super_admin. Email avviso al super admin e allo staff approvato. Seed: admin esistenti (non super) messi in pending una volta.
- Causa email mancanti in produzione: Render Free blocca SMTP. Aggiunto invio via Resend API HTTPS (RESEND_API_KEY + EMAIL_FROM), priorità Resend > SMTP > Emergent. render.yaml aggiornato.
- Progetti: campo gallery (max 12), gestione nel form admin, galleria + lightbox (frecce, Esc) nel dettaglio.
- Tema chiaro/scuro per visitatori (ThemeService, localStorage giguiya-theme, script anti-flash in index.html); colori hardcoded convertiti in variabili; zone su foto mantengono testo chiaro.
- Documentazione aggiornata a v1.1 (PDF rigenerato). Testing iteration_4: backend 33/33, frontend ok dopo fix contrasto foto, guard staff, navbar mobile, tastiera lightbox.

## Update 2026-12-01 (home senza quote, nuovo statuto PDF)
- Home: rimossi importi iscrizione/quota; sezione tesseramento ora invita a inviare una richiesta (3 passaggi). Importi restano visibili solo in /diventa-socio (e nell'email di benvenuto).
- Statuto: il PDF firmato (con verbale e nomi dei soci) è stato sostituito da un PDF impaginato generato dal testo integrale (Art. 1–23) trascritto dalla scansione, con correzioni dei soli refusi OCR; nessun nome di persona. Sorgente /app/docs/statuto/STATUTO.md, generatore /app/docs/statuto/build_statuto_pdf.py, output frontend/public/docs/statuto-aspcmt-giguiya.pdf (stesso nome, link invariati).

## Update 2026-12-01 (quote reali, modulo domande in Home)
- Quote reali: iscrizione 5 €, quota annuale 60 € (frontend config + backend *_FEE_LABEL). Visibili in /diventa-socio, area socio (con "Importo da versare") e admin; NON in Home.
- Home: sezione tesseramento con modulo "Chiedi informazioni" (POST /api/inquiries, honeypot, max 5/ora per IP, salvataggio in db.inquiries, email a ADMIN_EMAIL con reply-to del mittente). Admin → Richieste (GET /api/admin/inquiries).
- Fix dal report di test: ri-registrazione staff non verificato aggiorna password e invalida i vecchi link; tzdata aggiunto a requirements-render.txt (Windows).
- Findings aperti (report .emergent/testing/reports/iteration_1): logout non revoca token, vecchi link reset restano validi, seed owner non verificato, capacità eventi non atomica, eventi di esempio pubblicati su DB vuoto, login Safari (cookie terze parti), email localhost bloccate dal guard HTTPS, lockout per IP+email, fallback email Emergent su Render.

## Backlog
- P0: Cliente: configurare Resend (dominio giguiya.it su Aruba + chiave su Render) e fare Save to GitHub.
- P0: Ricevere dal cliente gli importi reali di iscrizione e quota annuale (ora "xx").
- P1: Pubblicare statuto (PDF) e codice fiscale; caricamento immagini da admin (object storage) invece di URL.
- P1: Galleria foto eventi/progetti; pagina squadra con calendario partite.
- P2: Pagamento online quote (Stripe), promemoria rinnovo quota annuale via email, migrazioni Alembic.

## Next tasks
- Ricevere dal cliente: statuto, codice fiscale, categoria campionato.
