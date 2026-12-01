# PrintCraft AI Studio PRO
Static, dependency-free browser prototype. The AI name is branding; no neural inference is implemented.

## Run locally
Run `python -m http.server 8000` in this directory and open http://localhost:8000. Do not open via file:// because the worker requires HTTP.

## GitHub Pages
Create a repository, upload the contents of this folder (including hidden .github), push to main. In Settings > Pages choose GitHub Actions. Run the Deploy GitHub Pages workflow if needed. The deployment job reports the URL.

## Cloudflare Pages
Create a Pages project, connect the GitHub repository, select main, framework preset None, leave build command empty, output directory `.`. Deploy. Alternatively direct-upload the static files. No secrets, server or database required.

## Usage
Open PNG/JPEG/WebP/BMP. Choose color vector, monochrome or raster. For barcode/text protection specify a rectangle in original pixel coordinates; its PNG crop is embedded unchanged in the SVG, so the output is hybrid rather than fully vector. Set print dimensions before processing. Reprocess after changing dimensions/settings. SVG uses physical dimensions and preserves aspect ratio. PNG export is lossless with pHYs metadata. EAN validation checks digits only. The raster safety limit is 100 MP / 32767 pixels per side; complex vector inputs can exhaust browser memory. Cancel terminates the vector worker. No arbitrary output byte cap is imposed.

## Limitations
Color quantization changes colors; alpha is thresholded for vectorization. Independent color contours may show seams. Cubic curves are heuristic and do not guarantee font accuracy. No OCR, neural AI, barcode scanning, PDF/EPS/TIFF, CMYK or ICC handling. Original raster details cannot be recovered by resizing. Check output in Illustrator and physically scan barcodes before printing. Browser end-to-end and Illustrator tests have not been performed. Node tests cover synthetic contours, holes, region exclusion and checksum only.

## Test
`node test.cjs`
