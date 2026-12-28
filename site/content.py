"""Every word of the technology-artisans.eu site, in its four languages.

This file is the one source of the site's text; site/build.py prints the pages
from it. The Spanish, German and Italian texts are NOT internal text: they are
what a visitor reads, so they are written in that language on purpose (the
English-only rule's exception for text a user reads on screen).

The Diamond Core passages are taken word for word from the Diamond Core sales
brochure (diamond-core/docs/sales/brochure/brochure_text.py), so the brochure
and the site say the same thing. Re-copy them when the brochure changes.
"""

LANGUAGES = ("en", "es", "de", "it")

SITE = "https://technology-artisans.eu"

COMPANY = {
    "name": "Technology Artisans SRL",
    "address": "Avenue Edouard Kufferath 20, 1020 Brussels, Belgium",
    "vat": "BE 0821.323.942",
}

# Where the form's message ends up (Brevo on diamondcore.app forwards it to Tony).
CONTACT_TO = "info@diamondcore.app"

# Diamond Core receives the form and gives the live numbers (Tony, 2026-12-15, option A and
# "I want it dynamic"); both under /api/ so Diamond Core's front-door robot filter lets them through.
CONTACT_ENDPOINT = "https://diamondcore.app/api/technology-artisans/contact/"
NUMBERS_ENDPOINT = "https://diamondcore.app/api/technology-artisans/numbers/"
# Every page view hands Diamond Core a visit slip, filed in its Visitors Logbook (Tony,
# 2026-12-15: "the most complete possible log on the new site").
VISIT_ENDPOINT = "https://diamondcore.app/api/technology-artisans/visit/"

# Cloudflare's "are you human?" check (Turnstile; Tony's option B): the PUBLIC key of the widget
# Diamond Core's own form uses. The widget must list technology-artisans.eu among its hostnames.
TURNSTILE_SITE_KEY = "0x4AAAAAAD3EY2S2YkENLNKs"
TURNSTILE_SCRIPT = "https://challenges.cloudflare.com/turnstile/v0/api.js"

# Printed in the pages, shown when Diamond Core cannot be asked. Counted on diamondcore.app on
# 2026-12-15; the page replaces them with the live numbers on every visit.
FALLBACK_NUMBERS = {"games": 40652, "countries": 29, "languages": 9, "disciplines": 6}
NUMBER_KEYS = ("games", "countries", "languages", "disciplines")

DIAMOND_CORE = "https://diamondcore.app"

TEXT = {}

TEXT["en"] = {
    "meta": {
        "title": "Technology Artisans SRL — the company behind Diamond Core",
        "description": "Technology Artisans SRL, Brussels, builds and runs Diamond Core: "
                       "league management for baseball and softball federations.",
        "lang_name": "English",
    },
    "nav": {"product": "Diamond Core", "about": "About us", "contact": "Contact",
            "languages": "Language"},
    "hero": {
        "kicker": "The company behind Diamond Core · Baseball\u00a0&\u00a0softball",
        "h1": "Your whole season.<br>One place.",
        "sub": "League management for baseball and softball. Fixtures, rosters, live scoring, standings and statistics in a single system "
               "shared by your federation, your clubs and your public.",
        "cta_dc": "Discover Diamond Core",
        "cta_contact": "Talk to us",
        "shot_alt": "The Diamond Core home page: the day's games, the main sections and the competitions being played now",
    },
    "why": {
        "label": "Why Diamond Core",
        "h": "Running a league should not depend on paper and spreadsheets",
        "lead": "Most federations still run their season across scoresheets, email attachments and a "
                "league table kept on somebody’s laptop. It works until it does not: a lost sheet, a "
                "disputed tie-break, a weekend of results nobody can find. Diamond Core replaces that "
                "patchwork with one system that does the arithmetic for you and shows the result to everyone.",
        "today": "Today",
        "with_dc": "With Diamond Core",
        "problems": [
            ["Results stay at the ballpark",
             "Sheets are filled in by hand, filed away and rarely typed up. The season’s statistics depend on how much time somebody had.",
             "The scoresheet is the record. As the scorer enters each play, the box score, the standings and every player’s statistics update themselves."],
            ["The standings become an argument",
             "Each club counts the tie-break its own way, and promotion is worked out by hand on a Sunday night.",
             "You set the rules of the competition once: points, tie-breaks, who goes through. Every table is calculated from the games, and every tie-break is explained on the page."],
            ["Nobody can see the league",
             "No live scores, no player pages, nothing a parent, a journalist or a sponsor can look at.",
             "Every competition has a public website in nine languages: fixtures, live scores, box scores, player pages and rankings, ready for families, press and sponsors."],
            ["The ground has no internet",
             "No signal means no digital scoring, or back to paper and retyping everything later.",
             "The scoring laptop keeps working without a connection and sends the game up when the signal returns. Nothing is retyped."],
        ],
    },
    "who": {
        "h": "One system. Everyone in it.",
        "items": [
            ["Federation office", "Competitions, clubs, players, officials and official documents."],
            ["Scorers", "A digital scoresheet built for the pressure of a live game."],
            ["Coaches", "Line-ups, opponent reports and answers to the questions they really ask."],
            ["Players and families", "A personal page with every game and every statistic."],
            ["Press, sponsors, broadcasters", "Live scores, results and graphics for streams."],
        ],
    },
    "nums": {
        "h": "Already at work",
        "items": ["games on record",
                  "countries where games are played",
                  "languages",
                  "disciplines of baseball and softball"],
        "note": "Live figures from Diamond Core.",
    },
    "about": {
        "label": "About us",
        "h": "Technology Artisans SRL",
        "p1": "We are a software company in Brussels, founded in 2009. Our name holds the two things "
              "we care about: technology, and the craft of making it well by hand.",
        "p2": "Diamond Core, our platform for baseball and softball federations, is our work from end to end. We design it, build it and run it, and we "
              "work directly with the federations and leagues that use it.",
        "facts": [["2009", "founded"], ["Brussels", "Belgium"]],
    },
    "contact": {
        "label": "Contact",
        "h": "Tell us about your league",
        "lead": "A question, a demonstration, a quote: write to us and we will answer personally.",
        "name": "Your name",
        "organisation": "Federation, league or club",
        "email": "Your email address",
        "message": "Your message",
        "consent": "I agree that my message is used to answer me, as described in the {privacy}.",
        "privacy_link": "privacy notice",
        "send": "Send",
        "sending": "Sending…",
        "sent": "Thank you. Your message has been sent; we will answer you soon.",
        "invalid": "Please check the fields marked in red and try again.",
        "failed": "Your message could not be sent. Please write to us directly at {email}.",
        "no_script": "This form needs JavaScript. You can also write to us directly at {email}.",
    },
    "footer": {"privacy": "Privacy", "vat": "VAT"},
    "privacy": {
        "title": "Privacy notice",
        "updated": "Last updated: 15 December 2026",
        "sections": [
            ["Who we are",
             "Technology Artisans SRL, {address}, VAT {vat}, is responsible for the personal data "
             "described here. You can reach us at {to}."],
            ["What we collect",
             "Two things. First, every visit: when you open a page, it tells Diamond Core, our own system, which page it is, the page that sent you here, your browser's language and your screen size. Diamond Core's front door records that with your internet address, the country and network it belongs to, and what your browser says it is (for example Chrome on a phone). Second, only if you write to us: what you type into the contact form — your name, your organisation, your email address and your message. This site sets no cookies."],
            ["Why",
             "To count the visits and see where they come from, and to answer your message. The legal basis is our legitimate interest in knowing how our site is used and in answering you, and your own request when you write (Article 6(1)(b) and (f) of the GDPR)."],
            ["Who handles it",
             "The pages are served by one.com (Denmark). When you press Send, your message goes to "
             "Diamond Core, our own system, hosted by Hetzner (Germany). Diamond Core sends it as an "
             "email through Brevo (France); Cloudflare forwards it to our mailbox at Google (Gmail). "
             "Before sending, Cloudflare's “are you human?” check (Turnstile) looks at your browser to stop robots. Cloudflare and Google may process it outside the European Union, under the safeguards "
             "they publish for that purpose."],
            ["How long",
             "The record of each visit is kept 90 days, then deleted. Diamond Core keeps a copy of each message for 90 days, so that no message is lost if an email fails, and then deletes it. The email stays in our mailbox as long as the conversation needs it, and is deleted when you ask."],
            ["Your rights",
             "You may ask to see, correct or delete your data, or object to its use, by writing to {to}. "
             "You may also complain to the Belgian Data Protection Authority: {dpa}."],
        ],
    },
}

TEXT["es"] = {
    "meta": {
        "title": "Technology Artisans SRL — la empresa detrás de Diamond Core",
        "description": "Technology Artisans SRL, Bruselas, desarrolla y opera Diamond Core: gestión de "
                       "ligas para federaciones de béisbol y sófbol.",
        "lang_name": "Español",
    },
    "nav": {"product": "Diamond Core", "about": "Quiénes somos", "contact": "Contacto",
            "languages": "Idioma"},
    "hero": {
        "kicker": "La empresa detrás de Diamond Core · Béisbol\u00a0y\u00a0sóftbol",
        "h1": "Toda su temporada.<br>En un solo lugar.",
        "sub": "Gestión de ligas de béisbol y sóftbol. Calendarios, plantillas, anotación en directo, clasificaciones y estadísticas en un único "
               "sistema que comparten su federación, sus clubes y su público.",
        "cta_dc": "Descubra Diamond Core",
        "cta_contact": "Hable con nosotros",
        "shot_alt": "La página de inicio de Diamond Core: los partidos del día, las secciones principales y las competiciones en juego",
    },
    "why": {
        "label": "Por qué Diamond Core",
        "h": "Dirigir una liga no debería depender del papel y de las hojas de cálculo",
        "lead": "La mayoría de las federaciones todavía llevan la temporada repartida entre hojas de "
                "anotación, correos con adjuntos y una clasificación que alguien mantiene en su portátil. "
                "Funciona hasta que deja de funcionar: un acta perdida, un desempate discutido, un fin de "
                "semana de resultados que nadie encuentra. Diamond Core sustituye ese mosaico por un único "
                "sistema que hace las cuentas por usted y muestra el resultado a todos.",
        "today": "Hoy",
        "with_dc": "Con Diamond Core",
        "problems": [
            ["Los resultados se quedan en el campo",
             "Las hojas se rellenan a mano, se archivan y casi nunca se transcriben. Las estadísticas de la temporada dependen del tiempo que alguien tuvo.",
             "La hoja de anotación es el registro. A medida que el anotador introduce cada jugada, el box score, la clasificación y las estadísticas de cada jugador se actualizan solos."],
            ["La clasificación se convierte en una discusión",
             "Cada club cuenta el desempate a su manera, y el ascenso se calcula a mano un domingo por la noche.",
             "Usted fija una sola vez las reglas de la competición: puntos, desempates, quién se clasifica. Cada tabla se calcula a partir de los partidos y cada desempate se explica en la propia página."],
            ["Nadie ve la liga",
             "Sin resultados en directo, sin fichas de jugadores, nada que un padre, un periodista o un patrocinador pueda consultar.",
             "Cada competición tiene su web pública en nueve idiomas: calendario, resultados en directo, box scores, fichas de jugadores y rankings, lista para familias, prensa y patrocinadores."],
            ["El campo no tiene internet",
             "Sin cobertura no hay anotación digital, o se vuelve al papel y a transcribirlo todo después.",
             "El portátil de anotación sigue funcionando sin conexión y envía el partido cuando vuelve la señal. No se transcribe nada."],
        ],
    },
    "who": {
        "h": "Un solo sistema. Todos dentro.",
        "items": [
            ["Oficina de la federación", "Competiciones, clubes, jugadores, árbitros y documentos oficiales."],
            ["Anotadores", "Una hoja de anotación digital pensada para la presión de un partido en directo."],
            ["Entrenadores", "Alineaciones, informes del rival y respuestas a las preguntas que de verdad se hacen."],
            ["Jugadores y familias", "Una ficha personal con cada partido y cada estadística."],
            ["Prensa, patrocinadores, retransmisiones", "Resultados en directo y rótulos para las emisiones."],
        ],
    },
    "nums": {
        "h": "Ya en marcha",
        "items": ["partidos registrados",
                  "países donde se juegan partidos",
                  "idiomas",
                  "disciplinas de béisbol y sófbol"],
        "note": "Cifras en directo de Diamond Core.",
    },
    "about": {
        "label": "Quiénes somos",
        "h": "Technology Artisans SRL",
        "p1": "Somos una empresa de software de Bruselas, fundada en 2009. Nuestro nombre reúne lo que "
              "nos importa: la tecnología y el oficio de hacerla bien, a mano.",
        "p2": "Diamond Core, nuestra plataforma para federaciones de béisbol y sóftbol, es obra nuestra de principio a fin. Lo diseñamos, lo construimos y lo "
              "operamos, y trabajamos directamente con las federaciones y ligas que lo usan.",
        "facts": [["2009", "fundación"], ["Bruselas", "Bélgica"]],
    },
    "contact": {
        "label": "Contacto",
        "h": "Cuéntenos sobre su liga",
        "lead": "Una pregunta, una demostración, un presupuesto: escríbanos y le responderemos personalmente.",
        "name": "Su nombre",
        "organisation": "Federación, liga o club",
        "email": "Su correo electrónico",
        "message": "Su mensaje",
        "consent": "Acepto que mi mensaje se use para responderme, como se explica en el {privacy}.",
        "privacy_link": "aviso de privacidad",
        "send": "Enviar",
        "sending": "Enviando…",
        "sent": "Gracias. Su mensaje se ha enviado; le responderemos pronto.",
        "invalid": "Revise los campos marcados en rojo e inténtelo de nuevo.",
        "failed": "No se pudo enviar su mensaje. Escríbanos directamente a {email}.",
        "no_script": "Este formulario necesita JavaScript. También puede escribirnos directamente a {email}.",
    },
    "footer": {"privacy": "Privacidad", "vat": "IVA"},
    "privacy": {
        "title": "Aviso de privacidad",
        "updated": "Última actualización: 15 de diciembre de 2026",
        "sections": [
            ["Quiénes somos",
             "Technology Artisans SRL, {address}, IVA {vat}, es responsable de los datos personales "
             "descritos aquí. Puede escribirnos a {to}."],
            ["Qué recogemos",
             "Dos cosas. Primero, cada visita: al abrir una página, esta comunica a Diamond Core, nuestro propio sistema, qué página es, la página que le trajo aquí, el idioma de su navegador y el tamaño de su pantalla. La puerta de entrada de Diamond Core lo registra con su dirección de internet, el país y la red a los que pertenece, y lo que su navegador dice ser (por ejemplo, Chrome en un móvil). Segundo, solo si nos escribe: lo que usted escribe en el formulario de contacto — su nombre, su organización, su correo electrónico y su mensaje. Este sitio no usa cookies."],
            ["Para qué",
             "Para contar las visitas y saber de dónde vienen, y para responder a su mensaje. La base legal es nuestro interés legítimo en saber cómo se usa nuestro sitio y en responderle, y su propia solicitud cuando nos escribe (artículo 6, apartado 1, letras b) y f), del RGPD)."],
            ["Quién lo trata",
             "Las páginas las sirve one.com (Dinamarca). Al pulsar Enviar, su mensaje llega a Diamond "
             "Core, nuestro propio sistema, alojado en Hetzner (Alemania). Diamond Core lo envía como "
             "correo a través de Brevo (Francia); Cloudflare lo reenvía a nuestro buzón en Google (Gmail). "
             "Antes del envío, la comprobación «¿es usted humano?» de Cloudflare (Turnstile) examina su navegador para frenar a los robots. Cloudflare y Google pueden tratarlo fuera de la Unión Europea, con las garantías que "
             "publican para ello."],
            ["Durante cuánto tiempo",
             "El registro de cada visita se guarda 90 días y después se borra. Diamond Core guarda una copia de cada mensaje durante 90 días, para que ningún mensaje se pierda si falla un correo, y después la borra. El correo se queda en nuestro buzón mientras la conversación lo necesite, y se borra cuando usted lo pida."],
            ["Sus derechos",
             "Puede pedir ver, corregir o borrar sus datos, u oponerse a su uso, escribiendo a {to}. "
             "También puede reclamar ante la Autoridad de Protección de Datos de Bélgica: {dpa}."],
        ],
    },
}

TEXT["de"] = {
    "meta": {
        "title": "Technology Artisans SRL — das Unternehmen hinter Diamond Core",
        "description": "Technology Artisans SRL, Brüssel, entwickelt und betreibt Diamond Core: "
                       "Ligaverwaltung für Baseball- und Softballverbände.",
        "lang_name": "Deutsch",
    },
    "nav": {"product": "Diamond Core", "about": "Über uns", "contact": "Kontakt",
            "languages": "Sprache"},
    "hero": {
        "kicker": "Das Unternehmen hinter Diamond Core · Baseball\u00a0&\u00a0Softball",
        "h1": "Ihre ganze Saison.<br>An einem Ort.",
        "sub": "Ligaverwaltung für Baseball und Softball. Spielpläne, Kader, Live-Scoring, Tabellen und Statistiken in einem einzigen System, das "
               "Ihr Verband, Ihre Vereine und Ihr Publikum gemeinsam nutzen.",
        "cta_dc": "Diamond Core entdecken",
        "cta_contact": "Sprechen Sie mit uns",
        "shot_alt": "Die Startseite von Diamond Core: die Spiele des Tages, die wichtigsten Bereiche und die laufenden Wettbewerbe",
    },
    "why": {
        "label": "Warum Diamond Core",
        "h": "Eine Liga zu führen sollte nicht von Papier und Tabellenkalkulationen abhängen",
        "lead": "Die meisten Verbände organisieren ihre Saison noch immer mit Scoresheets, "
                "E-Mail-Anhängen und einer Tabelle, die jemand auf seinem Laptop pflegt. Das geht gut, "
                "bis es nicht mehr gut geht: ein verlorener Spielbericht, ein umstrittener Tiebreaker, ein "
                "Wochenende voller Ergebnisse, die niemand findet. Diamond Core ersetzt dieses Flickwerk "
                "durch ein einziges System, das die Rechenarbeit übernimmt und das Ergebnis allen zeigt.",
        "today": "Heute",
        "with_dc": "Mit Diamond Core",
        "problems": [
            ["Die Ergebnisse bleiben am Platz",
             "Scoresheets werden von Hand ausgefüllt, abgeheftet und selten abgetippt. Die Saisonstatistik hängt davon ab, wie viel Zeit jemand dafür hatte.",
             "Das Scoresheet ist der Datensatz. Während der Scorer jeden Spielzug erfasst, aktualisieren sich Box Score, Tabelle und die Statistiken jedes Spielers von selbst."],
            ["Die Tabelle wird zum Streitfall",
             "Jeder Verein rechnet den Tiebreaker anders, und über den Aufstieg wird am Sonntagabend von Hand entschieden.",
             "Sie legen die Regeln des Wettbewerbs einmal fest: Punkte, Tiebreaker, wer weiterkommt. Jede Tabelle wird aus den Spielen berechnet, und jeder Tiebreaker wird direkt auf der Seite erklärt."],
            ["Niemand sieht die Liga",
             "Keine Live-Ergebnisse, keine Spielerseiten, nichts, was Eltern, Journalisten oder Sponsoren aufrufen könnten.",
             "Jeder Wettbewerb erhält eine öffentliche Website in neun Sprachen: Spielplan, Live-Ergebnisse, Box Scores, Spielerseiten und Rankings, bereit für Familien, Presse und Sponsoren."],
            ["Am Platz gibt es kein Internet",
             "Ohne Netz kein digitales Scoring: zurück zum Papier, und später wird alles noch einmal abgetippt.",
             "Der Scoring-Laptop arbeitet ohne Verbindung weiter und überträgt das Spiel, sobald das Netz zurück ist. Nichts wird abgetippt."],
        ],
    },
    "who": {
        "h": "Ein System für alle Beteiligten",
        "items": [
            ["Verbandsgeschäftsstelle", "Wettbewerbe, Vereine, Spieler, Offizielle und amtliche Dokumente."],
            ["Scorer", "Ein digitales Scoresheet, gemacht für den Druck eines laufenden Spiels."],
            ["Trainer", "Aufstellungen, Gegneranalysen und Antworten auf die Fragen, die sie wirklich stellen."],
            ["Spieler und Familien", "Eine persönliche Seite mit jedem Spiel und jeder Statistik."],
            ["Presse, Sponsoren, Übertragung", "Live-Ergebnisse, Resultate und Einblendungen für Streams."],
        ],
    },
    "nums": {
        "h": "Bereits im Einsatz",
        "items": ["erfasste Spiele",
                  "Länder, in denen gespielt wird",
                  "Sprachen",
                  "Disziplinen in Baseball und Softball"],
        "note": "Live-Zahlen aus Diamond Core.",
    },
    "about": {
        "label": "Über uns",
        "h": "Technology Artisans SRL",
        "p1": "Wir sind ein Softwareunternehmen in Brüssel, gegründet 2009. Unser Name vereint, was uns "
              "wichtig ist: Technologie und das Handwerk, sie sorgfältig von Hand zu bauen.",
        "p2": "Diamond Core, unsere Plattform für Baseball- und Softballverbände, ist von Anfang bis Ende unsere Arbeit. Wir entwerfen, entwickeln und betreiben "
              "es, und wir arbeiten direkt mit den Verbänden und Ligen, die es nutzen.",
        "facts": [["2009", "gegründet"], ["Brüssel", "Belgien"]],
    },
    "contact": {
        "label": "Kontakt",
        "h": "Erzählen Sie uns von Ihrer Liga",
        "lead": "Eine Frage, eine Vorführung, ein Angebot: Schreiben Sie uns, wir antworten persönlich.",
        "name": "Ihr Name",
        "organisation": "Verband, Liga oder Verein",
        "email": "Ihre E-Mail-Adresse",
        "message": "Ihre Nachricht",
        "consent": "Ich bin einverstanden, dass meine Nachricht zur Beantwortung verwendet wird, wie in der {privacy} beschrieben.",
        "privacy_link": "Datenschutzerklärung",
        "send": "Senden",
        "sending": "Wird gesendet…",
        "sent": "Vielen Dank. Ihre Nachricht wurde gesendet; wir antworten Ihnen bald.",
        "invalid": "Bitte prüfen Sie die rot markierten Felder und versuchen Sie es erneut.",
        "failed": "Ihre Nachricht konnte nicht gesendet werden. Bitte schreiben Sie uns direkt an {email}.",
        "no_script": "Dieses Formular benötigt JavaScript. Sie können uns auch direkt an {email} schreiben.",
    },
    "footer": {"privacy": "Datenschutz", "vat": "USt-IdNr."},
    "privacy": {
        "title": "Datenschutzerklärung",
        "updated": "Zuletzt aktualisiert: 15. Dezember 2026",
        "sections": [
            ["Wer wir sind",
             "Verantwortlich für die hier beschriebenen personenbezogenen Daten ist Technology Artisans "
             "SRL, {address}, USt-IdNr. {vat}. Sie erreichen uns unter {to}."],
            ["Was wir erheben",
             "Zweierlei. Erstens jeder Besuch: Wenn Sie eine Seite öffnen, teilt sie Diamond Core, unserem eigenen System, mit, welche Seite es ist, von welcher Seite Sie kamen, die Sprache Ihres Browsers und die Größe Ihres Bildschirms. Der Eingang von Diamond Core zeichnet das mit Ihrer Internetadresse auf, mit dem Land und dem Netz, zu dem sie gehört, und mit dem, was Ihr Browser über sich sagt (zum Beispiel Chrome auf einem Handy). Zweitens, nur wenn Sie uns schreiben: was Sie in das Kontaktformular eingeben — Ihren Namen, Ihre Organisation, Ihre E-Mail-Adresse und Ihre Nachricht. Diese Website setzt keine Cookies."],
            ["Wozu",
             "Um die Besuche zu zählen und zu sehen, woher sie kommen, und um Ihre Nachricht zu beantworten. Rechtsgrundlage ist unser berechtigtes Interesse daran, zu wissen, wie unsere Website genutzt wird, und Ihnen zu antworten, sowie Ihre eigene Anfrage, wenn Sie uns schreiben (Art. 6 Abs. 1 lit. b und f DSGVO)."],
            ["Wer sie verarbeitet",
             "Die Seiten werden von one.com (Dänemark) ausgeliefert. Wenn Sie auf Senden klicken, geht "
             "Ihre Nachricht an Diamond Core, unser eigenes System, gehostet bei Hetzner (Deutschland). "
             "Diamond Core versendet sie als E-Mail über Brevo (Frankreich); Cloudflare leitet sie an "
             "unser Postfach bei Google (Gmail) weiter. Vor dem Senden prüft Cloudflares „Sind Sie ein Mensch?“-Kontrolle (Turnstile) Ihren Browser, um Roboter abzuhalten. Cloudflare und Google können sie außerhalb der "
             "Europäischen Union verarbeiten, unter den Garantien, die sie dafür veröffentlichen."],
            ["Wie lange",
             "Die Aufzeichnung jedes Besuchs wird 90 Tage aufbewahrt und dann gelöscht. Diamond Core bewahrt von jeder Nachricht 90 Tage lang eine Kopie auf, damit keine Nachricht verloren geht, wenn eine E-Mail scheitert, und löscht sie danach. Die E-Mail bleibt in unserem Postfach, solange das Gespräch sie braucht, und wird auf Ihren Wunsch gelöscht."],
            ["Ihre Rechte",
             "Sie können Auskunft, Berichtigung oder Löschung Ihrer Daten verlangen oder ihrer "
             "Verwendung widersprechen, indem Sie an {to} schreiben. Sie können sich auch bei der "
             "belgischen Datenschutzbehörde beschweren: {dpa}."],
        ],
    },
}

TEXT["it"] = {
    "meta": {
        "title": "Technology Artisans SRL — l’azienda dietro Diamond Core",
        "description": "Technology Artisans SRL, Bruxelles, sviluppa e gestisce Diamond Core: gestione "
                       "di campionati per federazioni di baseball e softball.",
        "lang_name": "Italiano",
    },
    "nav": {"product": "Diamond Core", "about": "Chi siamo", "contact": "Contatti",
            "languages": "Lingua"},
    "hero": {
        "kicker": "L’azienda dietro Diamond Core · Baseball\u00a0e\u00a0softball",
        "h1": "Tutta la stagione.<br>In un unico posto.",
        "sub": "Gestione dei campionati di baseball e softball. Calendari, roster, punteggio in diretta, classifiche e statistiche in un solo sistema, "
               "condiviso da federazione, società e pubblico.",
        "cta_dc": "Scopri Diamond Core",
        "cta_contact": "Parla con noi",
        "shot_alt": "La pagina iniziale di Diamond Core: le partite del giorno, le sezioni principali e le competizioni in corso",
    },
    "why": {
        "label": "Perché Diamond Core",
        "h": "Gestire un campionato non dovrebbe dipendere da carta e fogli di calcolo",
        "lead": "Molte federazioni gestiscono ancora la stagione tra referti cartacei, allegati via e-mail "
                "e una classifica tenuta sul portatile di qualcuno. Funziona finché non smette di "
                "funzionare: un referto perso, uno spareggio contestato, un fine settimana di risultati che "
                "nessuno trova. Diamond Core sostituisce questo mosaico con un unico sistema che fa i conti "
                "al posto vostro e mostra il risultato a tutti.",
        "today": "Oggi",
        "with_dc": "Con Diamond Core",
        "problems": [
            ["I risultati restano al campo",
             "I referti si compilano a mano, si archiviano e raramente vengono trascritti. Le statistiche della stagione dipendono dal tempo che qualcuno ha avuto.",
             "Il referto è il dato. Mentre il classificatore registra ogni azione, tabellino, classifica e statistiche di ogni giocatore si aggiornano da soli."],
            ["La classifica diventa una discussione",
             "Ogni società calcola lo spareggio a modo suo, e le promozioni si contano a mano la domenica sera.",
             "Le regole della competizione si impostano una volta sola: punti, criteri di spareggio, chi si qualifica. Ogni classifica è calcolata dalle partite e ogni spareggio è spiegato sulla pagina stessa."],
            ["Il campionato non si vede",
             "Niente risultati in diretta, niente pagine dei giocatori, nulla che un genitore, un giornalista o uno sponsor possa consultare.",
             "Ogni competizione ha il suo sito pubblico in nove lingue: calendario, risultati in diretta, tabellini, pagine dei giocatori e ranking, pronto per famiglie, stampa e sponsor."],
            ["Al campo non c’è internet",
             "Senza segnale niente punteggio digitale: si torna alla carta e si ricopia tutto dopo.",
             "Il portatile del classificatore continua a funzionare senza connessione e invia la partita quando il segnale ritorna. Nulla da ricopiare."],
        ],
    },
    "who": {
        "h": "Un solo sistema, per tutti",
        "items": [
            ["Segreteria federale", "Competizioni, società, giocatori, ufficiali di gara e documenti ufficiali."],
            ["Classificatori", "Un referto digitale pensato per la pressione di una partita dal vivo."],
            ["Allenatori", "Line-up, analisi degli avversari e risposte alle domande che si pongono davvero."],
            ["Giocatori e famiglie", "Una pagina personale con ogni partita e ogni statistica."],
            ["Stampa, sponsor, emittenti", "Risultati in diretta e grafiche per lo streaming."],
        ],
    },
    "nums": {
        "h": "Già in campo",
        "items": ["partite registrate",
                  "paesi in cui si gioca",
                  "lingue",
                  "discipline di baseball e softball"],
        "note": "Dati in diretta da Diamond Core.",
    },
    "about": {
        "label": "Chi siamo",
        "h": "Technology Artisans SRL",
        "p1": "Siamo un’azienda di software di Bruxelles, fondata nel 2009. Il nostro nome riunisce ciò "
              "che ci sta a cuore: la tecnologia e il mestiere di farla bene, a mano.",
        "p2": "Diamond Core, la nostra piattaforma per le federazioni di baseball e softball, è opera nostra dall’inizio alla fine. Lo progettiamo, lo costruiamo e lo "
              "gestiamo, e lavoriamo direttamente con le federazioni e le leghe che lo usano.",
        "facts": [["2009", "fondazione"], ["Bruxelles", "Belgio"]],
    },
    "contact": {
        "label": "Contatti",
        "h": "Raccontateci il vostro campionato",
        "lead": "Una domanda, una dimostrazione, un preventivo: scriveteci e vi risponderemo personalmente.",
        "name": "Il vostro nome",
        "organisation": "Federazione, lega o società",
        "email": "Il vostro indirizzo e-mail",
        "message": "Il vostro messaggio",
        "consent": "Accetto che il mio messaggio sia usato per rispondermi, come descritto nell’{privacy}.",
        "privacy_link": "informativa sulla privacy",
        "send": "Invia",
        "sending": "Invio in corso…",
        "sent": "Grazie. Il vostro messaggio è stato inviato; vi risponderemo presto.",
        "invalid": "Controllate i campi segnati in rosso e riprovate.",
        "failed": "Non è stato possibile inviare il messaggio. Scriveteci direttamente a {email}.",
        "no_script": "Questo modulo richiede JavaScript. Potete anche scriverci direttamente a {email}.",
    },
    "footer": {"privacy": "Privacy", "vat": "Partita IVA"},
    "privacy": {
        "title": "Informativa sulla privacy",
        "updated": "Ultimo aggiornamento: 15 dicembre 2026",
        "sections": [
            ["Chi siamo",
             "Technology Artisans SRL, {address}, partita IVA {vat}, è titolare dei dati personali "
             "descritti qui. Potete scriverci a {to}."],
            ["Cosa raccogliamo",
             "Due cose. Prima, ogni visita: quando aprite una pagina, questa comunica a Diamond Core, il nostro sistema, quale pagina è, la pagina da cui arrivate, la lingua del browser e la dimensione dello schermo. L’ingresso di Diamond Core lo registra con il vostro indirizzo internet, il paese e la rete a cui appartiene, e ciò che il browser dichiara di essere (per esempio Chrome su un telefono). Poi, solo se ci scrivete: ciò che scrivete nel modulo di contatto — nome, organizzazione, indirizzo e-mail e messaggio. Questo sito non usa cookie."],
            ["Perché",
             "Per contare le visite e sapere da dove arrivano, e per rispondere al vostro messaggio. La base giuridica è il nostro legittimo interesse a sapere come viene usato il sito e a rispondervi, e la vostra richiesta quando ci scrivete (articolo 6, paragrafo 1, lettere b) e f), del GDPR)."],
            ["Chi li tratta",
             "Le pagine sono servite da one.com (Danimarca). Quando premete Invia, il messaggio arriva a "
             "Diamond Core, il nostro sistema, ospitato da Hetzner (Germania). Diamond Core lo invia come "
             "e-mail tramite Brevo (Francia); Cloudflare lo inoltra alla nostra casella presso Google "
             "(Gmail). Prima dell’invio, il controllo «sei una persona?» di Cloudflare (Turnstile) esamina il browser per fermare i robot. Cloudflare e Google possono trattarlo fuori dall’Unione europea, con le garanzie "
             "che pubblicano a questo scopo."],
            ["Per quanto tempo",
             "La registrazione di ogni visita è conservata 90 giorni e poi cancellata. Diamond Core conserva una copia di ogni messaggio per 90 giorni, perché nessun messaggio vada perso se un’e-mail non parte, e poi la cancella. L’e-mail resta nella nostra casella finché la conversazione ne ha bisogno, e viene cancellata su vostra richiesta."],
            ["I vostri diritti",
             "Potete chiedere di vedere, correggere o cancellare i vostri dati, od opporvi al loro uso, "
             "scrivendo a {to}. Potete anche presentare reclamo all’Autorità belga per la protezione dei "
             "dati: {dpa}."],
        ],
    },
}

DPA_URL = "https://www.dataprotectionauthority.be"
