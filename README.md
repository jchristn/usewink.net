<p align="center">
  <img src="assets/logo-light.png" alt="Wink" width="300">
</p>

# usewink.net

Website for [Wink](https://github.com/jchristn/Wink) v0.1.0, a home security base station for PoE cameras: it finds the
cameras on your network, records them all day on a computer you own, and lets you look back at any of them from a browser
or a phone. Hosted on GitHub Pages at **[usewink.net](https://usewink.net)**.

## Development

Plain static site, like the other sites in this family: no build step, framework, or runtime dependencies. Open
`index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000.

The pages are written by `build.py` (Python 3, standard library only), so that the header, footer, and head tags stay the
same on every page. Edit `build.py`, run `python3 build.py`, and commit both the script and the HTML it writes. It refuses
to write a page that contains an em dash, an en dash, or `localhost`. When the Android app is live on Google Play, set
`GOOGLE_PLAY` at the top to the listing URL and run it again: the Google Play badge appears next to the App Store one.

## Files

- `index.html`: home page (hero, what Wink does, a tabbed tour of the dashboard, privacy, cameras, the app, install, FAQ)
- `features.html`, `get-started.html`, `app.html`, `support.html`: inner pages linked from the header
- `privacy.html`: the privacy policy, the same text as `PRIVACY.md` in the Wink repository plus a section on this website.
  The app store listings link here, so change both together.
- `404.html`: not-found page; its links are root-relative because GitHub Pages serves it at any path
- `styles.css`: styling in the Wink brand palette, with light and dark themes on `data-theme`
- `script.js`: theme toggle (follows the system until you pick one), mobile menu, sticky header, screenshot tabs, copy
  buttons, and scroll reveals (skipped under `prefers-reduced-motion`)
- `sitemap.xml`, `robots.txt`: search engine files; add new pages to the sitemap
- `assets/`: logos and icons from the Wink repository's `assets/brand`; `screens/` are dashboard screenshots in light and
  dark, taken from the demo in `docker/demo` (four simulated cameras, so no real home appears) at 1440 by 900 and scaled
  to 1600 wide; `app/` are the App Store screenshots from `src/Wink.Mobile/store/ios-6.9`; `og-image.png` is the 1200 by
  630 link preview
- `assets/badge-app-store.svg` and `assets/badge-google-play.png`: the official store badges, unaltered except that the
  Google badge's transparent margin was trimmed. The Google Play badge is not shown until the Android app is listed.
- `CNAME`: GitHub Pages custom domain (`usewink.net`)

Every page repeats the same header, footer, and head tags (canonical URL, Open Graph, Twitter card), written by `build.py`.
The home page carries the JSON-LD.

## Deployment

Pushing to `main` deploys through GitHub Pages (branch `main`, folder `/`). Product facts come from the Wink repository's
`README.md`, `GETTING_STARTED.md`, `PRIVACY.md`, and `CHANGELOG.md`; update the pages when those change. The site has no
analytics, cookies, or third-party scripts or fonts.

Writing rules: no em dashes, and loopback addresses are written as `127.0.0.1`.
