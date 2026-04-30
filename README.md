# cd1-project

This repository stores Haimeng ecommerce video helper scripts, test screenshots, and reference assets in a simpler layout.

## Folder layout

- `assets/images/`: prepared image assets used by the workflow
- `assets/misc/`: other local files worth keeping but not part of the main flow
- `assets/references/`: reference URL text files
- `assets/screenshots/`: screenshots and captured frames
- `project_config.py`: the main file to update after moving to a new computer
- `script_helpers.py`: shared screenshot and window helper functions
- `*.py`, `*.js`, `*.ps1`: automation scripts

## Change First On A New Computer

Open [project_config.py](/D:/cd%201/project_config.py) and check these values:

- `SOURCE_PRODUCT_IMAGE_PATH`: your original product image location
- `PREPARED_PRODUCT_IMAGE_PATH`: the generated 9:16 image inside this repo
- `REFERENCE_URL_PATH`: the reference video link file
- `EDGE_USER_DATA_DIR`: your local Edge profile directory

Most scripts now read shared paths from this file, so future setup should mostly happen in one place.

## Main Scripts

- `make_vertical_product_image.py`: turns the source product image into `assets/images/product_9x16.jpg`
- `upload_product_and_reference.py`: uploads the prepared product image and fills the reference URL
- `fill_haimeng_inputs.py`: opens Haimeng, pastes the reference, and uploads the product image
- `open_haimeng_in_active_edge.py`: opens the Haimeng workbench in the active Edge window
- `open_kuaishou_search.py`: opens the Kuaishou search page used in this workflow
- `automate_haimeng.js`: Playwright helper for opening Kuaishou and Haimeng

## Install

Node.js:

```bash
npm install
npx playwright install
```

Python:

```bash
pip install -r requirements.txt
```

## Typical Workflow

1. Update [project_config.py](/D:/cd%201/project_config.py) if your product image path changed.
2. Put or generate the prepared image in `assets/images/`.
3. Update `assets/references/ref_url.txt` with the current reference video link.
4. Run a helper script to open Haimeng or Kuaishou.
5. Run the small upload or paste scripts as needed.
6. Check the result screenshots in `assets/screenshots/`.

## Notes

- Many `pyautogui` scripts still use fixed screen coordinates, so you may need to adjust clicks if your browser size or screen resolution changes.
- The scripts are now less dependent on the old `D:\cd 1` path, but they still assume a Windows desktop setup.
- `node_modules/` and `edge-profile-copy/` are ignored in Git.
