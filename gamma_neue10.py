# -*- coding: utf-8 -*-
import urllib.request, json, time, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

API_KEY = "sk-gamma-amT6tquIMudy2yMNwtaOArpASApWiHzL6ufihfE"
URL = "https://public-api.gamma.app/v1.0/generations"

texts = [
    ("Post 1 — Gluten und Reizdarm",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Gluten ist nicht dein Feind — aber fuer viele Reizdarm-Patienten ein heimlicher Trigger. Der Unterschied den du kennen musst.
Slide 2 INFO: Zöliakie vs Glutensensitivitaet vs Reizdarm. Zöliakie: Autoimmunreaktion auf Gluten — blutest im Darm. Glutensensitivitaet: Kein Antikörper-Nachweis aber trotzdem Beschwerden. Reizdarm: Oft reagiert der Darm auf Fructane in Weizen — nicht auf Gluten selbst. Das macht den Unterschied fuer deine Ernaehrung.
Slide 3 INFO: Warum Weizen Reizdarm triggert. Weizen enthaelt Fructane — eine FODMAP-Gruppe. Fructane gaeren im Dickdarm. Produzieren Gas Blahungen Druck. Das ist kein Glutenproblem — das ist ein FODMAP-Problem. Deshalb vertragen viele Sauerteig-Brot besser: die Fermentation baut Fructane ab.
Slide 4 CTA GROSS: Weisst du ob Gluten oder FODMAPs dein Trigger sind? Das macht einen riesigen Unterschied fuer deine Ernaehrung. Finde es kostenlos heraus. vivodarm.de — Link in Bio. 2 Minuten.
Slide 5 INFO: So testest du Gluten vs FODMAPs. 4 Wochen Low-FODMAP-Diaet — kein Weizen Zwiebeln Knoblauch. Wenn Symptome besser: FODMAPs sind dein Problem. Dann einzeln wiedereinf??hren: Sauerteigbrot testen. Wenn vertraeglich: Gluten ist nicht schuld — Fructane schon.
Slide 6 INFO: Was du trotzdem essen kannst. Sauerteigbrot aus Weizen oft vertraeglich. Dinkelprodukte in kleinen Mengen. Glutenfreie Alternativen: Reis Mais Haferflocken glutenfrei. Wichtig: glutenfrei bedeutet nicht automatisch FODMAP-arm. Lies Zutaten genau.
Slide 7: Reizdarm braucht praezises Wissen — nicht blinde Vermeidung. vivoDarm gibt dir die Antworten. vivodarm.de"""),

    ("Post 2 — Morgenroutine fuer Reizdarm",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Die ersten 30 Minuten nach dem Aufwachen entscheiden wie dein Darm den ganzen Tag funktioniert. Die meisten machen alles falsch.
Slide 2 INFO: Was die meisten morgens tun — und warum es schadet. Sofort aufs Handy schauen — Cortisol-Schub der den Darm reizt. Kaffee auf nuechternen Magen — reizt Magenschleimhaut direkt. Hetzen und kein Fruehstueck — Darm bekommt kein Signal fuer geordnete Verdauung. Sofortiger Stress — Kampf-oder-Flucht hemmt Verdauungsenzyme.
Slide 3 INFO: Warum Morgen-Cortisol Reizdarm beeinflusst. Der Cortisolspiegel ist morgens von Natur aus am hoechsten — Cortisol Awakening Response. Bei Reizdarm reagiert der Darm staerker auf Cortisol. Das erklaert morgendliche Kraempfe und Durchfall. Wer diesen Peak mit weiterem Stress verstaerkt verstaerkt auch die Darmsymptome.
Slide 4 CTA GROSS: Starte deinen Tag darmfreundlich. vivoDarm zeigt dir die optimale Morgenroutine fuer deinen Reizdarm-Typ — kostenlos. vivodarm.de — Link in Bio.
Slide 5 INFO: Die darmfreundliche Morgenroutine. 1. Erst 10 Minuten ohne Handy aufwachen. 2. Ein grosses Glas warmes Wasser — aktiviert sanft die Verdauung. 3. 5 Minuten tiefe Bauchatmung — senkt Cortisol. 4. Kaffee erst nach dem Fruehstueck. 5. Fruehstueck in Ruhe ohne Bildschirm. 6. Kurzer Spaziergang danach — foerdert Darmmotilitaet.
Slide 6 INFO: Welches Fruehstueck fuer Reizdarm. IBS-D: Haferflockenbrei glutenfrei mit Banane. IBS-C: Leinsamen im Joghurt laktosefrei mit Kiwi. IBS-M: Eier mit Spinat und Reis. Generell: Kein Hochzucker-Fruehstueck. Kein Fruehstueck mit hohen FODMAPs. Langsam essen und kauen.
Slide 7: Reizdarm managen beginnt beim Aufwachen. vivoDarm begleitet dich durch den ganzen Tag. vivodarm.de"""),

    ("Post 3 — Dein Stuhlgang sagt alles",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Dein Stuhlgang ist das ehrlichste Feedback deines Darms. Lernst du ihn zu lesen weisst du was in deinem Koerper los ist.
Slide 2 INFO: Die Bristol Stuhlformen-Skala. Typ 1-2: Hartes Einzelstueck oder klumpig — Verstopfung. Mangel an Wasser und Ballaststoffen. Typ 3-4: Ideal — wurstartig weich und geformt. Typ 5: Weich mit klaren Kanten — leicht abfuehrend. Typ 6-7: Fluessig oder wasserig — Durchfall. Darmsystem zu schnell oder entzuendet. Wo bist du taeglich?
Slide 3 INFO: Was die Farbe veraet. Braun: Normal — Gallenpigment. Hellgelb: Zu schnelle Darmpassage oder Fettmalabsorption. Gruen: Schnelle Passage oder viele Gruenkohl Spinat. Schwarz: Vorsicht — Blutung im oberen Verdauungstrakt oder Eisenpraeparate. Rot: Blut im Stuhl — immer zum Arzt. Weiss/grau: Gallenprobleme.
Slide 4 CTA GROSS: Dein Stuhlgang zeigt deinen Reizdarm-Typ. Finde heraus welcher Typ du bist und was das bedeutet. Kostenlos auf vivodarm.de — Link in Bio. 2 Minuten.
Slide 5 INFO: Was die Haeufigkeit veraet. Weniger als 3x pro Woche: Verstopfung IBS-C. Mehr als 3x pro Tag: Durchfall-dominiert IBS-D. Beides wechselnd: IBS-M. Optimal: 1-2x taeglich Typ 3-4. Foerdernde Faktoren: Wasser Ballaststoffe Bewegung und Stressreduktion.
Slide 6 INFO: Alarmsignale — wann zum Arzt. Blut im Stuhl — immer. Plotzlicher Gewichtsverlust. Nächtliche Durchfälle die aus dem Schlaf wecken. Schwarzer teeriger Stuhl. Starke Schmerzen die nicht nachlassen. Reizdarm schmerzt — aber diese Signale gehen ueber Reizdarm hinaus.
Slide 7: Deinen Koerper verstehen ist der erste Schritt. vivoDarm gibt dir das Wissen dafuer. vivodarm.de"""),

    ("Post 4 — Reizdarm und Alkohol",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Ein Bier am Abend. Und am naechsten Morgen ist der Bauch ein Chaos. Alkohol und Reizdarm — was wirklich passiert.
Slide 2 INFO: Wie Alkohol den Darm angreift. Alkohol reizt die Darmschleimhaut direkt. Er beschleunigt die Darmpassage — Durchfall am naechsten Tag. Er toetet Darmbakterien — schaedigt das Mikrobiom. Er erhoht Darmpermeabilitaet — foerdert Leaky Gut. Er stoert den Schlaf — und schlechter Schlaf verschlimmert Reizdarm. Kein Wunder dass der Bauch am naechsten Tag rebelliert.
Slide 3 INFO: Nicht alle Alkoholarten sind gleich schlimm. Am schlimmsten: Bier — enthaelt Gluten und Hefe hohe FODMAPs. Rotwein — enthaelt Histamin und Tannine. Suessweine und Cocktails — viel Zucker und Sirup. Besser vertraeglich: Vodka pur — keine Zusatzstoffe. Trockenerer Weisswein in kleinen Mengen. Gin pur. Aber: Es gibt kein Alkohol das bei Reizdarm unbedenklich ist.
Slide 4 CTA GROSS: Weisst du wie dein Reizdarm-Typ auf Alkohol reagiert? IBS-D und IBS-C reagieren sehr unterschiedlich. Finde deinen Typ kostenlos heraus. vivodarm.de — Link in Bio.
Slide 5 INFO: Schadensbegrenzung wenn du trinkst. Immer Wasser dazu — mindestens 1 Glas pro alkoholisches Getraenk. Nie auf nuechternen Magen. Probiotika am naechsten Morgen — Darmflora unterstuetzen. Magnesium abends — beruhigt Darmmuskulatur. Aktivkohle — kann Gifte binden einige schworen darauf.
Slide 6 INFO: Alkohol-Muster die Reizdarm-Patienten beachten sollten. Menge ist entscheidender als Art. 1 Glas kann vertraeglich sein — 3 Glaeser fast nie. Der naechste Tag ist oft schlimmer als der Abend selbst. Regelmassiger Alkohol verschlimmert Reizdarm dauerhaft auch ohne sichtbare Symptome.
Slide 7: Reizdarm bedeutet nicht immer vollstaendiger Verzicht. Aber bewusstes Trinken. vivoDarm erklaert dir was fuer deinen Typ gilt. vivodarm.de"""),

    ("Post 5 — Blähbauch entschluesselt",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Abends siehst du aus als waerst du schwanger. Morgens ist alles normal. Was mit deinem Bauch wirklich passiert — und wie du es stoppst.
Slide 2 INFO: Warum Blähbauch abends schlimmer ist. Ueber den Tag sammelt sich Gas im Darm an. Darmbakterien fermentieren Kohlenhydrate — produzieren CO2 und Wasserstoff. Der Darm dehnt sich aus. Reizdarm-Patienten haben eine erhoehte viszerale Hypersensitivitaet — der Bauch reagiert staerker auf Dehnung. Abends nach Mahlzeiten ist der Effekt am groessten.
Slide 3 INFO: Die 5 Hauptursachen von Blähbauch. 1. FODMAP-reiche Lebensmittel — gaeren im Dickdarm. 2. Zu schnelles Essen — Luft schlucken. 3. Kohlensaeurehaltige Getraenke. 4. Zuckerersatzstoffe Sorbit Mannit. 5. Darmflora-Dysbiose — zu viel gaerende Bakterien. Nicht immer ist es Ernaehrung: manchmal ist es Stress der die Darmbewegung stoert.
Slide 4 CTA GROSS: Finde heraus was deinen Blähbauch wirklich ausloest. vivoDarm Selbstcheck kostenlos. vivodarm.de — Link in Bio. 2 Minuten.
Slide 5 INFO: Sofort-Tipps gegen Blähbauch. Pfefferminztee — entspannt Darmmuskulatur sofort. Bauch-Massage im Uhrzeigersinn — bewegt Gas weiter. Kniee zur Brust — entlastet den Darm. Spaziergang 10-15 Minuten — foerdert Darmmotilitaet. Waerme auf den Bauch — entspannt die Darmwand.
Slide 6 INFO: Langfristige Strategien. Low-FODMAP-Diaet identifiziert deine Trigger-Lebensmittel. Langsam essen und gut kauen — weniger Luftschlucken. Kein Strohhalm keine Kaugummis. Probiotika koennen helfen — Stamm-abhaengig. Bewegung taeglich — haelt Darmmotilitaet in Gang. Stress reduzieren — Darm-Hirn-Achse beeinflusst Gasproduktion direkt.
Slide 7: Blähbauch ist behandelbar. Nicht mit Verzicht — mit Wissen. vivoDarm zeigt dir den Weg. vivodarm.de"""),

    ("Post 6 — Reizdarm im Urlaub",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Du freust dich auf Urlaub — und dein Darm macht Chaos. Reisen mit Reizdarm muss nicht so sein. Hier ist wie.
Slide 2 INFO: Warum Reizdarm im Urlaub eskaliert. Anderes Essen — unbekannte Zutaten unbekannte Oele. Veraenderter Schlafrhythmus — stoert Darmflora-Takt. Reise-Stress Fluege Zeitverschiebung. Kein gewohntes Wasser — Darmbakterien reagieren auf Mineralzusammensetzung. Sitzen auf langen Fluegen — hemmt Darmmotilitaet. Das Nervensystem ist aus dem Takt.
Slide 3 INFO: Vorbereitung ist alles. 2 Wochen vorher: Darmflora staerken mit Probiotika. Symptom-Tagebuch fuehren — wissen welche Lebensmittel sicher sind. Notfall-Packung packen: Pfefferminzkapseln Waeremflasche klein Reisetabletten. Reiseziel recherchieren: gibt es glutenfreie oder FODMAP-arme Optionen? Medikamente mit Arzt besprechen.
Slide 4 CTA GROSS: Reise ohne Darm-Chaos. vivoDarm hat einen Reise-Guide fuer Reizdarm-Patienten — kostenlos. vivodarm.de — Link in Bio.
Slide 5 INFO: Im Urlaub — konkrete Tipps. Restaurant: Einfache gegrillte Gerichte bestellen. Kein fremdes Frittieroel — oft Mischoel mit Soja. Wasser: Stilles Wasser Flasche kaufen. Smoothies und Safte vorsichtig — viel Fructose. Strand und Pool: Sonnenschutz Magnesium-reich kann Verdauung foerdern. Bewegung beibehalten — auch kurze Spaziergaenge.
Slide 6 INFO: Wenn der Darm trotzdem rebelliert. Reisedurchfall: Aktivkohle und viel Wasser. Verstopfung auf Reisen: Kiwiextrakt oder Magnesiumcitrat erhoehen. Blähbauch: Pfefferminzoel-Kapseln sofort. Schmerzen: Waerme Atemtechnik Spaziergang. Arzt aufsuchen wenn: Blut im Stuhl Fieber starke Schmerzen.
Slide 7: Reizdarm muss dich nicht zuhause halten. Mit dem richtigen Wissen kannst du reisen. vivoDarm begleitet dich. vivodarm.de"""),

    ("Post 7 — Fermentierte Lebensmittel",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Alle sagen fermentierte Lebensmittel sind gesund. Fuer Reizdarm-Patienten koennen sie eine Katastrophe sein. Die Wahrheit.
Slide 2 INFO: Was fermentierte Lebensmittel mit dem Darm machen. Sie enthalten lebende Bakterien — Probiotika. Sie koennen Darmflora bereichern und Diversitaet erhoehen. ABER: Fermentierung produziert Histamin — problematisch bei Histaminintoleranz. Manche Produkte sind hoch-FODMAP — Joghurt mit Laktose Kefir mit viel Laktose. Sauerkraut kann Blahungen verschlimmern wenn zu viel auf einmal.
Slide 3 INFO: Was fuer wen passt. IBS-D: Vorsicht mit Kefir und Joghurt — koennen Durchfall foerdern. IBS-C: Kleines Joghurt laktosefrei kann helfen. Histaminintoleranz: Kein Sauerkraut Kimchi Kefir. Leaky Gut: Knochenbruehe und Kombucha in kleinen Mengen oft gut vertraeglich. Faustregel: Klein anfangen und Reaktion beobachten.
Slide 4 CTA GROSS: Welche fermentierten Lebensmittel passen zu DEINEM Reizdarm-Typ? Das haengt stark vom Typ ab. Finde deinen Typ kostenlos heraus. vivodarm.de — Link in Bio.
Slide 5 INFO: Die sichersten fermentierten Optionen bei Reizdarm. Laktosefreier Joghurt — Probiotika ohne Laktose-Problem. Tempeh — fermentierte Sojabohnen oft gut vertraeglich. Miso in kleinen Mengen — fermentiert und salzig. Sauerteigbrot — Fermentierung baut Fructane ab. Wassermaefir — wenig Histamin und kein Laktose.
Slide 6 INFO: So fuehrst du sie richtig ein. Nie mehr als eine neue fermentierte Quelle gleichzeitig. Klein anfangen: 1 Esslöffel Joghurt zum Test. Zwei Wochen warten vor naechstem Test. Symptom-Tagebuch fuehren — Reaktion dokumentieren. Wenn Symptome schlimmer werden sofort stoppen und 2 Wochen Pause.
Slide 7: Fermentierte Lebensmittel koennen heilen — oder schaden. vivoDarm zeigt dir was fuer dich gilt. vivodarm.de"""),

    ("Post 8 — Das Symptom-Tagebuch",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Du weisst nicht was deinen Reizdarm ausloest. Das liegt daran dass du keine Muster siehst. Ein Symptom-Tagebuch aendert alles — in 2 Wochen.
Slide 2 INFO: Warum Reizdarm-Trigger so schwer zu finden sind. Reaktionen treten oft 12-48 Stunden nach dem Ausloser auf. Mehrere Faktoren zusammen — Essen plus Stress plus Schlaf. Du erinnerst dich nicht genau was du gegessen hast. Du verbindest Stress nicht mit Darmreaktionen. Ohne Dokumentation ist Mustererkennung unmoeglich.
Slide 3 INFO: Was du taeglich festhalten solltest. Ernaehrung: Was und wann du gegessen hast. Stuhlgang: Haeufigkeit und Typ Bristol-Skala. Symptome: Blahungen Schmerzen Durchfall Verstopfung — Staerke 1-10. Stress: Wie war dein Tag emotional — Skala 1-10. Schlaf: Wie viele Stunden wie tief. Bewegung: Ja oder nein. Hormone bei Frauen: Zyklusphase.
Slide 4 CTA GROSS: Starte dein Symptom-Tagebuch heute. vivoDarm hat eine Vorlage fuer dich — kostenlos. vivodarm.de — Link in Bio. Einfach herunterladen und loslegen.
Slide 5 INFO: Muster die du nach 2 Wochen sehen wirst. Bestimmte Lebensmittel die immer vor Schueben auftauchen. Zusammenhang zwischen Stresstagen und Symptomen am naechsten Tag. Schlafqualitaet und Darmsymptome am Folgetag. Zyklische Muster bei Frauen. Diese Erkenntnisse sind Gold wert — kein Arzt kann sie dir geben.
Slide 6 INFO: Tools fuer dein Tagebuch. Einfachste Option: Notizbuch mit 3 Spalten. Apps: Cara Care oder GI Monitor speziell fuer Reizdarm. Wichtig: Konsequenz ist mehr wert als Perfektion. Auch 5 Eintraege pro Woche zeigen Muster. Nach 2-4 Wochen hast du eine Basis fuer deine Ernaehrungsanpassung.
Slide 7: Wissen ist Kontrolle. Kontrolle ist Freiheit. vivoDarm gibt dir die Struktur dafuer. vivodarm.de"""),

    ("Post 9 — Reizdarm und Angst",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: 60 Prozent der Reizdarm-Patienten haben auch Angststoerungen. Kein Zufall — das ist Biologie. Die Verbindung die alles erklaert.
Slide 2 INFO: Warum Reizdarm und Angst zusammen auftreten. Beide teilen dasselbe Nervensystem — die Darm-Hirn-Achse. Angst aktiviert Kampf-oder-Flucht — Darm reagiert sofort. Reizdarm-Schmerzen ausloesen Angst vor dem naechsten Schub. Der Teufelskreis: Angst verschlimmert Reizdarm — Reizdarm verstaerkt Angst. Beide stoeren den Vagusnerv — der Ruhenerv des Koerpers.
Slide 3 INFO: Was zuerst da war — Henne oder Ei? Studien zeigen: oft entsteht Reizdarm nach einem belastenden Lebensereignis. Trauma veraendert die Darm-Hirn-Achse dauerhaft. Aber: Reizdarm kann auch Angst ausloesen — nicht umgekehrt. Bei vielen ist beides gleichzeitig da. Das macht Behandlung komplex — und reine Ernaehrungstherapie oft unzureichend.
Slide 4 CTA GROSS: Reizdarm ist nicht nur ein Darm-Problem. vivoDarm erklaert dir den Zusammenhang mit deinem Nervensystem — und was du tun kannst. Kostenlos. vivodarm.de — Link in Bio.
Slide 5 INFO: Was wirklich hilft — bei beiden. Tiefe Bauchatmung 10 Minuten taeglich — aktiviert Vagusnerv senkt Cortisol. Progressive Muskelentspannung — loest Koerperspannung. Kognitive Verhaltenstherapie — bei Reizdarm wissenschaftlich belegt. Gut-directed Hypnotherapy — eine der wirksamsten Reizdarm-Behandlungen. Regelmassiger Schlaf — reguliert Darm und Nervensystem gleichzeitig.
Slide 6 INFO: Was du nicht tun solltest. Angst und Darm-Symptome als getrennte Probleme behandeln. Nur auf Ernaehrung fokussieren und Psyche ignorieren. Angst mit Alkohol betaeuben — verschlimmert Reizdarm. Soziale Situationen wegen Reizdarm meiden — verstaerkt die Angst langfristig. Beide muessen behandelt werden — gemeinsam.
Slide 7: Du bist nicht eingebildet. Du hast ein sensibles Nervensystem. vivoDarm versteht das. vivodarm.de"""),

    ("Post 10 — Reizdarm und schlechte Haut",
     """Social Media Carousel vivoDarm. Schwarzer Text #000000.
Slide 1 HOOK: Deine Haut ist ein Spiegel deines Darms. Akne Ekzem und Rosacea koennen im Darm beginnen. Die Darm-Haut-Achse erklaert es.
Slide 2 INFO: Die Darm-Haut-Achse. Darm und Haut sind beide Barriere-Organe — und eng verbunden. 70 Prozent des Immunsystems sitzt im Darm. Eine gestoerte Darmflora fuehrt zu systemischer Entzuendung. Diese Entzuendung zeigt sich in der Haut. Leaky Gut lasst Endotoxine ins Blut — direkter Trigger fuer Hautentzuendung.
Slide 3 INFO: Welche Hautprobleme mit dem Darm zusammenhaengen. Akne: Studien zeigen Zusammenhang mit Darmflora-Dysbiose. Ekzem: Leaky Gut und Nahrungsmittelunvertraeglichkeiten sind haeufige Trigger. Rosacea: Stark assoziiert mit SIBO — bakterielle Ueberwucherung im Duenndarm. Psoriasis: Chronische Entzuendung — Darmflora spielt eine Rolle. Schlechter Teint und dunkle Ringe: Schlecht absorbierte Naehrstoffe durch geschaedigte Darmschleimhaut.
Slide 4 CTA GROSS: Klaert deine Haut sich wenn du deinen Darm heilst? Sehr wahrscheinlich ja. Finde heraus wie dein Darm-Zustand ist — kostenlos. vivodarm.de — Link in Bio.
Slide 5 INFO: Was Haut und Darm gleichzeitig heilt. Omega-3-Fettsaeuren — entzuendungshemmend fuer Darm und Haut. Zink — Darmschleimhaut und Wundheilung der Haut. Vitamin D — reguliert Immunsystem und Darmbarriere. Probiotika — Lactobacillus rhamnosus reduziert Ekzem nachgewiesen. Low-FODMAP-Diaet — weniger Entzuendung weniger Hautsymptome.
Slide 6 INFO: Was du meiden solltest. Zucker — foerdert Entzuendung in Darm und Haut gleichzeitig. Milchprodukte — bei vielen Reizdarm-Patienten Trigger fuer Haut und Darm. Hochverarbeitete Lebensmittel — schaedigen Darmflora und foerdern Entzuendung. Alkohol — reizt Darmschleimhaut und trocknet Haut aus.
Slide 7: Gesunder Darm. Schoene Haut. Das eine folgt oft dem anderen. vivoDarm zeigt dir wie. vivodarm.de"""),
]

def submit(title, text):
    data = json.dumps({"inputText": text, "textMode": "generate", "format": "social", "themeId": "2x9q6o98da9zrvb"}, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(URL, data=data, headers={"X-API-KEY": API_KEY, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read()).get("generationId")

def get_url(gen_id):
    req = urllib.request.Request(f"{URL}/{gen_id}", headers={"X-API-KEY": API_KEY, "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read()).get("gammaUrl", "pending")

pending = []
for title, text in texts:
    success = False
    for attempt in range(3):
        try:
            gen_id = submit(title, text)
            pending.append((gen_id, title))
            print(f"OK: {title} -> {gen_id}")
            success = True
            time.sleep(12)
            break
        except Exception as e:
            print(f"  attempt {attempt+1} failed: {e}")
            time.sleep(20)
    if not success:
        print(f"SKIP: {title}")

print(f"\nWaiting 40s for generation...")
time.sleep(40)

print("\nResults:")
for gen_id, title in pending:
    try:
        url = get_url(gen_id)
        print(f"  {title} -> {url}")
    except Exception as e:
        print(f"  {title}: ERROR {e}")
