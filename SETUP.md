# Setup

## Publish
1. On github.com create a **public** repository named `brij-ptl`. Do not add a README.
2. In this folder run:

```bash
git init -b main
git add .
git commit -m "Add profile README"
git remote add origin https://github.com/brij-ptl/brij-ptl.git
git push -u origin main
```

3. Open the **Actions** tab and wait for `contribution-animation` to finish. The bottom image stays broken until then.
4. Check the profile on a laptop and a phone, in light and dark mode.

## Update
- Text: edit `README.md`.
- Hero text: edit `NAME`, `LINE1`, `LINE2` in `scripts/build_hero.py`, then run:

```bash
pip install fonttools
npm i @fontsource/space-grotesk@5.1.0
python scripts/build_hero.py
```

## Rules to keep it honest
- Move a tool out of "Exploring next" only when a public repo uses it.
- Add a metric only with the dataset, split method and code that produced it.

## Website
```bash
cd site
npm install
npm run dev      # local preview
npm run build    # production check
```
Before pushing: repo **Settings → Pages → Source → GitHub Actions**. Commit `site/package-lock.json` (the workflow needs it).
The site will be at https://brij-ptl.github.io/brij-ptl/. No environment variables are needed.
