#!/usr/bin/env python3
"""Writes the usewink.net pages from one template so the header, footer, and head tags match on every page."""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://usewink.net'
REPO = 'https://github.com/jchristn/Wink'
DISCORD = 'https://discord.gg/tRAN8HgvK5'
DATE = '2026-12-14'
APPSTORE = 'https://apps.apple.com/app/id6846924989'
# Set to the Google Play listing URL when the Android app is live; the Google Play badge then appears next to Apple's.
GOOGLE_PLAY = None

def store_badges(extra=''):
    html = ('<a class="store-badge" href="' + APPSTORE + '"><img src="assets/badge-app-store.svg" '
            'alt="Download on the App Store" width="144" height="48"></a>')
    if GOOGLE_PLAY:
        html += ('<a class="store-badge" href="' + GOOGLE_PLAY + '"><img src="assets/badge-google-play.png" '
                 'alt="Get it on Google Play" width="160" height="48"></a>')
    return '<div class="store-badges">' + html + extra + '</div>'


def icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>')

I = {
    'search': icon('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'),
    'record': icon('<rect x="2" y="6" width="14" height="12" rx="2"/><path d="m16 10 6-3v10l-6-3"/>'),
    'history': icon('<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l3 2"/>'),
    'activity': icon('<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>'),
    'scissors': icon('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>'),
    'phone': icon('<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>'),
    'home': icon('<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>'),
    'lock': icon('<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'),
    'cloud-off': icon('<path d="m2 2 20 20"/><path d="M5.8 8.6A6 6 0 0 0 7 20h10a4.5 4.5 0 0 0 2.6-.8M21.6 15.4A4.5 4.5 0 0 0 17 10h-1.3A8 8 0 0 0 10 4.2"/>'),
    'grid': icon('<rect x="3" y="3" width="8" height="8" rx="1"/><rect x="13" y="3" width="8" height="8" rx="1"/><rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/>'),
    'clock': icon('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    'code': icon('<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>'),
    'globe': icon('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'),
    'disk': icon('<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>'),
    'chat': icon('<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/>'),
    'bug': icon('<rect x="7" y="7" width="10" height="13" rx="5"/><path d="M12 11v9M3 13h4M17 13h4M4 7l3 2M20 7l-3 2M4 19l3-2M20 19l-3-2M9 4l1.5 2M15 4l-1.5 2"/>'),
    'mail': icon('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
    'bell': icon('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>'),
    'eye-off': icon('<path d="m2 2 20 20"/><path d="M6.7 6.7C3.9 8.4 2 12 2 12s3.6 7 10 7c1.9 0 3.6-.6 5-1.5M10 5.2A9.9 9.9 0 0 1 12 5c6.4 0 10 7 10 7a17 17 0 0 1-2.4 3.4"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/>'),
}
GITHUB = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.1c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.7 1.7.3 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5z"/></svg>')
MOON = icon('<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>').replace('<svg ', '<svg class="icon-moon" ')
SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>').replace('<svg ', '<svg class="icon-sun" ')
MENU = icon('<path d="M4 6h16M4 12h16M4 18h16"/>')

NAV = [('features.html', 'Features'), ('get-started.html', 'Get started'), ('app.html', 'App'),
       ('privacy.html', 'Privacy'), ('support.html', 'Support')]

def code(text):
    lines = []
    for line in text.strip('\n').split('\n'):
        esc = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        if line.lstrip().startswith('#'):
            esc = '<span class="comment">' + esc + '</span>'
        lines.append(esc)
    return '<div class="code"><pre><code>' + '\n'.join(lines) + '</code></pre></div>'

def shot(name, alt, eager=False):
    load = '' if eager else ' loading="lazy"'
    return (f'<div class="frame"><div class="frame-bar"><span></span><span></span><span></span></div>'
            f'<img class="for-light" src="assets/screens/{name}-light.jpg" alt="{alt}" width="1600"{load}>'
            f'<img class="for-dark" src="assets/screens/{name}-dark.jpg" alt="{alt}" width="1600"{load}></div>')

def page(filename, title, description, body, path=None, extra_head=''):
    path = path if path is not None else filename
    url = SITE + '/' + ('' if path == 'index.html' else path)
    root = '/' if filename == '404.html' else ''
    nav = '\n'.join(
        f'        <a href="{root}{href}"' + (' aria-current="page"' if href == filename else '') + f'>{label}</a>'
        for href, label in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
  <meta property="og:site_name" content="Wink">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Wink: your cameras, recorded at home.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{SITE}/assets/og-image.png">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#2D6048">
  <link rel="icon" type="image/x-icon" href="{root}favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="{root}assets/icon-32.png">
  <link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{root}styles.css">
{extra_head}  <script>
    // Apply the theme before first paint. A saved choice wins; otherwise follow the system.
    (function () {{
      var saved = null;
      try {{ saved = localStorage.getItem('wink-site-theme'); }} catch (e) {{}}
      var theme = saved;
      if (theme !== 'light' && theme !== 'dark') {{
        theme = (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
      }}
      document.documentElement.setAttribute('data-theme', theme);
      document.documentElement.classList.add('js');
    }})();
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{root or './'}" aria-label="Wink home">
        <img class="for-light" src="{root}assets/logo-light.png" alt="Wink" width="102" height="34">
        <img class="for-dark" src="{root}assets/logo-dark.png" alt="Wink" width="102" height="34">
      </a>
      <nav class="site-nav" id="site-nav" aria-label="Main">
{nav}
      </nav>
      <div class="header-actions">
        <a class="icon-button" href="{REPO}" aria-label="Wink on GitHub">{GITHUB}</a>
        <button class="icon-button theme-toggle" type="button" aria-label="Change theme">{MOON}{SUN}</button>
        <button class="icon-button menu-toggle" type="button" aria-label="Menu" aria-controls="site-nav" aria-expanded="false">{MENU}</button>
      </div>
    </div>
  </header>

  <main id="main">
{body}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img class="for-light" src="{root}assets/logo-light.png" alt="Wink" width="90" height="30">
          <img class="for-dark" src="{root}assets/logo-dark.png" alt="Wink" width="90" height="30">
          <p>A home security base station for PoE cameras. Your cameras, recorded at home.</p>
        </div>
        <div>
          <h4>Product</h4>
          <ul>
            <li><a href="{root}features.html">Features</a></li>
            <li><a href="{root}get-started.html">Get started</a></li>
            <li><a href="{root}app.html">Mobile app</a></li>
            <li><a href="{APPSTORE}">App Store</a></li>
          </ul>
        </div>
        <div>
          <h4>Help</h4>
          <ul>
            <li><a href="{root}support.html">Support</a></li>
            <li><a href="{DISCORD}">Discord</a></li>
            <li><a href="{REPO}/issues">Report a problem</a></li>
          </ul>
        </div>
        <div>
          <h4>Project</h4>
          <ul>
            <li><a href="{REPO}">GitHub</a></li>
            <li><a href="{REPO}/blob/main/CHANGELOG.md">Changelog</a></li>
            <li><a href="{root}privacy.html">Privacy policy</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; <span id="year">2026</span> Lattice AI, LLC. Wink is open source under the <a href="{REPO}/blob/main/LICENSE.md">MIT License</a>.</span>
        <span>v0.1.0, alpha</span>
      </div>
    </div>
  </footer>
  <script src="{root}script.js"></script>
</body>
</html>
'''
    for bad in ('—', '–', 'localhost'):
        if bad in html:
            sys.exit(f'{filename}: contains {bad!r}')
    with open(os.path.join(OUT, filename), 'w') as f:
        f.write(html)

def card(ic, title, text):
    return f'<div class="card reveal"><div class="icon">{I[ic]}</div><h3>{title}</h3><p>{text}</p></div>'

INSTALL = code('''mkdir wink && cd wink
curl -fsSLO https://raw.githubusercontent.com/jchristn/Wink/main/docker/compose.yaml
docker compose up -d''')

# ---------------------------------------------------------------- index
JSONLD = f'''  <script type="application/ld+json">
[
  {{
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "Wink",
    "applicationCategory": "SecurityApplication",
    "operatingSystem": "Linux, macOS, Windows (Docker); iOS; Android",
    "softwareVersion": "0.1.0",
    "license": "https://opensource.org/licenses/MIT",
    "url": "{SITE}/",
    "downloadUrl": "{REPO}",
    "codeRepository": "{REPO}",
    "image": "{SITE}/assets/og-image.png",
    "description": "A home security base station for PoE cameras. Wink finds the cameras on your network, records them all day on a computer you own, and lets you look back at any of them from a browser or a phone.",
    "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }},
    "publisher": {{ "@type": "Organization", "name": "Lattice AI, LLC" }}
  }},
  {{
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Lattice AI, LLC",
    "url": "{SITE}/",
    "logo": "{SITE}/assets/glyph.png",
    "sameAs": ["{REPO}", "{DISCORD}"]
  }}
]
  </script>
'''

TOUR = [
    ('home', 'Home', 'Every camera with its status, the latest motion, and how long your disk will last at the rate video is arriving.'),
    ('live', 'Live', 'All cameras at once, in a wall of 1, 4, 9, or 16. Full screen turns a spare monitor into a camera wall.'),
    ('timeline', 'Timeline', 'Every event from every camera over the last hour, day, or week. Red marks are the ones nobody has looked at yet.'),
    ('events', 'Events', 'Motion with a picture of each event, filtered by camera, type, and time. Mark one reviewed, or a whole page at once.'),
    ('footage', 'Recordings', 'Pick a camera and a day and play any moment of it. Drag across the timeline to save the part that matters.'),
    ('clips', 'Clips', 'Saved clips, kept for 30 days by default. Download one as MP4, or share it with a link that works without signing in.'),
]
tabs = '\n'.join(
    f'        <button class="tab" role="tab" id="tab-{n}" aria-controls="panel-{n}" aria-selected="{"true" if i == 0 else "false"}"'
    f' tabindex="{0 if i == 0 else -1}">{label}</button>' for i, (n, label, _) in enumerate(TOUR))
panels = '\n'.join(
    f'      <div class="tab-panel" role="tabpanel" id="panel-{n}" aria-labelledby="tab-{n}"{"" if i == 0 else " hidden"}>'
    f'{shot(n, "The Wink dashboard: " + label)}<p class="tab-caption">{cap}</p></div>' for i, (n, label, cap) in enumerate(TOUR))

index_body = f'''    <section class="hero">
      <div class="container">
        <span class="eyebrow">Free and open source. v0.1.0 alpha.</span>
        <h1>Your cameras, recorded at home.</h1>
        <p class="lede">Wink turns a computer you already own into the base station for your PoE cameras. It finds them on
          your network, records them all day, and lets you look back at any of them from a browser or a phone. The video
          never leaves your house.</p>
        <div class="button-row">
          <a class="button button-primary" href="get-started.html">Get started</a>
          <a class="button button-secondary" href="{REPO}">{GITHUB} View on GitHub</a>
        </div>
        <p class="hero-note">No subscription, no cloud account, no monthly fee per camera.</p>
        <div class="hero-shot">{shot('live', 'The Wink dashboard showing four cameras live', eager=True)}</div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head center">
          <h2>A camera system that answers to you</h2>
          <p>Most camera systems want your video on their servers and a card on file. Wink is the opposite trade: you
            bring a computer and a disk, and in return nobody else ever holds your footage.</p>
        </div>
        <div class="grid grid-3">
          {card('search', 'Finds your cameras', 'Every minute Wink looks for ONVIF cameras on your network and lists the new ones with their make and model. You name each one and sign in once.')}
          {card('record', 'Records all day', 'All day, only on motion, or not at all, chosen per camera. Video is kept for 7 days unless you pick another time, and old video makes room for new.')}
          {card('activity', 'Notices motion', 'Wink watches each picture for movement, saves a still of every event, and lets you blank out the tree that sways or the street that never sleeps.')}
          {card('history', 'Looks back anywhere', 'Any camera, any day, any second that was recorded. A timeline shows where the motion is, so you stop scrubbing through empty driveway.')}
          {card('scissors', 'Saves what matters', 'Select a stretch of video and save it as a clip, download it as MP4, or share a link with a neighbour or the police.')}
          {card('phone', 'Goes in your pocket', 'The Wink app for iPhone, iPad, and Android shows live video, recordings, clips, and events, and can sit behind Face ID or a fingerprint.')}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head center">
          <h2>See it before you install it</h2>
          <p>These are real screens from Wink, recording the four simulated cameras of its demo: a front door, a
            driveway, a backyard with a cat that wanders through, and a garage where nothing ever happens.</p>
        </div>
        <div class="tabs" role="tablist" aria-label="Dashboard pages">
{tabs}
        </div>
{panels}
      </div>
    </section>

    <section class="section band">
      <div class="container">
        <div class="split">
          <div>
            <h2>Your video stays on your computer</h2>
            <p>Wink has no cloud service behind it. The server runs in Docker on your own machine, keeps its database in
              one SQLite file, and writes video to the disk you choose. The dashboard and the app talk to that computer
              and nothing else.</p>
            <p>We can't see your cameras, and we couldn't hand your footage to anyone if we were asked, because we
              never had it. Read the <a href="privacy.html">privacy policy</a>; it is short because there is little to say.</p>
          </div>
          <div class="grid">
            {card('cloud-off', 'No account with us', 'You create your own users on your own server. There is nothing to sign up for.')}
            {card('lock', 'Passwords encrypted', 'Camera passwords and AI keys are encrypted in the database with a key that stays on your computer.')}
            {card('eye-off', 'No tracking', 'No ads, analytics, or crash reporting in the server, the dashboard, or the apps.')}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="split">
          <div>
            <h2>Works with the cameras people actually buy</h2>
            <p>If a PoE camera speaks ONVIF, Wink finds it by itself. That covers most cameras from Reolink, Amcrest,
              Hikvision, Dahua, Axis, Hanwha, FLIR and Lorex, and Uniview. A camera without ONVIF still works when you
              give Wink the address of its RTSP stream.</p>
            <p>Wink also talks to cameras in their own languages, Hikvision ISAPI, the Dahua HTTP API, and Axis VAPIX, so
              it can change the name written on the picture and keep every camera's clock in your time zone.</p>
            <ul class="checks">
              <li>Copies video as the camera sends it, so a Raspberry Pi 5 or an old laptop can keep up</li>
              <li>Runs on amd64 and arm64, on Linux, Windows, and macOS, and on a NAS with Docker</li>
              <li>A dashboard and app in 12 languages, Arabic included, right to left</li>
            </ul>
          </div>
          <div>{shot('cameras', 'The Wink Cameras page listing four cameras')}</div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="split reverse">
          <div class="phones">
            <img src="assets/app/live.jpg" alt="The Wink app showing four live cameras" width="600" height="1303" loading="lazy">
            <img src="assets/app/camera.jpg" alt="One camera in the Wink app, with recent motion" width="600" height="1303" loading="lazy">
          </div>
          <div>
            <h2>Check the driveway from the grocery store</h2>
            <p>The app connects straight to your Wink server. At home that is its address on your network; away from
              home it is a VPN such as Tailscale or the HTTPS address you set up. There is no relay in between that
              could read along.</p>
            <p>Watch live, scrub through today on a timeline, save a clip to your photos, or send someone a link to
              it. Wink Base Station is free on the App Store for iPhone and iPad; the Android app is on its way to
              Google Play.</p>
            {store_badges('<a class="button button-secondary" href="app.html">More about the app</a>')}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="split">
          <div>
            <h2>Running in three commands</h2>
            <p>Wink ships as two Docker images. The only file you need is the compose file. Download it into an empty
              folder on the disk where the video should go and start it:</p>
            {INSTALL}
            <p>Open the dashboard at your computer's network address on port 8801, sign in as <code>admin@wink</code>
              with the password <code>password</code>, and change it straight away. Your cameras show up within a
              couple of minutes.</p>
            <div class="button-row">
              <a class="button button-primary" href="get-started.html">Read the full guide</a>
            </div>
          </div>
          <div class="card">
            <h3>What you need</h3>
            <ul class="checks">
              <li>PoE cameras, ideally with ONVIF and H.264</li>
              <li>A PoE switch with enough power for all of them</li>
              <li>A computer that stays on, with Docker and 4 GB of memory</li>
              <li>A disk: one camera at 4 Mbit/s fills about 43 GB a day</li>
              <li>About an hour, most of it running cable</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="narrow faq">
        <h2>Questions people ask first</h2>
        <details>
          <summary>What does it cost?</summary>
          <p>Nothing. Wink is open source under the MIT License, the app is free, and there is no subscription. You pay
            for your cameras, a switch, and a disk, once.</p>
        </details>
        <details>
          <summary>Does my video go anywhere?</summary>
          <p>No. Video is written to a folder on your computer and played from there. It leaves your house only when
            you download a clip or share a link to one.</p>
        </details>
        <details>
          <summary>Will my Wi-Fi or battery camera work?</summary>
          <p>Probably not. Cameras that only work with their own cloud app, which includes most battery and Wi-Fi
            cameras and doorbells sold with a subscription, don't offer a stream that Wink can record. Wired PoE
            cameras with ONVIF or RTSP do.</p>
        </details>
        <details>
          <summary>Can I watch when I'm away from home?</summary>
          <p>Yes. The safest way is a VPN: many routers have one built in, and Tailscale works without touching the
            router. If you'd rather use any browser, Wink includes an HTTPS setup with automatic certificates. The
            <a href="get-started.html#away">guide</a> walks through both.</p>
        </details>
        <details>
          <summary>Will it alert my phone when something moves?</summary>
          <p>Not yet. Alerts are the next big piece of work: push notifications to the Wink app for the cameras you
            choose, with quiet hours and a tap that opens the event, and for people who want nothing to leave the
            house, <a href="https://ntfy.sh">ntfy</a> and signed webhooks straight from your own server. Until then,
            motion shows up on the timeline and the events page.</p>
        </details>
        <details>
          <summary>Can Wink be my security system?</summary>
          <p><strong>No.</strong> Wink is not a security system. It is a base station for your cameras: it records
            them and lets you watch and look back. It doesn't arm or disarm, it has no sensors or sirens, and nobody
            monitors it or calls for help. It does not replace an alarm system or a monitoring service. Use it beside
            one.</p>
        </details>
      </div>
    </section>

    <section class="section cta">
      <div class="narrow">
        <h2>Bring your cameras home</h2>
        <p class="lede">An hour of setup, and every camera you own records to a disk you control.</p>
        <div class="button-row">
          <a class="button button-primary" href="get-started.html">Get started</a>
          <a class="button button-secondary" href="{DISCORD}">{I['chat']} Ask on Discord</a>
        </div>
      </div>
    </section>'''

page('index.html', 'Wink: home security for PoE cameras, on your own computer',
     'Wink finds the PoE cameras on your network, records them all day on a computer you own, and lets you look back at any of them from a browser or a phone. Free, open source, and no cloud.',
     index_body, extra_head=JSONLD)

# ---------------------------------------------------------------- features
features_body = f'''    <section class="page-head">
      <div class="container">
        <h1>Features</h1>
        <p>What Wink does today, at version 0.1.0, and what it doesn't do yet. Everything here works in the dashboard,
          and almost all of it in the app too.</p>
        <ul class="toc">
          <li><a href="#cameras">Cameras</a></li>
          <li><a href="#recording">Recording</a></li>
          <li><a href="#motion">Motion</a></li>
          <li><a href="#footage">Footage and clips</a></li>
          <li><a href="#live">Live</a></li>
          <li><a href="#everything-else">Everything else</a></li>
          <li><a href="#not-yet">Not yet</a></li>
        </ul>
      </div>
    </section>

    <section class="section" id="cameras" style="padding-top:1rem">
      <div class="container">
        <div class="split">
          <div>
            <h2>Cameras that set themselves up</h2>
            <p>Every 60 seconds Wink tries each address of your network and asks whatever answers whether it is a
              camera. It searches the network you opened the dashboard on, and any others you add, such as a separate
              camera VLAN. New cameras appear with their make and model and a Set up button that shows their live
              picture, so you can tell the porch from the garage before you name them.</p>
            <p>Sign in to a camera once and Wink reads its video addresses, starts recording, and shows what the camera
              says about itself, with a link to its own web page.</p>
            <ul class="checks">
              <li>ONVIF discovery, or a camera added by its RTSP or HTTP stream address</li>
              <li>The name and time written on the picture, changed from Wink over ONVIF, Hikvision ISAPI, the Dahua
                HTTP API, or Axis VAPIX</li>
              <li>Every camera's clock set to your household's time zone, and checked again every few hours</li>
            </ul>
          </div>
          <div>{shot('cameras', 'The Wink Cameras page')}</div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="recording">
      <div class="container">
        <div class="section-head">
          <h2>Recording that fits your disk</h2>
          <p>Wink copies video exactly as the camera sends it, in files of one minute, without converting it. That is
            why a small computer keeps up, and why the newest minute appears a minute late.</p>
        </div>
        <div class="grid grid-3">
          {card('record', 'Per-camera modes', 'All day, only on motion, or not at all. The garage can record on motion while the front door records around the clock.')}
          {card('clock', 'Keep what you need', 'Video is kept for 7 days by default. Set a limit in gigabytes, a minimum of free space, or both, and the oldest video goes first.')}
          {card('disk', 'Quiet hours cost less', 'A camera can delete its video without motion after a few hours or a day, and keep the minutes around each event for the full time.')}
        </div>
        <div class="note reveal" style="margin-top:2rem">
          <p>The Storage card on the Home page measures how fast video is actually arriving and tells you whether your
            disk holds the days you asked for. One camera at 4 Mbit/s uses about 43 GB a day; four of them need about
            1.2 TB for a week.</p>
        </div>
      </div>
    </section>

    <section class="section" id="motion">
      <div class="container">
        <div class="split reverse">
          <div>{shot('events', 'Motion events with pictures in the Wink dashboard')}</div>
          <div>
            <h2>Motion you can trust</h2>
            <p>Each camera has a sensitivity and a grid of areas to ignore. Paint over the tree that moves in the wind,
              the busy road, or the neighbour's front door, and Wink stops counting them. Movement has to last about a
              second before it becomes an event, so a passing headlight doesn't wake anything up.</p>
            <p>Each event keeps a picture. The timeline shows every camera's events for the last hour, day, or week,
              and a heatmap shows when your cameras are busiest. Mark events reviewed one at a time, or a page at once,
              and the ones you haven't seen stay red.</p>
            <ul class="checks">
              <li>Optional: a sentence describing each event's picture, from an AI provider you choose. Off unless you
                turn it on.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="footage">
      <div class="container">
        <div class="split">
          <div>
            <h2>Footage and clips</h2>
            <p>Choose a camera, a day, and a moment, and Wink plays it back with the day's events beside the video.
              Drag across the timeline to select a stretch and save it as a clip of up to 60 minutes.</p>
            <p>Clips are kept for 30 days by default, separately from recordings, so the evidence survives after the
              week of video it came from is gone. Download a clip as MP4, or create a public link that anyone can open
              without signing in, until you stop sharing it.</p>
            <ul class="checks">
              <li>Delete the recordings of one camera, one period, or both</li>
              <li>Clips are never deleted to make room for new video</li>
            </ul>
          </div>
          <div>{shot('footage', 'Playing back recordings in Wink')}</div>
        </div>
      </div>
    </section>

    <section class="section" id="live">
      <div class="container">
        <div class="split reverse">
          <div>{shot('live', 'Four live cameras in Wink')}</div>
          <div>
            <h2>Live, on any screen</h2>
            <p>The Live page shows every camera at once in a wall of 1, 4, 9, or 16. Full screen hides everything but the
              video, which makes an old monitor by the front door into a camera wall. Each tile goes straight to that
              camera's recordings.</p>
            <p>Every page refreshes itself on a schedule you choose, from every 15 seconds to never, and remembers your
              choice per page.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="everything-else">
      <div class="container">
        <div class="section-head">
          <h2>Everything else</h2>
          <p>The parts you only notice when they're missing.</p>
        </div>
        <div class="grid grid-3">
          {card('globe', '12 languages', 'English, German, Spanish, French, Italian, Portuguese, Russian, Japanese, Chinese, Arabic, Hindi, and Malay, in the dashboard and the app.')}
          {card('home', 'People', 'Add the people in your household with their own sign-in. Everyone who can sign in can see and do everything; Wink has no roles.')}
          {card('code', 'A REST API', 'Everything the dashboard does is in the API, documented with a Postman collection, so your own scripts can do it too.')}
          {card('lock', 'Sign-in protection', 'Failed sign-ins are limited per visitor, sessions can be ended from the dashboard, and an audit log records who changed what.')}
          {card('activity', 'Monitoring', 'Prometheus, Tempo, Loki, and Grafana dashboards are included for anyone who wants to watch Wink itself.')}
          {card('grid', 'Two compose files away from HTTPS', 'Add one file and a domain name, and Caddy gets and renews a certificate so you can reach Wink from anywhere.')}
        </div>
      </div>
    </section>

    <section class="section" id="not-yet">
      <div class="narrow">
        <h2>Not yet</h2>
        <p>Wink is honest about its age. These are not in version 0.1.0:</p>
        <ul class="checks">
          <li><strong>Alerts.</strong> Next on the list: push notifications to the Wink app for the cameras you
            choose, with quiet hours, plus ntfy and webhooks that go straight from your server.</li>
          <li><strong>Arming and disarming.</strong></li>
          <li><strong>Moving PTZ cameras</strong> from Wink. They record like any other camera.</li>
          <li><strong>Two-way audio.</strong></li>
        </ul>
        <p>Want one of them sooner, or something else entirely? Say so on <a href="{DISCORD}">Discord</a> or in a
          <a href="{REPO}/issues">GitHub issue</a>.</p>
      </div>
    </section>'''

page('features.html', 'Features | Wink', 'Camera discovery, all-day recording, motion events, footage and clips, a live camera wall, 12 languages, and a REST API. Everything Wink does, and what it does not do yet.', features_body)

# ---------------------------------------------------------------- get started
gs_body = f'''    <section class="page-head">
      <div class="narrow">
        <h1>Get started</h1>
        <p>From an empty box to cameras that record all day and that you can watch from home, and from anywhere if
          you want. Plan on about an hour, most of it running cable.</p>
        <ul class="toc">
          <li><a href="#need">What you need</a></li>
          <li><a href="#connect">Connect</a></li>
          <li><a href="#cameras">Prepare the cameras</a></li>
          <li><a href="#install">Install</a></li>
          <li><a href="#add">Add cameras</a></li>
          <li><a href="#away">Away from home</a></li>
          <li><a href="#update">Update</a></li>
        </ul>
      </div>
    </section>

    <section class="prose narrow" style="padding-bottom:4rem">
      <div class="note"><p>Wink is a camera base station, not a security system: it records your cameras but doesn't
        replace an alarm or a monitoring service. It is also alpha software at version 0.1.0.
        The <a href="{REPO}/blob/main/GETTING_STARTED.md">guide in the repository</a> has more detail behind every step.</p></div>

      <h2 id="need">1. What you need</h2>
      <h3>Cameras</h3>
      <p>Look for PoE IP cameras with "ONVIF Profile S" in the specifications. Most cameras from Reolink, Amcrest,
        Hikvision, Dahua, Axis, Hanwha, FLIR and Lorex, and Uniview have it, and Wink finds them by itself. A camera
        without ONVIF works too if it has an RTSP or HTTP stream address, which you enter yourself.</p>
      <p>Set the cameras to H.264 if they offer it. H.265 records fine but doesn't play in every browser. Cameras that
        only work with their own cloud app, which means most battery and Wi-Fi cameras, can't be added.</p>

      <h3>A PoE switch</h3>
      <p>Power over Ethernet sends power and network over one cable, so each camera needs one cable and no outlet. You
        need one PoE port per camera and a switch whose "PoE budget" covers all of them with 20% to spare:</p>
      <div class="table-wrap"><table>
        <thead><tr><th>Camera</th><th>Usually needs</th><th>Standard</th></tr></thead>
        <tbody>
          <tr><td>Fixed bullet or dome</td><td>4 to 8 W, up to 12 W at night with infrared</td><td>802.3af (PoE)</td></tr>
          <tr><td>With a heater, spotlight, or zoom</td><td>13 to 25 W</td><td>802.3at (PoE+)</td></tr>
          <tr><td>PTZ (pan, tilt, zoom)</td><td>25 to 60 W</td><td>802.3at or 802.3bt (PoE++)</td></tr>
        </tbody>
      </table></div>
      <p>Four dome cameras at 8 W need 32 W, so a 60 W switch is comfortable. An NVR with PoE ports is not a switch: the
        cameras behind it usually can't be reached from the rest of the network.</p>

      <h3>A computer that stays on</h3>
      <p>Any 64-bit computer that runs Docker: a mini PC, an old laptop, a NAS, or a Raspberry Pi 5. Linux is the best
        choice; Windows and macOS work with Docker Desktop. 4 GB of memory covers a few cameras. Connect it with a
        cable, because Wi-Fi is too slow and unreliable for several video streams.</p>
      <p>The disk decides how many days you keep:</p>
      <div class="table-wrap"><table>
        <thead><tr><th>Cameras at 4 Mbit/s</th><th>7 days</th><th>30 days</th></tr></thead>
        <tbody>
          <tr><td>2</td><td>600 GB</td><td>2.6 TB</td></tr>
          <tr><td>4</td><td>1.2 TB</td><td>5.2 TB</td></tr>
          <tr><td>8</td><td>2.4 TB</td><td>10.4 TB</td></tr>
        </tbody>
      </table></div>
      <p>A disk made for video recording, such as WD Purple or Seagate SkyHawk, lasts longest under constant writing. A
        small UPS for the computer, the switch, and the router keeps recording through a power cut, which is exactly
        when it matters.</p>

      <h2 id="connect">2. Connect everything</h2>
      <p>Plug the switch's uplink port into your router, each camera into a PoE port, and the Wink computer into the
        router or the switch. Then, in your router, find the cameras and the Wink computer in the list of connected
        devices and reserve their addresses (often called DHCP reservation or a static lease), so they never change.</p>

      <h2 id="cameras">3. Prepare the cameras</h2>
      <p>Open each camera's address in a browser and:</p>
      <ol>
        <li>Set a strong password for the admin user. Never keep the factory one.</li>
        <li>Turn on ONVIF if it is a separate setting. Some cameras want a separate ONVIF user; create one and use it in Wink.</li>
        <li>Set the main stream to H.264, 15 to 20 frames per second, and 2 to 6 Mbit/s.</li>
        <li>Optional: turn off the camera's cloud service and UPnP if Wink is all you'll use.</li>
      </ol>

      <h2 id="install">4. Install Docker and Wink</h2>
      <p>On Linux:</p>
      {code("""curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER      # sign out and in again afterwards
docker compose version             # must print version 2 or later""")}
      <p>On Windows or macOS, install <a href="https://docs.docker.com/get-docker/">Docker Desktop</a> and turn on "Start
        Docker Desktop when you sign in". On macOS, allow Docker to find devices on the local network when it asks.</p>
      <p>Then make a folder for Wink on the disk where the video should go, and start it:</p>
      {INSTALL}
      <p>After a minute, <code>docker compose ps</code> should show both containers as healthy. Everything Wink keeps
        lives in that folder: <code>data</code> for settings and the database, <code>media</code> for video and
        pictures, and <code>logs</code>. Docker starts Wink again after a restart.</p>
      <p>To put video on another disk, create a file named <code>.env</code> next to <code>compose.yaml</code> before the
        first start, with a line such as <code>WINK_MEDIA_PATH=/mnt/cameras</code>.</p>

      <h2 id="add">5. Sign in and add the cameras</h2>
      <ol>
        <li>Open the dashboard at the network address of the Wink computer, such as <code>http://192.168.1.10:8801</code>.
          Wink learns from that address which network to search.</li>
        <li>Sign in as <code>admin@wink</code> with the password <code>password</code>, then change it at once: click your
          name at the top, then Change password.</li>
        <li>Open Cameras. Within a minute or two your cameras appear as new. Press Set up, give each a name, and enter
          the user name and password you set on the camera.</li>
      </ol>
      <p>A camera that doesn't appear usually has ONVIF turned off, or sits on another network. Add that network under
        Cameras, such as <code>192.168.20.0/24</code>, or add the camera by its stream address.</p>
      <p>No cameras yet? The <a href="{REPO}/tree/main/docker/demo">demo</a> runs Wink with four simulated cameras,
        the same ones in the screenshots on this site.</p>

      <h2 id="away">6. Watch from away from home</h2>
      <p>Anyone on the internet can try to sign in to an address that is open to the internet, and everyone who signs
        in can see every camera. So before anything else, use a long password that you use nowhere else.</p>
      <div class="table-wrap"><table>
        <thead><tr><th></th><th>Good for</th><th>Open ports</th></tr></thead>
        <tbody>
          <tr><td><strong>VPN</strong> (recommended)</td><td>You and your family, on devices where you can install an app</td><td>None, or one for the VPN</td></tr>
          <tr><td><strong>HTTPS with port forwarding</strong></td><td>Any browser, without an app</td><td>80 and 443</td></tr>
        </tbody>
      </table></div>
      <p>With a VPN, strangers never even reach the sign-in page. Many routers have WireGuard or OpenVPN built in, and
        <a href="https://tailscale.com/download">Tailscale</a> works without touching the router: install it on the Wink
        computer and your phone, and open the Wink computer's Tailscale address on port 8801.</p>
      <p>For HTTPS, Wink includes <code>compose.https.yaml</code>, which adds Caddy to get and renew a free certificate
        for a domain name you point at your home. Never forward port 8801 or 8800 directly. The
        <a href="{REPO}#reach-wink-from-the-internet">README</a> has the step-by-step, including the firewall and what to
        do when your provider shares one public address between customers.</p>

      <h2 id="update">7. Keep it up to date</h2>
      <p>In the Wink folder:</p>
      {code("""docker compose pull
docker compose up -d""")}
      <p>Your settings, cameras, and video stay where they are. The <a href="{REPO}/blob/main/CHANGELOG.md">changelog</a>
        says what changed.</p>
    </section>'''

page('get-started.html', 'Get started | Wink', 'Cameras, a PoE switch, a computer, and three commands. Set up Wink, add your cameras, and watch them from home or away.', gs_body)

# ---------------------------------------------------------------- app
app_body = f'''    <section class="page-head">
      <div class="container">
        <div class="split">
          <div>
            <h1>The Wink app</h1>
            <p>For iPhone, iPad, and Android. It talks to your own Wink server and nothing else: no account with us, no
              cloud in between, no tracking.</p>
            <p>On the App Store as <strong>Wink Base Station</strong>, free, for iPhone and iPad. The Android app is on
              its way to Google Play; until then you can build it yourself from
              <a href="{REPO}/tree/main/src/Wink.Mobile">the source</a>.</p>
            {store_badges()}
          </div>
          <div class="phones">
            <img src="assets/app/live.jpg" alt="Four live cameras in the Wink app" width="600" height="1303">
            <img src="assets/app/recordings.jpg" alt="Today's recordings with a timeline in the Wink app" width="600" height="1303">
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="grid grid-3">
          {card('grid', 'Live', 'Every camera at once, and a full-screen wall in landscape that you can arrange in rows and columns.')}
          {card('history', 'Recordings', "Any day of any camera, with a timeline that marks the motion. Start here, end there, and it's a clip.")}
          {card('scissors', 'Clips and links', 'Save a clip to your photos, share the video, or send a link that plays without signing in until you stop sharing.')}
          {card('activity', 'Events', 'Motion from every camera with a picture of each, the heatmap of the busy hours, and one tap to mark them reviewed.')}
          {card('lock', 'Screen lock', 'Put the app behind Face ID, Touch ID, a fingerprint, or your passcode. The app only learns whether the check passed.')}
          {card('disk', 'Your server at a glance', 'Space used and free, and how much the video needs for the days you keep.')}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="split reverse">
          <div class="phones">
            <img src="assets/app/events.jpg" alt="Motion events with pictures in the Wink app" width="600" height="1303" loading="lazy">
            <img src="assets/app/dark-camera.jpg" alt="One camera in the Wink app in dark mode" width="600" height="1303" loading="lazy">
          </div>
          <div>
            <h2>Connecting</h2>
            <p>On the sign-in screen, enter the address of your Wink dashboard. At home that's its network address, such
              as <code>http://192.168.1.10:8801</code>. Away from home, use your VPN or the HTTPS address you set up; see
              <a href="get-started.html#away">watching from away</a>.</p>
            <p>The app keeps the server address, your email address, and a sign-in token in the phone's secure storage,
              and removes them when you sign out. On iPhone it asks for access to your local network, because that is
              where your Wink server usually lives.</p>
            <ul class="checks">
              <li>12 languages, and dark mode that follows the phone</li>
              <li>No ads, analytics, or crash reporting</li>
              <li>The same server, the same people, the same cameras as the dashboard</li>
            </ul>
          </div>
        </div>
      </div>
    </section>'''

page('app.html', 'The Wink app for iPhone, iPad, and Android | Wink', 'Watch live, play back recordings, save and share clips, and review motion from your phone. The Wink app connects only to your own Wink server.', app_body)

# ---------------------------------------------------------------- privacy
privacy_body = f'''    <section class="page-head">
      <div class="narrow">
        <h1>Privacy policy</h1>
        <p>Last updated: 2026-12-14</p>
      </div>
    </section>
    <section class="prose narrow" style="padding-bottom:4rem">
      <p>This policy covers Wink: the Wink server and dashboard, the Wink apps for iPhone, iPad, and Android, and the Wink notification relay. Wink is made by Lattice AI, LLC ("we").</p>
      <h2>The short version</h2>
      <p>Wink runs on a computer that you own. Your video, your recordings, and your account stay on that computer, and we cannot see your cameras, your video, or your account.</p>
      <p>There is one service of ours that your Wink server can use: the Wink relay, which delivers alerts to the Wink app on your phone. It is off until someone in your household turns it on in the dashboard. When it is on, each alert passes through it as a short text, such as "Motion at Driveway". The relay never receives pictures or video, and it does not keep the text.</p>
      <h2>What the apps keep on your phone</h2>
      <ul>
        <li>The address of your Wink server, your email address, and a sign-in token, in the phone's secure storage (the iOS Keychain or the Android Keystore). They are used to connect to your server and are removed when you sign out.</li>
        <li>Your choices in the app, such as the language, the theme, the screen lock, and the layout of the full-screen camera view.</li>
        <li>When alerts are on, the ID that your Wink server gave this phone, so that the app can change its alert settings.</li>
      </ul>
      <p>The apps do not contain advertising, analytics, or crash-reporting software, and they do not track you.</p>
      <h2>What the apps send, and where</h2>
      <p>The apps send data only to the Wink server whose address you enter: your email address and password when you sign in, and the requests that show your cameras, recordings, clips, and events. That server is yours. What it stores is described in the README of the Wink project, and you control it.</p>
      <p>When you turn on alerts in the app, it also gets a push token for this phone from Expo's push service, and sends that token to your Wink server with the phone's name, the app's version, and the app's language. Your server writes the alerts in that language.</p>
      <p>When you choose to, the apps also:</p>
      <ul>
        <li>save a clip to your photos. The apps can add to your photos but cannot read them.</li>
        <li>share a clip, or a link to it, with the people and apps you pick in the phone's share sheet.</li>
        <li>open a link to the Wink project on GitHub or to its Discord community in your browser. Those sites have their own privacy policies.</li>
      </ul>
      <h2 id="relay">Alerts and the Wink relay</h2>
      <p>An iPhone or an Android phone shows an alert from an app only when it comes through Apple's or Google's push service, and only the publisher of the app can send through them for the Wink app. That is why alerts in the Wink app go through the Wink relay, which we run at <code>relay.usewink.net</code>. The relay is off by default. Until someone who can sign in to your dashboard turns it on, your Wink server sends it nothing.</p>
      <p>When the relay is on, it receives from your Wink server:</p>
      <ul>
        <li>the push token of each phone that turned on alerts</li>
        <li>the text of each alert, such as "Motion at Driveway"</li>
        <li>the IDs of the event and the camera that the alert is about, and whether it is about motion, a camera going offline or coming back, or a test</li>
        <li>the internet address your server calls from</li>
        <li>a name and version number for your server, such as "Wink 0.1.0"</li>
      </ul>
      <p>The relay keeps the push tokens, encrypted, until the phone is removed or your server tells the relay to forget it. It keeps the address and the name and version with your server's record until then too. It keeps a record of each alert it passed on (which phone, and whether Apple or Google accepted it) for 7 days. It never stores the text of an alert or the IDs in it: not in its database, not in its logs.</p>
      <p>From the relay, the alert goes to Expo's push service, run by 650 Industries, Inc., and from there to Apple (Apple Push Notification service) or Google (Firebase Cloud Messaging), which deliver it to the phone. Expo, Apple, and Google see the push token, the text of the alert, and the IDs in it, as they do for any app's notifications, and their own privacy policies apply. None of them, and not the relay, receive pictures, video, recordings, your cameras' addresses or passwords, your email address or password, or your street address. Like any internet address, the one your server calls from can show roughly where it is.</p>
      <p>Your household can keep camera names out of alerts, so they say "Motion detected" instead of "Motion at Driveway". That setting is in the dashboard, under Settings, then Alerts.</p>
      <p>Wink can also send alerts to ntfy, a separate notification app, or to a web address of your own (a webhook). Those go straight from your Wink server to the place you set up, and do not pass through the relay or through us. An ntfy server that you do not run yourself, such as ntfy.sh, receives the alert under its own privacy policy.</p>
      <p>The code of the relay is public, in the Wink project on GitHub, so anyone can check what it keeps.</p>
      <h2>Notifications permission</h2>
      <p>The app asks for permission to show notifications only when you turn on alerts, in More, then Alerts, and it says first what your phone is about to ask. It never asks when it starts. If you say no, the app works as before and gets no alerts. You can change your answer at any time in the phone's settings, and the Alerts screen has a button that opens them.</p>
      <h2 id="delete">Deleting your data</h2>
      <p>Your video, recordings, events, and account are on your own Wink server, and you delete them there, in the dashboard. We have none of them.</p>
      <p>The only data about you that we hold is at the Wink relay, and only when your household has turned it on: the push token of each phone that gets alerts, your server's internet address, name, and version, and a 7-day record of the alerts it passed on. To delete it:</p>
      <ol>
        <li><strong>One phone.</strong> In the app, open More, then Alerts, and tap "Turn off alerts on this device", or sign out of the app. Turning off notifications for Wink in the phone's settings does the same the next time the app opens. Your Wink server then tells the relay to delete that phone's push token.</li>
        <li><strong>Any phone of your household.</strong> In the dashboard, open Alerts, then Phones, and remove the phone.</li>
        <li><strong>Everything of your household.</strong> In the dashboard, open Settings, then Alerts, and use "Forget this server at the relay". The relay deletes your server's record and every push token of your household at once. Turning the relay off only stops alerts: the push tokens stay, so that alerts work again when it is turned back on.</li>
        <li><strong>By email.</strong> Write to <a href="mailto:hello@latticetech.ai">hello@latticetech.ai</a>. We will delete what the relay holds for your server, and tell you when it is done.</li>
      </ol>
      <p>Records of past alerts are deleted after 7 days in any case. Backups of the relay are kept for 7 days, and then deleted.</p>
      <h2>Face ID, Touch ID, and fingerprints</h2>
      <p>When you turn on the screen lock, the phone checks your face, finger, or passcode. The apps only learn whether the check passed. Your face and fingerprint data never leave the phone's secure hardware.</p>
      <h2>Public links to clips</h2>
      <p>If you create a public link to a clip, anyone who has the link can watch and download that clip from your server without signing in, until you stop sharing it or the clip is deleted. Share links only with people you trust.</p>
      <h2>Local network</h2>
      <p>On iPhone and iPad, the app asks for access to your local network, because your Wink server is usually on it. The app uses that access only to connect to the server address you enter.</p>
      <h2>Children</h2>
      <p>Wink is not directed to children, and we do not knowingly collect any data from children.</p>
      <h2>This website</h2>
      <p>usewink.net is a static site hosted on GitHub Pages. It has no analytics, no cookies, and no third-party scripts
        or fonts. Your browser remembers whether you chose the light or the dark theme, and that choice never leaves
        your browser. GitHub, as the host, receives the usual request details, such as your IP address, under
        <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">its own
        privacy statement</a>.</p>
      <h2>Changes</h2>
      <p>We will post changes to this policy on this page and update the date at the top.</p>
      <h2>Contact</h2>
      <p>Lattice AI, LLC, <a href="mailto:hello@latticetech.ai">hello@latticetech.ai</a></p>
    </section>'''

page('privacy.html', 'Privacy policy | Wink', 'Wink runs on a computer you own. Your video, recordings, and account stay there. What the Wink apps keep, what they send, what the alert relay sees, and how to delete it.', privacy_body)

# ---------------------------------------------------------------- support
support_body = f'''    <section class="page-head">
      <div class="container">
        <h1>Support</h1>
        <p>Wink is built in the open, and so is its help. Most questions are answered faster on Discord than anywhere else.</p>
      </div>
    </section>
    <section class="section" style="padding-top:1rem">
      <div class="container">
        <div class="grid grid-3">
          <div class="card"><div class="icon">{I['chat']}</div><h3>Ask on Discord</h3>
            <p>Setup questions, camera compatibility, and what other people are running. <a href="{DISCORD}">Join the Wink Discord</a>.</p></div>
          <div class="card"><div class="icon">{I['bug']}</div><h3>Report a problem</h3>
            <p>Something broken or missing? <a href="{REPO}/issues">Open a GitHub issue</a> with your Wink version, your
              camera's make and model, and what you expected.</p></div>
          <div class="card"><div class="icon">{I['mail']}</div><h3>Email</h3>
            <p>For privacy questions and anything about the app store listings:
              <a href="mailto:hello@latticetech.ai">hello@latticetech.ai</a>.</p></div>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="narrow faq">
        <h2>Common problems</h2>
        <details>
          <summary>My cameras don't appear</summary>
          <p>Wink searches the network you opened the dashboard on, so open it at the Wink computer's network address
            rather than <code>127.0.0.1</code> or a name. Check that ONVIF is turned on in the camera. If the cameras are on
            another network or VLAN, add it under Cameras. You can always add a camera by its RTSP address.</p>
        </details>
        <details>
          <summary>A camera is listed but shows no video</summary>
          <p>Sign in to it: open the camera in Wink and enter the user name and password you set on the camera itself.
            Some cameras need a separate ONVIF user.</p>
        </details>
        <details>
          <summary>Video plays in one browser and not another</summary>
          <p>The camera is probably sending H.265. Switch its main stream to H.264 in the camera's own settings.</p>
        </details>
        <details>
          <summary>It works at home but not from outside</summary>
          <p>Compare the WAN address in your router with what <code>curl -4 https://ifconfig.me</code> prints. If they
            differ, your provider shares one address between customers and port forwarding can't work; use Tailscale or
            ask for a public address.</p>
        </details>
        <details>
          <summary>I forgot the admin password</summary>
          <p>Another person with a Wink sign-in can set a new one under People. If nobody can sign in,
            <code>docker/factory/reset.sh</code> starts over, which deletes users, cameras, and video, so ask on Discord
            first.</p>
        </details>
        <details>
          <summary>How do I delete my data from the app?</summary>
          <p>Sign out: the app removes the server address, your email address, and the sign-in token from the phone.
            Your account itself lives on your Wink server, where the person who runs it can remove it under People. We
            hold no account to delete.</p>
        </details>
      </div>
    </section>'''

page('support.html', 'Support | Wink', 'Get help with Wink: Discord, GitHub issues, email, and answers to the most common setup problems.', support_body)

# ---------------------------------------------------------------- 404
nf_body = '''    <section class="hero">
      <div class="narrow">
        <h1>Nothing recorded here</h1>
        <p class="lede">The page you were looking for doesn't exist, or it moved.</p>
        <div class="button-row" style="justify-content:center">
          <a class="button button-primary" href="/">Go to the home page</a>
          <a class="button button-secondary" href="/support.html">Get help</a>
        </div>
      </div>
    </section>'''
page('404.html', 'Page not found | Wink', 'This page does not exist.', nf_body, path='404.html')

# ---------------------------------------------------------------- sitemap, robots
pages = ['', 'features.html', 'get-started.html', 'app.html', 'privacy.html', 'support.html']
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        f.write(f'  <url><loc>{SITE}/{p}</loc><lastmod>{DATE}</lastmod></url>\n')
    f.write('</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
