# Shopify Sense Theme — vivoDarm Design-Override
## Schritt-für-Schritt Anleitung

---

### Schritt 1 — CSS-Datei hochladen

1. **Shopify Admin** öffnen → **Online Store** → **Themes**
2. Neben deinem Sense-Theme: **Actions** → **Edit code**
3. Links im Datei-Baum: Ordner **`assets/`** → **"Add a new asset"** klicken
4. **"Create a blank file"** auswählen, Name: `vivoDarm.css`
5. Den kompletten Inhalt von `shopify-vivoDarm-override.css` einfügen
6. **Save** klicken

---

### Schritt 2 — CSS im Theme einbinden

1. Im gleichen Code-Editor: Ordner **`layout/`** → Datei **`theme.liquid`** öffnen
2. Mit **Strg+F** (Suchen) nach `</head>` suchen
3. **Direkt vor** `</head>` diese eine Zeile einfügen:

```liquid
{{ 'vivoDarm.css' | asset_url | stylesheet_tag }}
```

4. **Save** klicken

---

### Schritt 3 — Theme Customizer (Farben bestätigen)

1. **Online Store** → **Themes** → **Customize**
2. Links unten: **Theme settings** → **Colors**

Dort diese Werte eintragen:

| Feld | Wert |
|------|------|
| Background | `#faf8f5` |
| Text | `#1a3520` |
| Button background | `#c8842a` |
| Button label | `#ffffff` |
| Secondary button border | `#2c4a2e` |
| Secondary button label | `#2c4a2e` |

3. **Save** klicken

---

### Schritt 4 — Schriften (optional, empfohlen)

Im Theme Customizer → **Theme settings** → **Typography**:

- **Headings:** "Cormorant Garamond" (kostenlos bei Shopify)
  → ähnlich wie Georgia, elegant & passend zu vivoDarm
- **Body:** "Nunito" oder "DM Sans" (sauber, modern)

---

### Das passiert nach der Installation:

- ✅ Header: Dunkelgrün mit cremem Logo-Text
- ✅ Buttons: Amber (#c8842a)
- ✅ Hintergrund: Creme (#faf8f5)
- ✅ Produkttitel: Forest Green, Serif-Schrift
- ✅ Preise: Amber, fett
- ✅ Footer: Dunkelgrün mit amber Akzenten
- ✅ Testimonials: Creme-Karten mit Amber-Rand
- ✅ Newsletter: Dunkelgrün

---

### Probleme?

Falls etwas komisch aussieht:
1. **Cache leeren** (Strg+Shift+R) und nochmal laden
2. Prüfen ob die Zeile in `theme.liquid` korrekt eingefügt wurde
3. Im Code-Editor: Rechts oben auf **"Preview"** klicken um Vorschau zu sehen
