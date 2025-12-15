#!/usr/bin/env python3
"""
Create a simple static site folder with index.html and placeholder SVG images,
then serve it on localhost using http.server.

Usage:
  python create_site.py
  PORT=8080 python create_site.py
"""
import os
import webbrowser
from http.server import SimpleHTTPRequestHandler, HTTPServer
from threading import Timer

# The HTML content provided by the user (kept as raw string)
html_content = r"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Adv. Baburam Kumar (ABK) | Delhi High Court Advocate</title>

  <meta name="description" content="Adv. Baburam Kumar (ABK), Advocate Delhi High Court. Civil, Criminal, Writ, Service Law, Property, Arbitration & Consumer matters. Office: Karkarduma, Delhi."/>
  <meta name="theme-color" content="#0b0b0d"/>

  <script src="https://cdn.tailwindcss.com"></script>

  <style>
    :root{
      --black:#0b0b0d;
      --gold:#d4af37;
    }
    .gold{color:var(--gold)}
    .bg-gold{background:var(--gold)}
    .border-gold{border-color:var(--gold)}
  </style>
</head>

<body class="bg-[var(--black)] text-white">

<header class="border-b border-white/10">
  <div class="max-w-6xl mx-auto px-4 py-4 flex justify-between items-center">
    <div class="flex items-center gap-3">
      <img src="logo.svg" alt="ABK Logo" class="w-10 h-10 rounded-full border-2 border-gold bg-gray-800">
      <div>
        <div class="font-semibold">Adv. Baburam Kumar (ABK)</div>
        <div class="text-sm text-gray-300">Delhi High Court Advocate</div>
      </div>
    </div>
    <a href="tel:7541010256" class="bg-gold text-black px-4 py-2 rounded font-semibold">Call</a>
  </div>
</header>

<section class="max-w-6xl mx-auto px-4 py-20 grid md:grid-cols-2 gap-10 items-center">
  <div>
    <h1 class="text-4xl md:text-5xl font-bold">
      Justice • <span class="gold">Ethics</span> • Integrity
    </h1>
    <p class="mt-4 text-gray-300">
      Professional legal representation before the Delhi High Court and District Courts.
    </p>

    <div class="mt-6 flex gap-3">
      <a href="https://wa.me/917541010256" class="bg-gold text-black px-6 py-3 rounded font-semibold">
        WhatsApp Consultation
      </a>
      <a href="mailto:ramakumar313h@gmail.com" class="border border-gold px-6 py-3 rounded">
        Email
      </a>
    </div>

    <p class="mt-6 text-sm text-gray-400">
      📍 G-Block 727, Karkarduma, Delhi – 110092
    </p>
  </div>

  <div class="flex justify-center">
    <div class="border-4 border-gold rounded-full p-2">
      <img src="profile.svg" alt="Adv. Baburam Kumar"
           class="w-64 h-64 object-cover rounded-full bg-gray-800">
    </div>
  </div>
</section>

<section class="bg-white text-black py-16">
  <div class="max-w-6xl mx-auto px-4">
    <h2 class="text-3xl font-bold text-center">Practice Areas</h2>

    <div class="mt-10 grid md:grid-cols-3 gap-6 text-sm">
      <ul class="space-y-2">
        <li>✔ Civil Litigation</li>
        <li>✔ Criminal Defence</li>
        <li>✔ Writ Petitions</li>
      </ul>
      <ul class="space-y-2">
        <li>✔ Service Law</li>
        <li>✔ Family & Matrimonial</li>
        <li>✔ Arbitration</li>
      </ul>
      <ul class="space-y-2">
        <li>✔ Property Matters</li>
        <li>✔ Consumer Cases</li>
        <li>✔ Legal Drafting</li>
      </ul>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-5xl mx-auto px-4 text-center">
    <h2 class="text-3xl font-bold">About</h2>
    <p class="mt-4 text-gray-300">
      Adv. Baburam Kumar (ABK) is a practicing advocate enrolled with the Bar Council of Delhi,
      appearing before the Delhi High Court and District Courts. Known for clarity,
      ethical advocacy and client-focused legal solutions.
    </p>
  </div>
</section>

<section class="bg-white text-black py-16">
  <div class="max-w-5xl mx-auto px-4 text-center">
    <h2 class="text-3xl font-bold">Contact</h2>

    <p class="mt-4">📞 7541010256</p>
    <p>📧 ramakumar313h@gmail.com</p>
    <p class="mt-2">🕘 Mon–Sat: 9:30 AM – 6:30 PM</p>

    <div class="mt-6 flex justify-center gap-4">
      <a href="tel:7541010256" class="bg-gold text-black px-6 py-3 rounded font-semibold">
        Call Now
      </a>
      <a href="https://wa.me/917541010256" class="border border-black px-6 py-3 rounded">
        WhatsApp
      </a>
    </div>
  </div>
</section>

<footer class="border-t border-white/10 py-6 text-center text-gray-400 text-sm">
  © 2025 Adv. Baburam Kumar (ABK) — Delhi High Court Advocate
</footer>

</body>
</html>
"""

def create_svg(filename: str, bg_color: str, label: str, size: int = 200):
    """Create a simple SVG placeholder and write to filename (proper .svg)."""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <text x="50%" y="50%" font-family="Arial, Helvetica, sans-serif" font-size="{int(size/10)}"
        fill="#ffffff" dominant-baseline="middle" text-anchor="middle">{label}</text>
</svg>'''
    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg)

def main():
    folder_name = "abk_website"
    os.makedirs(folder_name, exist_ok=True)
    os.chdir(folder_name)

    # Save index.html
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Saved index.html in {os.path.abspath('index.html')}")

    # Create SVG placeholders (proper extensions)
    if not os.path.exists("logo.svg"):
        create_svg("logo.svg", "#d4af37", "logo")
        print("Created logo.svg")

    if not os.path.exists("profile.svg"):
        create_svg("profile.svg", "#333333", "profile")
        print("Created profile.svg")

    # Serve site
    port = int(os.environ.get("PORT", "8000"))
    handler = SimpleHTTPRequestHandler
    httpd = HTTPServer(("localhost", port), handler)
    url = f"http://localhost:{port}"
    print("\n✅ Server starting")
    print(f"👉 Opening browser at: {url}")
    print("❌ Press Ctrl+C to stop the server.")

    Timer(1, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.shutdown()

if __name__ == "__main__":
    main()