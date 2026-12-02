# Image brief: HABBAA new products (Amazon.sa), batch drive/b1

You make the AI photo set for the products assigned to you. Quality bar is strict: the owner will NOT review before publishing, and Amazon customers must receive exactly what the images show.

## Inputs
- Reference crops (real warehouse phone photos): /home/claude/habbaa-product-images/drive/b1/ref/<KEY>.jpg
  Public URL of each (for Magnific import): https://raw.githubusercontent.com/beljumlahGithub/habbaa-product-images/main/drive/b1/ref/<KEY>.jpg
- Full original photos, if you need another angle: /home/claude/habbaa-product-images/drive/b1/src/NN_*.jpg

## Output (per SKU in your list)
Save to /home/claude/habbaa-product-images/drive/b1/ai/<SKU>_<n>.jpg, square, 2000x2000 JPEG (quality 92). Resize/pad with PIL yourself.
- `<SKU>_1.jpg` MAIN image: product only, on a pure white background (RGB 255,255,255 at the edges; verify with numpy that the border pixels are >= 250), product fills about 80-88% of the frame, centred, soft natural shadow allowed, NO text, NO logos, NO hands, NO retail card / blister / plastic bag unless noted below, no props.
- `<SKU>_2.jpg` .. `<SKU>_5.jpg`: 4 lifestyle / in-use scenes (Saudi/Gulf home, school, party etc. as fits). People are allowed only if modest (women in abaya + hijab or no women; children modestly dressed; prefer hands-only shots). No text overlay, no extra branded objects (no laptop logos, no brand names on anything), no rainbow/pride motifs, no alcohol, no Christmas.
- `<SKU>_6.jpg`: a clean close-up / detail shot on a soft light-grey or light-beige studio background (no text). Same product.
Total 6 images per SKU. (The owner's other agent adds 2 infographic images with text later.)

## How
1. `mcp__Magnific__magnific_start` once. Import each reference with `mcp__Magnific__creations_upload_image` (url = the raw GitHub URL above).
2. Generate with `mcp__Magnific__images_generate`, mode `imagen-nano-banana-2` (Nano Banana Pro), the reference as `references:[{type:'image',identifier:<creation id>}]`, aspectRatio 1:1, resolution 2k if offered. Use `count` up to 3 to get choices. Wait with `mcp__Magnific__creations_wait`. Download results with curl from the returned URL into /tmp, then Read (view) every candidate yourself.
3. Prompt pattern for MAIN: "Professional e-commerce product photo of exactly the product in the reference image, taken out of its retail packaging/bag, <describe the product precisely: count, colours, parts>. Pure white seamless background, soft shadow, sharp focus, product centred filling most of the frame. Keep shape, colours, print and proportions identical to the reference. No text, no logo, no packaging, no hands."
4. Prompt pattern for scenes: describe the setting + "the exact product from the reference, identical colours, print and count".

## Hard acceptance rules (check every image yourself before saving)
- Product identical to the reference: same count of pieces, colours, shape, print. If a printed artwork (cartoon, letters) gets garbled or changed, REJECT and regenerate, or use the composite method below.
- No gibberish or misspelled text anywhere; no third-party brand names or logos (the retail cards show names like "Hong Yuan", "Zhang Song", "Miaojiaxin" — these must NOT appear).
- No extra products that are not in the pack (e.g. if the pack has 9 sharpeners do not add pencils as if included; pencils may appear in a scene only as obvious props, not on the main image).
- Arabic letters must be correct if visible; if the AI garbles Arabic, keep the Arabic area small/blurred in scenes or use the composite method.
- Composite method (for products with detailed printed artwork that AI keeps distorting: the Arabic alphabet board, the sand bucket label, the lunch-box monkey print, the graduation stand "ألف مبروك" text): make a clean cut-out from the REAL photo (Magnific `images_remove_background`, or nano-banana edit prompt "remove the hand and the plastic bag only, keep the product pixels unchanged, white background"), verify the artwork is unchanged, then for scenes generate an EMPTY background scene (no product) and paste the cut-out with PIL, scaled realistically, with a soft shadow. Main image = the cut-out on pure white.
- Max 3 retries per image; if still bad, use the best acceptable one and note it.

## Report
Write /home/claude/habbaa-product-images/drive/b1/ai/REPORT_<your group>.md: per SKU, which files are final, and anything you could not get right. Do NOT git push; do not touch other folders; do not open a browser.

## Product facts (from the photos; do not invent anything else)
- P01 Arabic alphabet & animals learning board: rectangular board, plastic frame with corner caps, 28 tiles each with an Arabic letter + animal photo + Arabic animal name, comes with one marker pen (pen visible at top of the bag). SKU HB-B1-BOARD-PNK (pink frame, ref P01-board-pink), HB-B1-BOARD-GRN (green frame, refs P01-board-green, P01-board-green2). Remove the plastic bag and the side cardboard strip.
- P02 Coloured model sand in a clear plastic bucket with handle and lid; bucket has a printed blue label (children playing, "MODEL SAND" text). SKU HB-B1-SAND-PNK (pink sand, refs P02-sand-pink, P02-sand-pink2), HB-B1-SAND-GRN (green sand, ref P02-sand-green). Bucket stays (it is the product); remove hand.
- P03 Watercolour paint set: navy-blue plastic case with clear lid, 12 round colour cakes (black, white, brown, light blue, purple, orange, teal green, green, blue, yellow, pink-red, pink), one brush. SKU HB-B1-WATERCOLOR12.
- P04 Small sequin and embroidered crossbody pouch: dark fabric, green sequin rows on the left part, colourful embroidered mandala flower on the right, long multicolour cord strap. SKU HB-B1-POUCH-SEQ.
- P05 Graduation message stand: small black chalkboard with light wooden frame on a silver spiral wire, white round base topped with a black graduation cap + diploma figure and the Arabic text "ألف مبروك". SKU HB-B1-GRAD-STAND.
- P06 Foam basketballs, 4 pieces (each different colours: green/yellow/black; black/white; black/white; red/white/black). SKU HB-B1-FOAM-BBALL4. Out of the bag.
- P07 Assorted sewing buttons in a clear plastic box with 6 compartments and a hang tab (red, white/cream, blue, grey, black/navy, purple buttons of different sizes). SKU HB-B1-BUTTONS-BOX.
- P08 Kids lunch box: pink, square, clear-ish pink lid with two side clip latches, printed monkey hanging from a branch, birds, birdhouse, flowers, text "MONKEY swing, bounce and leap". SKU HB-B1-LUNCHBOX-MONKEY. (Keep the print faithful; composite method if needed.)
- P09 Child anti-lost wrist strap: two padded wrist cuffs (black with orange/red inner lining, hook-and-loop closure) joined by an orange/red spiral coiled cord. The reference is the box artwork; main image = the strap itself (no box). SKU HB-B1-ANTILOST.
- P10 Sewing set (contents only, no card): round green needle/pin case, small red-handled scissors, safety pins, thimble, needle threaders, yellow tape measure, assorted colourful buttons, 5 thread spools (refs show two colour mixes; use ref P10-sewing: green, yellow, black, red, dark blue spools). SKU HB-B1-SEWING-SET.
- P11 Pencil sharpeners, 9 pieces: single-hole, oval boat-shaped plastic body with metal blade, 3 pink + 3 yellow + 3 blue. SKU HB-B1-SHARPENER9. Out of the card.
- P12 Bag dispenser: green bone-shaped dispenser with clip/strap plus 3 green bag rolls. SKU HB-B1-BAGDISP-BONE. Out of the card.
