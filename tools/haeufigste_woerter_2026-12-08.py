#!/usr/bin/env python3
"""Häufigste Wörter (Svens Wahl 08.12.2026: klein, ca. 40 Wörter + 6 Verben, auf bestehende Einheiten verteilt).
Auswahl nach Häufigkeit im Slowakischen (Nationalkorpus), nur Präsens, Fälle als feste Wendungen.
Aufruf: python3 haeufigste_woerter_2026-12-08.py <app.html>   (ändert die Datei; bricht ab, wenn schon drin)"""
import sys, json
p = sys.argv[1]; h = open(p, encoding="utf-8").read()
dec = json.JSONDecoder()

def span(name):
    k = "const " + name + " = "; i = h.index(k) + len(k)
    val, n = dec.raw_decode(h[i:]); return i, i + n, val

# Wort-Einträge: [slowakisch, Lautschrift, deutsch, Plural, Ostslowakisch]
WORDS = {
 "w_slova": [
  ["dobre", "DO-bre", "gut, okay (Adverb)"],
  ["už", "USCH", "schon"],
  ["že", "SCHE", "dass"],
  ["lebo", "LE-bo", "weil, denn", None, "bo"],
  ["keď", "KETJ", "wenn; als", None, "kedz"],
  ["potom", "PO-tom", "dann, danach"],
  ["tiež", "TJESCH", "auch, ebenfalls"],
  ["možno", "MOSCH-no", "vielleicht"],
  ["naozaj", "NA-o-saj", "wirklich"],
  ["to", "TO", "das, es"],
  ["toto", "TO-to", "dies, das hier"],
  ["všetko", "FSCHET-ko", "alles", None, "šicko"],
  ["niečo", "NJE-tscho", "etwas", None, "dačo"],
  ["nič", "NJITSCH", "nichts"],
  ["môj", "MUOJ", "mein"],
  ["tvoj", "TWOJ", "dein"],
  ["náš", "NAASCH", "unser"],
  ["včera", "FTSCHE-ra", "gestern"],
  ["vždy", "WSCHDI", "immer"],
  ["nikdy", "NJIG-di", "nie"],
  ["z Nemecka", "S NJE-mez-ka", "aus Deutschland"],
 ],
 "w_dom": [
  ["veľký", "WELJ-kii", "groß"],
  ["malý", "MA-lii", "klein"],
  ["nový", "NO-wii", "neu"],
  ["starý", "STA-rii", "alt"],
  ["pekný", "PEK-nii", "schön", None, "šumny"],
 ],
 "w_jedlo": [
  ["dobrý", "DO-brii", "gut (auch: lecker)"],
  ["páči sa mi", "PAA-tschi sa mi", "es gefällt mir"],
  ["s mliekom", "S MLJE-kom", "mit Milch"],
  ["bez cukru", "BES ZUK-ru", "ohne Zucker"],
  ["ráno", "RAA-no", "Morgen; morgens"],
  ["večer", "WE-tscher", "Abend; abends"],
 ],
 "w_domacnost": [
  ["rýchlo", "RIICH-lo", "schnell"],
  ["pomaly", "PO-ma-li", "langsam"],
  ["často", "TSCHAS-to", "oft"],
  ["niekedy", "NJE-ke-di", "manchmal"],
  ["pre teba", "PRE TJE-ba", "für dich"],
  ["viac", "WJAZ", "mehr"],
 ],
 "w_nakup": [
  ["dosť", "DOSTJ", "genug"],
 ],
 "w_cisla": [
  ["deň", "DJENJ", "Tag"],
  ["týždeň", "TIISCH-djenj", "Woche"],
  ["rok", "ROK", "Jahr"],
 ],
}

def verb(vid, inf, pron, de, forms):
    P = [("ja", "JA"), ("ty", "TI"), ("on / ona", "ON / O-na"), ("my", "MI"), ("vy", "WI"), ("oni / ony", "O-nji / O-ni")]
    rows = []
    for (pr, prp), (f, fp, d, dn) in zip(P, forms):
        rows.append([pr, f, fp, d, pr.split(" / ")[0] + " " + f, prp + " " + fp, dn])
    return {"id": vid, "inf": inf, "pron": pron, "de": de, "added": None, "tenses": {"pres": rows}}

VERBS = [
 ("rodina", verb("poznat", "poznať", "POS-natj", "kennen", [
   ("poznám", "POS-naam", "ich kenne", "ich kenne nicht"), ("poznáš", "POS-naasch", "du kennst", "du kennst nicht"),
   ("pozná", "POS-naa", "er/sie kennt", "er/sie kennt nicht"), ("poznáme", "POS-naa-me", "wir kennen", "wir kennen nicht"),
   ("poznáte", "POS-naa-tje", "ihr kennt · Sie kennen", "ihr kennt nicht · Sie kennen nicht"), ("poznajú", "POS-na-juu", "sie kennen", "sie kennen nicht")])),
 ("rodina", verb("ucit_sa", "učiť sa", "U-tschitj sa", "lernen", [
   ("učím sa", "U-tschiim sa", "ich lerne", "ich lerne nicht"), ("učíš sa", "U-tschiisch sa", "du lernst", "du lernst nicht"),
   ("učí sa", "U-tschii sa", "er/sie lernt", "er/sie lernt nicht"), ("učíme sa", "U-tschii-me sa", "wir lernen", "wir lernen nicht"),
   ("učíte sa", "U-tschii-tje sa", "ihr lernt · Sie lernen", "ihr lernt nicht · Sie lernen nicht"), ("učia sa", "U-tschja sa", "sie lernen", "sie lernen nicht")])),
 ("dom", verb("vidiet", "vidieť", "WI-djetj", "sehen", [
   ("vidím", "WI-djiim", "ich sehe", "ich sehe nicht"), ("vidíš", "WI-djiisch", "du siehst", "du siehst nicht"),
   ("vidí", "WI-djii", "er/sie sieht", "er/sie sieht nicht"), ("vidíme", "WI-djii-me", "wir sehen", "wir sehen nicht"),
   ("vidíte", "WI-djii-tje", "ihr seht · Sie sehen", "ihr seht nicht · Sie sehen nicht"), ("vidia", "WI-dja", "sie sehen", "sie sehen nicht")])),
 ("dom", verb("mysliet", "myslieť", "MIS-ljetj", "denken, meinen", [
   ("myslím", "MIS-liim", "ich denke", "ich denke nicht"), ("myslíš", "MIS-liisch", "du denkst", "du denkst nicht"),
   ("myslí", "MIS-lii", "er/sie denkt", "er/sie denkt nicht"), ("myslíme", "MIS-lii-me", "wir denken", "wir denken nicht"),
   ("myslíte", "MIS-lii-tje", "ihr denkt · Sie denken", "ihr denkt nicht · Sie denken nicht"), ("myslia", "MIS-lja", "sie denken", "sie denken nicht")])),
 ("pomoc", verb("musiet", "musieť", "MU-sjetj", "müssen", [
   ("musím", "MU-siim", "ich muss", "ich muss nicht"), ("musíš", "MU-siisch", "du musst", "du musst nicht"),
   ("musí", "MU-sii", "er/sie muss", "er/sie muss nicht"), ("musíme", "MU-sii-me", "wir müssen", "wir müssen nicht"),
   ("musíte", "MU-sii-tje", "ihr müsst · Sie müssen", "ihr müsst nicht · Sie müssen nicht"), ("musia", "MU-sja", "sie müssen", "sie müssen nicht")])),
 ("zahrada", verb("pocut", "počuť", "PO-tschutj", "hören", [
   ("počujem", "PO-tschu-jem", "ich höre", "ich höre nicht"), ("počuješ", "PO-tschu-jesch", "du hörst", "du hörst nicht"),
   ("počuje", "PO-tschu-je", "er/sie hört", "er/sie hört nicht"), ("počujeme", "PO-tschu-je-me", "wir hören", "wir hören nicht"),
   ("počujete", "PO-tschu-je-tje", "ihr hört · Sie hören", "ihr hört nicht · Sie hören nicht"), ("počujú", "PO-tschu-juu", "sie hören", "sie hören nicht")])),
]

def dump(v): return json.dumps(v, ensure_ascii=False, separators=(",", ":"))

# 1) Wörter
a, b, cats = span("VOCAB_CATS")
have = {w[0].lower() for c in cats for w in c["words"]}
if "všetko" in have: sys.exit("ABBRUCH: Häufigste Wörter sind schon drin.")
byid = {c["id"]: c for c in cats}
n = 0
for cid, ws in WORDS.items():
    for w in ws:
        if w[0].lower() in have: continue
        byid[cid]["words"].append(w); n += 1
h = h[:a] + dump(cats) + h[b:]
# 2) Verben
a, b, vs = span("VERBS")
ids = {v["id"] for v in vs}
for _, v in VERBS:
    if v["id"] not in ids: vs.append(v)
h = h[:a] + dump(vs) + h[b:]
# 3) Verben in die Einheiten
a, b, lw = span("LERNWEG")
U = {u["id"]: u for u in lw["units"]}
for uid, v in VERBS:
    if v["id"] not in U[uid]["verbs"]: U[uid]["verbs"].append(v["id"])
h = h[:a] + dump(lw) + h[b:]
open(p, "w", encoding="utf-8").write(h)
print("ok:", n, "Wörter,", len(VERBS), "Verben")
