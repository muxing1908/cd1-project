# cd1-project

This repository contains local automation scripts and reference assets for a Haimeng ecommerce video workflow. The current files focus on three kinds of work:

- driving the Haimeng page with Playwright or `pyautogui`
- preparing product images for a 9:16 video format
- capturing screenshots and reference frames during manual testing

## Repository contents

- `automate_haimeng.js`: opens Kuaishou search results and the Haimeng workbench with Playwright
- `upload_product_and_reference.py`: uploads a prepared product image and fills the reference video URL
- `make_vertical_product_image.py`: converts a source product image into a 1080x1920 composition
- `capture_*.py`: saves frame screenshots from reference videos
- `click_*.py`, `paste_*.py`, `replace_*.py`, `scroll_*.py`: small UI automation helpers for repeated manual actions
- `*.png`, `*.jpg`: screenshots and image assets captured during testing
- `ref_url.txt`: current reference video URL used by the workflow

## Dependencies

Node.js dependency:

- `playwright`

Python packages used by the scripts:

- `pyautogui`
- `Pillow`

## Install

```bash
npm install
pip install pyautogui pillow
```

Playwright may also require its browser setup on a new machine:

```bash
npx playwright install
```

## Typical workflow

1. Prepare a 9:16 product image with `make_vertical_product_image.py`.
2. Update the product path or reference URL in the relevant script if your local files changed.
3. Open Haimeng in Edge or run the Playwright helper.
4. Use the small `pyautogui` scripts to upload files, paste links, or click repeated UI targets.
5. Keep screenshots in the repository only when they are useful as references or debugging records.

## Notes

- Many scripts use hard-coded local Windows paths and screen coordinates.
- On a new computer, you will likely need to update those paths and click positions before the scripts work correctly.
- `node_modules/` and `edge-profile-copy/` are ignored in Git.
