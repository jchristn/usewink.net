# usewink.net

Website for [Wink](https://github.com/jchristn/Wink), a home security base station for PoE cameras. Hosted on GitHub Pages
at **[usewink.net](https://usewink.net)**.

## Development

Plain static site: no build step, framework, or runtime dependencies. Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000.

## Deployment

Pushing to `main` deploys through GitHub Pages (branch `main`, folder `/`). `CNAME` holds the custom domain.

Writing rules: no em dashes, and loopback addresses are written as `127.0.0.1`.
