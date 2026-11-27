# 🌸 Loves Me, Loves Me Not 💖

An interactive viral trend **"Loves Me, Loves Me Not"** flower web app built with Python (`app.py`) and an interactive SVG daisy animation (`templates/index.html` / `index.html`) that **always finishes on "Loves Me! ❤️"**.

## ✨ Features
- **Always Ends on "Loves Me! ❤️":** Uses an odd petal count (9, 11, or 13 petals) so the final petal always lands on `"LOVES ME!! ❤️✨"`.
- **Personalized Shareable Links:** Tap **💌 / 🔗 Share Link** to customize:
  - `to`: Their Name
  - `from`: Your Name
  - `msg`: Custom final message
  - Example: `?to=Alex&from=Sam&msg=Will+you+be+mine%3F`
- **Works Everywhere:**
  - **Python Server:** Run `python3 app.py` (works with Flask or Python's built-in WSGI server with zero dependencies).
  - **GitHub Pages / Static Hosting:** Hosted directly from `index.html` for a permanent 24/7 shareable link!
