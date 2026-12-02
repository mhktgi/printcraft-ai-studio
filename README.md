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

V2 image tools: choose Image Enhancement Studio for brightness, contrast, saturation, warmth, grayscale, inversion, near-white removal, basic smoothing/sharpening, crop, rotate and flip. Upscale factor overrides print pixel dimensions; PNG PPI metadata uses selected PPI. Protected rectangle excludes color/filter adjustments, but crop/rotation/resizing still affect geometry. Upscaling uses browser interpolation, not neural AI. Browser end-to-end testing pending.

## Mobile PWA
Upload all root files to GitHub Pages. Open HTTPS site on Android Chrome and use Install app or Add to Home screen. On iOS Safari use Share > Add to Home Screen. Offline use requires initial successful caching. Mobile memory limits vary. Browser/device installation not tested.

## Universal deployment
Upload all files in this directory to the repository root. GitHub Pages: main / (root). Cloudflare Pages: no build command, output directory . . Android Chrome and iOS Safari support home-screen installation subject to browser support. Desktop browsers can use the site directly. Device memory limits apply.

V5: responsive illustrated hero, quick tool navigation, drag and drop, animated UI with reduced-motion support.

## V6
Light/dark studio navigation and illustrative pricing. Prices are sample USD values from the reference; annual totals have no discount. No checkout, authentication, subscription enforcement or credit ledger. Existing local processing engine unchanged.

## V7 enhancement update
Auto Enhance, Print clarity, Gentle portrait and Reset presets. Adaptive luminance stretch, separate edge-aware smoothing and thresholded sharpening. Original-size output is the default; select a larger factor or custom print size if required. This is classical processing, not neural super-resolution. Review text and barcode fidelity before printing. Pricing remains a preview.

## V8 Professional Print Edition
After panel resolution presets use the long edge, preserving aspect ratio. Custom print size uses cm and target PPI. Raster limit remains 100 MP / 32767 pixels per side; oversized choices show a warning and cannot be exported. PNG embeds effective PPI based on selected physical dimensions. Compare overlay is for uncropped artwork; cropped/rotated results may not align. SVG remains RGB and may contain protected raster regions. No CMYK, PDF/X, TIFF, bleed generation, neural AI or tiled export. Pricing remains a preview. Browser and physical print testing required.

## V8.1 print enhancement update
Dedicated Enhance Image for Printing tool and three one-click presets. Safe and label presets avoid global color/contrast changes; photo preset adds moderate contrast and saturation. All are classical filters, not AI. Protected rectangles still exclude filtering; resampling can change pixels. Existing long-edge output choices and browser limit remain. No browser or physical print validation performed.

## V8.2 update
Visible version marker; new service worker cache, immediate activation and fresh network requests. Upload all files to repository root. If an old page remains, use Ctrl+Shift+R or clear site data. Existing processing engine unchanged.

V8.3: replaces single-scale RGB sharpening with bounded multi-scale luminance detail enhancement, neutral color presets, larger previews and versioned scripts. Classical processing, not neural super-resolution. Test on original photographs; missing detail cannot be recovered reliably. Browser and physical print tests pending.

## V9 neural edition
GitHub Pages serves the traditional tools only. AI is explicitly unavailable there; no fake AI fallback. To run real AI locally, install Python 3 and `python -m pip install Pillow`, obtain the official Real-ESRGAN NCNN Vulkan release from https://github.com/xinntao/Real-ESRGAN/releases (appropriate OS), extract executable and models, set REALESRGAN_EXE to its absolute path (including .exe on Windows) and REALESRGAN_MODELS to models directory. Run `python local_server.py` and open http://127.0.0.1:8765. Vulkan-compatible hardware/drivers required. Model and runtime not bundled. Check upstream licenses before commercial distribution. The server is loopback-only, not a production SaaS backend. AI uses 4x neural reconstruction, then resizes to selected output; no guarantee of original details. Input max 6.25 MP, 30 MB; output max 100 MP. Text/barcode/transparent art should use traditional modes. AI cancellation stops browser waiting, not the server subprocess. Neural inference and browser end-to-end not tested here. Pricing remains illustrative. No payment or CMYK support.

## V9.1 Premium UI
Equal-height responsive tool cards, distinct locally bundled SVG illustrations, reduced-motion-aware hover animation, and stage-based progress. Percentages indicate workflow milestones, not measured neural inference completion; unknown-duration operations use an indeterminate bar. Existing neural backend requirements and print limits remain unchanged.

## V9.3 people-free visual edition
Seven equal-size tool cards with local, people-free sample images; architecture photo supplied by user and original illustrative graphics. Sample comparisons are illustrative, not verified neural outputs. Tool-specific example disappears on upload. All V9.1 processing and local AI setup requirements remain. No new neural model, payment, CMYK or oversized export support.
