# Reizdarm-Test Funnel (Next.js)

Vollständiges Next.js-Funnel-System für den vivoDarm Reizdarm-Test mit 9 Content-Blöcken, Quiz-Funktionalität und Zapier-Integration.

## 🎯 Funktionalität

- **Block 1**: Quiz mit 4 Reizdarm-Typ-Optionen
- **Block 2**: Über VivoDarm (Gradient-Hintergrund)
- **Block 3**: Reizdarm-Erklärung mit emotionaler Story
- **Block 4**: Was du erwarten kannst (3 Features)
- **Block 5**: Kundenbewertungen/Reviews
- **Block 6**: Lead-Capture-Form mit Quiz-Integration
- **Block 7**: Detaillierte Reizdarm-Typ-Beschreibungen
- **Block 8**: Mission & Values
- **Block 9**: Final CTA

## 🎨 Branding

- **Primärfarbe**: #2E5540 (Dunkelgrün)
- **Hintergrund**: #F7F3ED (Creme)
- **Text**: #1a1a1a (Schwarz)
- **Design**: Clean Embelly-Style (keine Animations, schwarze Buttons, minimales Design)

## 📦 Installation

1. **Dependencies installieren:**
   ```bash
   npm install
   ```

2. **Umgebungsvariablen konfigurieren:**
   Kopiere `.env.local.example` zu `.env.local` und trage deine Zapier Webhook URL ein:
   ```bash
   cp .env.local.example .env.local
   ```

   Bearbeite `.env.local`:
   ```
   ZAPIER_WEBHOOK_URL=https://hooks.zapier.com/hooks/catch/YOUR_WEBHOOK_ID/YOUR_SECRET_CODE/
   ```

## 🚀 Local Development

Starte den Development-Server:

```bash
npm run dev
```

Öffne [http://localhost:3000](http://localhost:3000) in deinem Browser.

Der Dev-Server unterstützt Hot-Reload – Änderungen an Dateien werden sofort angezeigt.

## 📝 Projektstruktur

```
C:\Users\User\VivoDarm\
├── pages/
│   ├── index.tsx           # Haupt-Funnel mit allen 9 Blöcken
│   ├── _app.tsx            # Global App-Setup
│   ├── _document.tsx       # HTML-Document-Setup
│   └── api/
│       └── submit-form.ts  # Form-Submission API Route
├── styles/
│   ├── globals.css         # Global Styles
│   └── Home.module.css     # Component-spezifische Styles
├── package.json            # Dependencies & Scripts
├── next.config.js          # Next.js Konfiguration
├── .env.local              # Lokale Umgebungsvariablen
├── .env.local.example      # Beispiel für .env.local
└── README.md               # Diese Datei
```

## 🔗 Zapier Integration

### Webhook Setup

1. Gehe zu [Zapier.com](https://zapier.com)
2. Erstelle einen neuen Zap mit "Webhooks by Zapier"
3. Nutze "Catch Raw Hook" oder "Catch JSON from the Web"
4. Kopiere die Webhook-URL
5. Füge die URL in `.env.local` ein: `ZAPIER_WEBHOOK_URL=...`

### Payload-Format

Das Form-Submission sendet folgende Daten zu Zapier:

```json
{
  "name": "Max Mustermann",
  "email": "max@example.com",
  "phone": "+49 123 456789",
  "ibs_type": "IBS-D",
  "quiz_answers": {
    "q1": "A"
  },
  "submitted_at": "2026-06-14T10:30:00.000Z",
  "source": "reizdarmtest-local"
}
```

### Klaviyo Integration via Zapier

Nutze den Webhook-Output in Zapier, um:
- Kontakt in Klaviyo-Liste zu erstellen
- E-Mail-Kampagne basierend auf `ibs_type` zu triggern
- Personalisierte Follow-ups zu senden

## 🧪 Testing

### Quiz-Interaktion
- Klicke auf die 4 Reizdarm-Optionen (A, B, C, D)
- Optionen werden visuell durch Border-Highlight markiert

### Form-Submission
1. Fülle Name, Email, (optional Phone) aus
2. Akzeptiere Datenschutzerklärung
3. Klicke "Typ kostenlos besprechen"
4. Nachricht bestätigt erfolgreiche Submission

### Zapier-Debug
Öffne deine Zapier-Console, um zu sehen, ob die Webhook-Payloads ankommen:
- Gehe zu Zapier → Zap-Details → "View your request history"

## 🚢 Production Deployment

### Option 1: Vercel (Empfohlen für Next.js)

1. **Repo zu GitHub pushen:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Reizdarm-Test funnel"
   git remote add origin <your-github-repo>
   git push -u origin main
   ```

2. **Bei Vercel deployen:**
   - Gehe zu [vercel.com](https://vercel.com)
   - "Import Project" → GitHub-Repo auswählen
   - Environment Variables hinzufügen: `ZAPIER_WEBHOOK_URL`
   - Deploy starten

3. **Domain konfigurieren:**
   - Im Vercel Dashboard: Project Settings → Domains
   - Deine Domain hinzufügen (z.B. reizdarmtest.vivodarm.de)

### Option 2: Manueller Server-Deployment

Für einen eigenen Server (z.B. DigitalOcean, Heroku, AWS):

1. **Build erstellen:**
   ```bash
   npm run build
   ```

2. **Production-Server starten:**
   ```bash
   NODE_ENV=production npm start
   ```

3. **Port freigeben** (Standard: 3000)

4. **Reverse Proxy** (optional, z.B. Nginx):
   ```nginx
   server {
       listen 80;
       server_name reizdarmtest.vivodarm.de;

       location / {
           proxy_pass http://localhost:3000;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
       }
   }
   ```

## 🔧 Customization

### Inhalte ändern
Bearbeite `pages/index.tsx`:
- Texte direkt im JSX ändern
- Reizdarm-Typen in Block 7 updateten
- Review-Texte in Block 5 austauschen

### Styling anpassen
Bearbeite `styles/Home.module.css`:
- Farben: Suche nach `#2E5540` (grün), `#F7F3ED` (creme), `#1a1a1a` (schwarz)
- Abstände: Ändere `padding` und `margin` in den CSS-Klassen
- Fonts: Ändere `font-family` in `globals.css`

### Zapier-Flow erweitern
In `pages/api/submit-form.ts`:
- Zusätzliche Datenverarbeitung hinzufügen
- Quiz-Logik verfeinern (mehr Fragen, komplexere Typ-Bestimmung)
- Error-Handling verbessern

## 📱 Responsive Design

Die Seite ist vollständig responsive:
- Desktop: Multi-Column-Layouts
- Tablet: Adaptive Grid-Columns
- Mobil: Single-Column-Stack

Teste auf Mobil mit DevTools: `F12` → Toggle Device Toolbar

## 🐛 Troubleshooting

### "Port 3000 already in use"
```bash
# Anderen Port nutzen
npm run dev -- -p 3001
```

### Zapier-Webhook funktioniert nicht
- Überprüfe `.env.local` auf korrekte URL
- Teste Webhook manual bei Zapier Console
- Logs in Terminal ansehen: `npm run dev`

### Styles werden nicht geladen
- Cache leeren: Browser-DevTools → Network → "Disable cache"
- Next.js Neubau: `.next` Ordner löschen + `npm run dev` neustarten

### TypeScript-Fehler
```bash
npm run build  # Komplett durchlaufen lassen
```

## 📚 Weitere Ressourcen

- [Next.js Dokumentation](https://nextjs.org/docs)
- [React Dokumentation](https://react.dev)
- [Zapier Webhooks Guide](https://zapier.com/help/create/code-webhooks/use-webhooks-to-get-data-into-zapier)
- [CSS Modules](https://nextjs.org/docs/basic-features/module-css)

## 📞 Support

Bei Fragen oder Problemen: Kontaktiere dein vivoDarm-Team oder die Dokumentation oben.

---

**Status**: Production-ready ✅
**Last Updated**: 2026-06-14
**Version**: 1.0.0
