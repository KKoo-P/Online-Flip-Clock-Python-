# 🕒 Dark Flip Clock | 暗黑 3D 翻頁鐘

An installable, PWA-enabled dark-mode web flip clock featuring upward 3D card physics, full bilingual support (English / 繁體中文), a countdown timer, a stopwatch, and decoupled Web Audio API synthesis.

---

## 🌟 Features (主要功能)

### 1. 🎨 Visuals & UI (視覺與介面)
* **Dark Themes (多款深色主題)**: Includes Slate, Pure OLED, Cyber Cyan, Amber Glow, and Emerald Dark presets.
* **Responsive Layout (最佳化螢幕比例)**: The flip clock dynamically scales to occupy ~3/4 of the viewport, with compact top/bottom navigation bars.
* **Zen Focus Mode (專注模式)**: Hide all navigation bars for a distraction-free display.
* **3D Upward Flip Physics (向上翻頁動畫)**: Smooth 3D upward page-turning animations built with CSS 3D transforms.

### 2. ⏰ Clock, Timer & Stopwatch (時鐘、計時器與碼錶)
* **Multi-Mode Support (多功能模式)**: Toggle seamlessly between Real-Time Clock, Countdown Timer, and Stopwatch.
* **12H / 24H Formats & Seconds Toggle**: Flexible display preferences.
* **Preset & Custom Countdown**: Easily set timer intervals or add quick time extensions (+1m, +5m, +10m).
* **Stopwatch Lap Recorder (碼錶計圈紀錄)**: Record and review laps on the fly.

### 3. 🔊 Decoupled Web Audio API (獨立音效系統)
* **Mechanical Flip Sound (機械翻頁聲)**: Synthesized per-second flip clicks using native browser audio.
* **Independent Timer Alarm Bell (獨立倒數鬧鈴)**: The "Time's Up!" chime functions on a separate audio channel—**muting the clock flip click will NOT mute the timer alarm bell**.
* **Volume Slider & Toggles**: Fine-tune audio levels directly in the settings panel.

### 4. 🌐 PWA & Desktop Launcher (PWA 與桌面啟動器)
* **Progressive Web App (PWA)**: Installable on iOS, Android, macOS, and Windows with offline caching support via Service Worker (`sw.js`).
* **Windows One-Click Launcher (`run.bat`)**: Launches the app locally using Python in Chrome/Edge **App Mode** (standalone window without browser address bar or tabs).

---

## 📁 Repository Structure (專案目錄結構)

```text
├── index.html        # Main single-file web application (HTML/CSS/JS)
├── app.py            # Local Python server handler for PWA routing & Desktop App Mode
├── run.bat           # One-click launcher script for Windows
├── manifest.json     # PWA Web Application Manifest
├── sw.js             # Service Worker for offline caching
├── README.md         # Project documentation
├── LICENSE           # MIT License
└── .gitignore        # Git ignore rules
