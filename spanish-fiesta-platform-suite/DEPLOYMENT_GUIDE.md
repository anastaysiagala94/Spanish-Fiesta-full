# Spanish Fiesta Deployment Guide

This guide covers deploying your cross-platform Spanish Fiesta language learning suite.  
It includes steps for the **Web app**, **Android**, **iOS**, **Admin Console**, and asset management.  
Social bots (YouTube, Instagram, TikTok, Telegram, WhatsApp) deployment steps are also included.

---

## 1. Web App (React)

### Prerequisites
- Node.js (v18+)
- npm or yarn

### Steps
1. **Install dependencies**  
   ```bash
   cd web
   npm install
   ```
2. **Start development server**  
   ```bash
   npm start
   ```
3. **Build for production**  
   ```bash
   npm run build
   ```
4. **Deploy**
   - **Static Hosting (recommended):**  
     - Upload the `/build` folder to [Vercel](https://vercel.com), [Netlify](https://www.netlify.com/), [GitHub Pages](https://pages.github.com/), or your preferred host.
   - **Custom Server:**  
     - Serve the `/build` directory using nginx, Apache, or Express.

---

## 2. Android App

### Prerequisites
- Android Studio
- Android SDK

### Steps
1. **Open Project**  
   - Launch Android Studio  
   - `File > Open` > Select `/android/app`
2. **Build & Run**  
   - Click the green "Run" button or press **Shift+F10**.
   - Select an emulator or connected device.
3. **Generate APK/AAB for release**  
   - `Build > Generate Signed Bundle / APK`
   - Follow prompts for keystore and versioning.
4. **Publish to Google Play**  
   - Go to [Google Play Console](https://play.google.com/console)
   - Create a new app, upload your signed APK/AAB, fill in store listing, and submit.

---

## 3. iOS App

### Prerequisites
- Xcode (latest)
- Apple Developer Account

### Steps
1. **Open Project**  
   - Launch Xcode  
   - `File > Open` > Select `/ios/SpanishFiesta`
2. **Build & Run**  
   - Press **Cmd+R** to run on simulator or device.
3. **Prepare for App Store**  
   - `Product > Archive` to create an archive.
   - Use the Organizer to upload to the App Store.
4. **Publish on App Store**  
   - Go to [App Store Connect](https://appstoreconnect.apple.com)
   - Fill in metadata, upload screenshots, submit for review.

---

## 4. Admin Console (React)

Follow the same steps as the Web App.

---

## 5. Assets

### Generate Assets
- Run the Python script to generate initial graphics:
  ```bash
  cd assets
  python generate_assets.py
  ```
- Replace generated assets with your professional graphics, mascot animation, audio, and videos as needed.

---

## 6. Social Bots & Automation Scripts

### Prerequisites
- Python 3.9+
- API keys for YouTube, Instagram, Telegram, WhatsApp, TikTok

### Steps
1. **Configure API keys**  
   - Insert your credentials in each script (`bot.py`, `upload_script.py`, etc.)
2. **Install dependencies**  
   - For YouTube/Instagram:  
     ```bash
     pip install google-api-python-client python-instagram telegram twilio
     ```
3. **Run the bots/scripts**  
   ```bash
   python youtube/upload_script.py
   python instagram/post_script.py
   python telegram/bot.py
   python whatsapp/bot.py
   python tiktok/upload_script.py
   ```
4. **Automate**  
   - Use [cron jobs](https://crontab.guru/) (Linux/Mac) or Task Scheduler (Windows) for periodic posts.

---

## 7. General Best Practices

- **Environment Variables:** Store API keys, secrets, and config in `.env` files (never commit to GitHub).
- **CI/CD:** Use GitHub Actions, Travis CI, or CircleCI for automated testing and deployment.
- **Versioning:** Tag releases in GitHub (`git tag`).
- **Backup:** Regularly backup your assets and database.

---

## 8. Useful Links

- [React Documentation](https://react.dev/)
- [Android Developer Docs](https://developer.android.com/docs)
- [Apple Developer Docs](https://developer.apple.com/documentation/)
- [Netlify](https://www.netlify.com/)
- [Vercel](https://vercel.com/)
- [GitHub Pages](https://pages.github.com/)
- [Python Package Index (PyPI)](https://pypi.org/)

---

## Troubleshooting

- **Build errors:** Check for missing dependencies, correct Node/Python versions.
- **App Store/Play Store issues:** Review guidelines, app metadata, and screenshots.
- **API issues:** Ensure correct scopes/permissions and valid keys.

---

## Support

Questions?  
- Submit an issue on [GitHub Issues](https://github.com/anastaysiagala94/Spanish-Fiesta/issues)
- Email: support@spanishfiesta.com

---

¡Buena suerte con tu Spanish Fiesta deployment!