# Emon Sarker

My personal website: https://kawsermahmudemon.vercel.app

It is plain HTML, CSS and JavaScript with no framework. The cloth on every page is drawn thread by thread by a small loom in `js/loom.js`.

## Change the text

1. Edit `tools/content.py` (projects, journey, writing, contact) or `tools/certificates.py`. Texts in `content.py` are pairs: English, then Bangla.
2. Run `python3 tools/build.py`. It needs ImageMagick for certificate pictures.
3. Commit and push. Vercel publishes `main` by itself.

## Folders

- `assets/photos` photos used on the page
- `images/eca` original certificates, with web copies in `images/eca/view`
- `tools` the page builder. It is not published.

The earlier version of this site is kept in the `old-portfolio-backup` branch.

The Anek typeface is by Ek Type, under the SIL Open Font License (`assets/anek-LICENSE.txt`).
