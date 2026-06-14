# -*- coding: utf-8 -*-
import urllib.request
import json
import time
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

API_KEY = "sk-gamma-amT6tquIMudy2yMNwtaOArpASApWiHzL6ufihfE"
URL = "https://public-api.gamma.app/v1.0/generations"

batches = [
    {
        "title": "Batch 1",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: 5 Lebensmittel die Reizdarm VERSCHLIMMERN — die meisten essen sie taeglich. Weizen. Zwiebeln und Knoblauch. Koffein. Zuckerersatzstoffe. Huelsenfrueche.
Slide 2 INFO: Warum diese Lebensmittel schaden. FODMAPs gaeren im Dickdarm. Das produziert Gas und Druck. Die Darmwand wird gereizt. Symptome: Blahungen, Krampfe, Durchfall. Du isst gesund — und wunderst dich warum du dich schlecht fuehlst.
Slide 3 CTA GROSS: Finde heraus welcher Reizdarm-Typ du bist. Kostenlos. 2 Minuten. Kein Account. vivodarm.de — Link in Bio.
Slide 4 INFO: 5 Lebensmittel die stattdessen HELFEN. Reis. Karotten. Bananen. Ingwer. Haferflocken glutenfrei. FODMAP-arm — beruhigen die Darmwand.
Slide 5: vivoDarm. Von Betroffenen fuer Betroffene. Guides die wirklich helfen. vivodarm.de"""
    },
    {
        "title": "Batch 2",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Du hast Reizdarm — aber weisst du WELCHEN Typ? Die Diagnose ist erst der Anfang.
Slide 2 INFO: Die 4 Reizdarm-Typen. IBS-D: Durchfall dominiert. IBS-C: Verstopfung dominiert. IBS-M: Beides wechselt. IBS-U: Unklassifiziert. Jeder Typ reagiert anders. Was einem hilft schadet dem anderen.
Slide 3 CTA GROSS: Welcher Typ bist du? Finde es kostenlos heraus. 2 Minuten Quiz. Personalisierter Starter-Guide. vivodarm.de — Link in Bio. Ueber 1200 haben es gemacht.
Slide 4 INFO: Warum der Typ so wichtig ist. IBS-D: Low FODMAP hilft sofort. IBS-C: Ballaststoffe und Bewegung. IBS-M: Nervensystem beruehigen. IBS-U: Symptom-Tagebuch fuehren. Allgemeine Tipps helfen nicht.
Slide 5: vivoDarm gibt dir das Wissen fuer DEINEN Typ. Nicht allgemein. Fuer dich. vivodarm.de"""
    },
    {
        "title": "Batch 3",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Dein Bauch hat ein eigenes Gehirn. 100 Millionen Nervenzellen. Das erklaert alles.
Slide 2 INFO: Die Darm-Hirn-Achse. Darm und Gehirn kommunizieren ueber den Vagusnerv. Stress oben — Chaos unten. Angst verschlimmert Reizdarm. Reizdarm verursacht Angst. Ein Teufelskreis.
Slide 3 CTA GROSS: Reizdarm ist nicht nur Ernaehrung. Es ist dein Nervensystem. vivoDarm erklaert den Zusammenhang — kostenlos. vivodarm.de — Link in Bio.
Slide 4 INFO: Was die Darm-Hirn-Achse beeinflusst. Chronischer Stress. Schlechter Schlaf. Soziale Isolation. Traumatische Erlebnisse. Das ist keine Einbildung — das ist Biologie.
Slide 5: Du kannst diese Verbindung positiv beeinflussen. vivoDarm zeigt wie. vivodarm.de"""
    },
    {
        "title": "Batch 4",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Leaky Gut — deine Darmwand hat Loecher. Was das bedeutet und was du tun kannst.
Slide 2 INFO: Was ist Leaky Gut? Die Darmschleimhaut ist normalerweise eine dichte Barriere. Bei Leaky Gut entstehen Luecken. Unverdaute Nahrung kommt ins Blut. Entzuendungen entstehen ueberall. Symptome: Reizdarm, Hautprobleme, Erschoepfung, Gehirnnebel.
Slide 3 CTA GROSS: Hast du Leaky Gut? Finde es heraus. vivoDarm Selbstcheck kostenlos. 2 Minuten. Kein Account. vivodarm.de — Link in Bio.
Slide 4 INFO: 5 Anzeichen fuer Leaky Gut. 1. Reizdarm trotz gesunder Ernaehrung. 2. Neue Unvertraeglichkeiten. 3. Chronische Erschoepfung. 4. Hautprobleme. 5. Gehirnnebel. Erkennst du dich?
Slide 5: Die Darmschleimhaut kann sich erholen. Mit dem richtigen Wissen. vivodarm.de"""
    },
    {
        "title": "Batch 5",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Dein Stresshormon zerstoert deinen Darm. Jeden Tag. Ohne dass du es merkst.
Slide 2 INFO: Cortisol und Reizdarm. Cortisol wird bei Stress ausgeschuettet. Veraendert die Darmflora sofort. Erhoht Darmdurchlaessigkeit. Verschlimmert Schmerzwahrnehmung. Chronischer Stress gleich chronische Reizdarm-Schuebe.
Slide 3 CTA GROSS: Verstehe warum Stress deinen Darm angreift. vivoDarm erklaert es — und was du konkret tun kannst. vivodarm.de — Link in Bio. Kostenlos.
Slide 4 INFO: 5 Wege Cortisol zu senken. 1. 10 Min Morgenspaziergang. 2. Bauchatmung 5 Min taeglich. 3. Kein Social Media vor dem Schlafen. 4. Magnesium abends. 5. Regelmaessige Mahlzeiten ohne Hetze.
Slide 5: Reizdarm managen bedeutet auch Stress managen. vivoDarm gibt dir beides. vivodarm.de"""
    },
    {
        "title": "Batch 6",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Der Vagusnerv ist der Schluessel zu deiner Darmgesundheit. Die meisten haben noch nie davon gehoert.
Slide 2 INFO: Was ist der Vagusnerv? Der laengste Nerv deines Koerpers. Verbindet Gehirn mit Herz Lunge und Darm. Kontrolliert Verdauung und Entzuendung. Bei Reizdarm oft unteraktiv. Folge: verlangsamte Verdauung, erhoehte Angst.
Slide 3 CTA GROSS: Dein Vagusnerv kann trainiert werden. vivoDarm zeigt dir wie — kostenlos. vivodarm.de — Link in Bio. Guide jetzt sichern.
Slide 4 INFO: 5 Vagusnerv-Uebungen. 1. Summen oder Singen. 2. Kaltes Wasser ins Gesicht. 3. Bauchatmung 4-7-8. 4. Gurgeln mit Wasser. 5. Lachen und sozialer Kontakt. Klingt simpel — hat wissenschaftliche Basis.
Slide 5: Der Vagusnerv ist trainierbar. vivoDarm Guide. vivodarm.de"""
    },
    {
        "title": "Batch 7",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: FODMAPs — das Wort das dein Leben mit Reizdarm veraendern kann. Einfach erklaert.
Slide 2 INFO: Was sind FODMAPs? Kurze Kohlenhydratketten die im Darm gaeren. Produzieren Gas — Blahungen Druck Schmerz. Bei Reizdarm eine Katastrophe. Hoch: Weizen Zwiebeln Aepfel Milch. Niedrig: Reis Karotten Erdbeeren Laktosefrei.
Slide 3 CTA GROSS: Welche FODMAPs sind DEIN Problem? Das haengt vom Typ ab. Finde deinen Reizdarm-Typ kostenlos. vivodarm.de — Link in Bio. 2 Minuten.
Slide 4 INFO: FODMAP-Gruppen. Oligosaccharide: Weizen Huelsenfrueche. Disaccharide: Laktose. Monosaccharide: Fructose. Polyole: Sorbit Mannit. Nicht jeder reagiert auf alle. Elimination zeigt deinen Trigger.
Slide 5: Die FODMAP-Diaet ist wissenschaftlich bewiesen. vivoDarm fuehrt dich durch den Prozess. vivodarm.de"""
    },
    {
        "title": "Batch 8",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Schlechter Schlaf macht deinen Reizdarm schlimmer. Guter Schlaf kann ihn heilen. Die Verbindung die niemand erklaert.
Slide 2 INFO: Schlaf und Darm. Im Schlaf regeneriert sich die Darmflora. Schlafdeprivation erhoht Cortisol — reizt den Darm. Schlechter Schlaf verstaerkt Schmerzwahrnehmung. Reizdarm-Schuebe am naechsten Tag? Frag dich wie du geschlafen hast.
Slide 3 CTA GROSS: Optimiere Schlaf und Darm gleichzeitig. vivoDarm Guide zeigt wie — kostenlos starten. vivodarm.de — Link in Bio.
Slide 4 INFO: 5 Schlaf-Tipps fuer bessere Darmgesundheit. 1. Gleiche Schlafenszeiten. 2. Kein schweres Essen 3h vor dem Schlafen. 3. Dunkel und kuehler Raum. 4. Magnesiumcitrat abends. 5. Kein Bildschirm 30 Min vorher.
Slide 5: Darmgesundheit beginnt nachts. vivoDarm erklaert wie. vivodarm.de"""
    },
    {
        "title": "Batch 9",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Du nimmst Probiotika aber nichts verbessert sich? Hier ist warum. Die Wahrheit ueber Probiotika bei Reizdarm.
Slide 2 INFO: Nicht alle Probiotika sind gleich. Tausende Bakterienstaemme. Nur wenige fuer Reizdarm getestet. Der falsche Stamm kann Symptome verschlimmern. Ohne Wissen ueber deinen Typ ist Probiotika-Kauf Glueckssache.
Slide 3 CTA GROSS: Welches Probiotikum passt zu deinem Typ? Das erfaehrst du auf vivodarm.de — Kostenlos. Kein Account. 2 Minuten. Link in Bio.
Slide 4 INFO: Richtige Staemme. Lactobacillus rhamnosus — IBS-D. Bifidobacterium longum — Bauchschmerzen. Saccharomyces boulardii — nach Antibiotika. Lactobacillus plantarum — allgemein.
Slide 5: Probiotika koennen helfen — mit dem richtigen Wissen. vivoDarm zeigt welche fuer DEINEN Typ passen. vivodarm.de"""
    },
    {
        "title": "Batch 10",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Histaminintoleranz oder Reizdarm? Viele verwechseln beides. Der Unterschied kann alles veraendern.
Slide 2 INFO: HIT vs Reizdarm. Reizdarm: Darmnerven reagieren uebermassig. HIT: Enzym DAO baut Histamin nicht ab. Kopfschmerzen nach Rotwein. Hautroete nach Kaese. Herzrasen nach Thunfisch. Beides kann gleichzeitig auftreten.
Slide 3 CTA GROSS: Weisst du was deine Symptome wirklich ausloest? vivoDarm hilft dir zu unterscheiden. vivodarm.de — Kostenlos starten. Link in Bio.
Slide 4 INFO: Hohe Histamin-Lebensmittel meiden. Rotwein und Bier. Gereifter Kaese. Thunfisch und Makrele. Salami. Essig und Sojasauce. Tomaten und Spinat. Frisch ist fast immer besser.
Slide 5: Die richtige Diagnose ist der erste Schritt. vivoDarm. vivodarm.de"""
    },
    {
        "title": "Batch 11",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Sport bei Reizdarm — das Richtige hilft. Das Falsche macht alles schlimmer. Was du wissen musst.
Slide 2 INFO: Warum sanfter Sport hilft. Foerdert Darmmotilitaet. Senkt Cortisol. Verbessert Darmflora-Diversitaet. Reguliert Nervensystem. ABER: Intensives Training erhoht Cortisol und loest Schuebe aus.
Slide 3 CTA GROSS: Welche Sportarten passen zu deinem Reizdarm-Typ? vivoDarm hat die Antwort. vivodarm.de — Kostenlos. Link in Bio. Jetzt.
Slide 4 INFO: Gut: Spazierengehen 30 Min. Yoga. Schwimmen. Leichtes Radfahren. Pilates. Schlecht: HIIT. Langes Laufen. Kraftsport nuechtern. Crossfit. Mehr als 60 Min intensiv riskiert Schuebe.
Slide 5: Bewegung als Medizin — aber mit dem richtigen Wissen. vivoDarm. vivodarm.de"""
    },
    {
        "title": "Batch 12",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Deine Darmflora bestimmt alles. Wie du dich fuehlst. Wie du schlaefst. Wie du denkst. So baust du sie auf.
Slide 2 INFO: Das Mikrobiom — dein verborgenes Organ. 38 Billionen Bakterien. Sie produzieren 70 Prozent deines Serotonins. Sie trainieren dein Immunsystem. Sie kommunizieren mit deinem Gehirn. Bei Reizdarm ist dieses Oekosystem gestort.
Slide 3 CTA GROSS: Baue deine Darmflora gezielt auf — fuer deinen Typ. Kostenloser Guide auf vivodarm.de — Link in Bio. Jetzt sichern.
Slide 4 INFO: 5 Wege die Darmflora zu staerken. 1. Ballaststoffe langsam erhoehen. 2. Fermentierte Lebensmittel wenn vertraeglich. 3. Zuckerreduktion. 4. Polyphenole — Beeren dunkle Schokolade. 5. Prebiotika fuer deinen Typ.
Slide 5: Eine starke Darmflora ist dein bester Schutz. vivoDarm zeigt wie du sie aufbaust. vivodarm.de"""
    },
    {
        "title": "Batch 13",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Magnesium — das Mineral das bei Reizdarm entscheidet. Warum die meisten die falsche Form nehmen.
Slide 2 INFO: Magnesium und Reizdarm. Entspannt die Darmmuskulatur. Reduziert Krampfe und Schmerzen. Foerdert gesunden Schlaf. Unterstuetzt das Nervensystem. ABER: Die falsche Form kann Durchfall verschlimmern oder nicht helfen.
Slide 3 CTA GROSS: Welche Magnesium-Form passt zu deinem Reizdarm-Typ? vivoDarm gibt dir die Antwort. vivodarm.de — Kostenlos. 2 Minuten. Link in Bio.
Slide 4 INFO: Die Magnesium-Formen. Citrat: leicht abfuehrend — gut bei IBS-C. Glycinat: beruhigend — gut fuer Schlaf und Nerven. Oxid: schlecht bioverfuegbar — oft unwirksam. Malat: gut bei Erschoepfung. 300-400mg abends.
Slide 5: Supplements koennen helfen — wenn du weisst welche. vivoDarm zeigt was fuer DEINEN Typ passt. vivodarm.de"""
    },
    {
        "title": "Batch 14",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Low FODMAP hat bei 75 Prozent der Reizdarm-Patienten geholfen. Warum weiss das noch nicht jeder?
Slide 2 INFO: Low FODMAP in 3 Phasen. Phase 1 Elimination 4-6 Wochen: Alle hohen FODMAPs streichen. Phase 2 Wiedereinfuehrung: Einzelne Gruppen testen. Phase 3 Personalisierung: Deine persoenliche Liste. Diese Diaet findet deine Trigger.
Slide 3 CTA GROSS: Starte Low FODMAP richtig. vivoDarm fuehrt dich durch alle Phasen. vivodarm.de — Guide kostenlos sichern. Link in Bio.
Slide 4 INFO: Low FODMAP Fruehstueck-Ideen. Glutenfreier Haferbrei mit Heidelbeeren. Eier mit Spinat. Reiswaffeln mit Erdnussbutter. Laktosefreier Joghurt mit Kiwi. Banane mit Mandelbutter.
Slide 5: Low FODMAP ist die wissenschaftlichste Reizdarm-Ernaehrung. vivoDarm macht sie zuganglich. vivodarm.de"""
    },
    {
        "title": "Batch 15",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Frauen haben doppelt so haufig Reizdarm wie Maenner. Der Grund ist Biologie — nicht Einbildung.
Slide 2 INFO: Warum Hormone Reizdarm beeinflussen. Oestrogen und Progesteron beeinflussen Darmmotilitaet. Vor der Periode: Durchfall haeufiger. Waehrend der Periode: Prostaglandine reizen den Darm. Schwangerschaft veraendert Mikrobiom komplett.
Slide 3 CTA GROSS: Reizdarm bei Frauen braucht frauenspezifische Ansaetze. vivoDarm hat sie. vivodarm.de — Kostenlos starten. Link in Bio.
Slide 4 INFO: Was in der Zyklus-Phase hilft. Follikelphase: Darm toleriert mehr. Luteophase: Magnesium und Waerme. Periode: leichte Ernaehrung Waermflasche Ingwertee. Tracking zeigt Muster.
Slide 5: Dein Koerper ist anders. Deine Loesung sollte es auch sein. vivoDarm fuer Frauen. vivodarm.de"""
    },
    {
        "title": "Batch 16",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Eine Antibiotika-Kur kann deine Darmflora jahrelang schaedigen. Was du danach tun musst.
Slide 2 INFO: Was Antibiotika mit dem Darm machen. Toeten auch gute Bakterien. Darmflora-Diversitaet sinkt drastisch. Problematische Keime koennen sich durchsetzen. Reizdarm-Symptome koennen entstehen oder verschlimmern. Erholung ohne Intervention: 6-12 Monate.
Slide 3 CTA GROSS: Mehr Reizdarm-Symptome nach Antibiotika? vivoDarm zeigt wie du die Darmflora wieder aufbaust. vivodarm.de — Kostenlos. Link in Bio.
Slide 4 INFO: Darmflora aufbauen nach Antibiotika. Sofort: Saccharomyces boulardii. Erste Woche: fermentierte Lebensmittel. Dann: Prebiotika langsam steigern. Langfristig: ballaststoffreiche Ernaehrung. Geduld — Wiederaufbau braucht Monate.
Slide 5: Nach Antibiotika ist der richtige Moment fuer einen Neustart. vivoDarm begleitet dich. vivodarm.de"""
    },
    {
        "title": "Batch 17",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Dein Job macht deinen Bauch krank. Chronischer Alltagsstress ist einer der groessten Reizdarm-Trigger. Die Wissenschaft dahinter.
Slide 2 INFO: Wie Stress den Darm schaedigt. Kampf-oder-Flucht stoppt Verdauung. Bei chronischem Stress: dauerhaft erhoehtes Cortisol. Darmflora veraendert sich. Darmschleimhaut wird durchlaessiger. Schmerzwahrnehmung wird staerker.
Slide 3 CTA GROSS: Stress und Reizdarm gleichzeitig managen. vivoDarm zeigt dir praktische Techniken. vivodarm.de — Kostenlos. 2 Minuten. Link in Bio.
Slide 4 INFO: 5 sofort umsetzbare Stress-Techniken. 1. 4-7-8 Atemtechnik vor dem Essen. 2. 10-Minuten Spaziergang nach Mahlzeiten. 3. Mahlzeiten ohne Bildschirm. 4. Journaling abends. 5. Abendliche Bauchwaerme-Routine.
Slide 5: Reizdarm managen ist auch Stressmanagement. vivoDarm verbindet beides fuer dich. vivodarm.de"""
    },
    {
        "title": "Batch 18",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: Du hast gerade die Reizdarm-Diagnose bekommen. Hier sind die 3 wichtigsten ersten Schritte — die dir kein Arzt sagt.
Slide 2 INFO: Was nach der Diagnose NICHT tun. Nicht alle Internet-Tipps gleichzeitig ausprobieren. Kein Low FODMAP ohne Wissen starten. Kein teures Supplement-Paket kaufen. Nicht aufgeben nach ersten Misserfolgen. Reizdarm ist managebar.
Slide 3 CTA GROSS: Starte RICHTIG in dein Reizdarm-Management. vivoDarm gibt dir den strukturierten Einstieg. vivodarm.de — Kostenlos. Jetzt starten. Link in Bio.
Slide 4 INFO: Die 3 richtigen ersten Schritte. 1. Finde deinen Reizdarm-Typ — die Basis fuer alles. 2. Symptom-Tagebuch 2 Wochen fuehren. 3. Darm-Hirn-Verbindung verstehen — das veraendert alles.
Slide 5: Der richtige Start macht den Unterschied. vivoDarm begleitet dich von Anfang an. vivodarm.de"""
    },
    {
        "title": "Batch 19",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: 5 Tees die deinen Darm beruhigen — ohne Nebenwirkungen. Jeden Tag einfach umzusetzen.
Slide 2 INFO: Die besten Tees bei Reizdarm. 1. Pfefferminze — entspannt Darmmuskulatur, lindert Krampfe. 2. Kamille — entzuendungshemmend, beruhigt Nerven. 3. Fenchel — blaehungslindernd. 4. Ingwer — lindert Uebelkeit. 5. Marshmallow-Wurzel — schuetzt Darmschleimhaut.
Slide 3 CTA GROSS: Welche Tees passen zu deinem Reizdarm-Typ? vivoDarm erklaert es dir. vivodarm.de — Kostenlos. Link in Bio.
Slide 4 INFO: Tee richtig zubereiten. Nicht kochend heiss — 80-90 Grad. 10-15 Minuten ziehen lassen. Ohne Zucker. 2-3 Tassen taeglich. Abends Kamille fuer besseren Schlaf.
Slide 5: Kleine Gewohnheiten grosse Wirkung. vivoDarm gibt dir den kompletten Plan. vivodarm.de"""
    },
    {
        "title": "Batch 20",
        "text": """Social Media Carousel vivoDarm. Schwarzer Text #000000 auf allen Slides.
Slide 1 HOOK: 5 Mythen ueber Reizdarm die dir schaden. Nummer 3 glauben fast alle.
Slide 2 INFO: Mythos 1-3. Mythos 1: Reizdarm ist Einbildung. FALSCH — nachweisbare neurologische Veraenderungen. Mythos 2: Nicht behandelbar. FALSCH — mit richtigem Ansatz wird er managebar. Mythos 3: Low FODMAP hilft allen. FALSCH — nur bei bestimmten Typen.
Slide 3 CTA GROSS: Hoere auf auf Mythen zu vertrauen. Starte mit echtem Wissen auf vivodarm.de — Kostenlos. Kein Account. 2 Minuten. Link in Bio.
Slide 4 INFO: Mythos 4 und 5. Mythos 4: Probiotika helfen immer. FALSCH — falscher Stamm kann verschlimmern. Mythos 5: Reizdarm wird immer schlimmer. FALSCH — mit richtigem Management verbessert er sich.
Slide 5: Schluss mit falschen Informationen. vivoDarm gibt dir Wissen das wirklich hilft. Von Betroffenen fuer Betroffene. vivodarm.de"""
    },
]

def create_generation(batch):
    data = json.dumps({
        "inputText": batch["text"],
        "textMode": "generate",
        "format": "social",
        "themeId": "2x9q6o98da9zrvb"
    }, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(URL, data=data, headers={
        "X-API-KEY": API_KEY,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
    return result.get("generationId"), batch["title"]

def check_status(gen_id):
    req = urllib.request.Request(f"{URL}/{gen_id}", headers={"X-API-KEY": API_KEY, "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())

print("Submitting 20 batches...")
pending = []
for i, batch in enumerate(batches):
    try:
        gen_id, title = create_generation(batch)
        pending.append((gen_id, title))
        print(f"  [{i+1}/20] OK: {title} -> {gen_id}")
        time.sleep(4)
    except Exception as e:
        print(f"  [{i+1}/20] ERROR: {e}")
        time.sleep(10)

print("\nWaiting 35s...")
time.sleep(35)

print("\nResults:")
for gen_id, title in pending:
    try:
        status = check_status(gen_id)
        url = status.get("gammaUrl", "pending")
        print(f"  {title} -> {url}")
    except Exception as e:
        print(f"  {title}: ERROR {e}")
