# Image brief: HABBAA batch b2 (Amazon.sa)

Same quality bar, output format, tools and acceptance rules as /home/claude/habbaa-product-images/drive/b1/IMG_BRIEF.md (read it first and follow it exactly: 6 images per SKU, `<SKU>_1.jpg` main on pure white, `_2`..`_5` lifestyle scenes, `_6` detail on light grey/beige, 2000x2000 JPEG q92, saved to /home/claude/habbaa-product-images/drive/b1/ai/). Each listing is ONE unit (sold by the piece), so every image shows exactly one unit (no multi-packs, no bag of many).

References (real phone photos; public URL = https://raw.githubusercontent.com/beljumlahGithub/habbaa-product-images/main/drive/b1/ref/<name>.jpg):
- HB-B2-IDHOLDER (ref Q01-idholder): ONE vertical ID card holder: white rigid plastic sleeve with a red frame/border, clear window, with a red flat lanyard neck strap attached by a small white plastic clip at the top. The paper insert in the photo has Chinese/English field labels: do NOT show any text; show an empty clear window or a plain blank white card. Main image: the holder with its lanyard neatly looped, no bag.
- HB-B2-SOCCERBALL (ref Q02-soccerball): ONE small soft foam ball printed like a football (pentagon pattern), about palm size. Colours in the bag vary (yellow/black, blue/black, white/black, orange/black, green/black, red/black); sold in assorted colours, so the MAIN image shows a single yellow-and-black ball; scenes may show one ball of any of those colours. Never show more than one ball in one image. Children in scenes modestly dressed, hands-only preferred.
- HB-B2-CHOPSTICKS (ref Q03-chopsticks): ONE pair of wooden chopsticks; upper half painted cream/white with red rose flowers and green leaves, lower half plain natural wood. Out of the packaging. No Asian text or logos.
- HB-B2-PEN (ref Q04-pen): ONE ballpoint stick pen: clear transparent hexagonal-style barrel showing a thin ink refill, dark blue cap with clip, dark blue end plug. No text on the pen. Out of the bag.
- HB-B2-SPRAY (ref Q05-spray): ONE set of 2 empty refillable plastic bottles in pink: one with a white lotion PUMP head and one with a white fine-mist SPRAY head (as pictured on each card). Remove the retail card: NO Japanese text, no printed labels on the bottles (plain pink bottles). Main image: both bottles side by side on white.

Write the report to drive/b1/ai/REPORT_b2.md. Do NOT git push, do not touch other files, do not open a browser.

## Added later
- HB-B2-JAR (ref Q06-jar): ONE empty round plastic jar with a black screw lid. Jar bodies come in pastel colours (cream/beige, light pink, light blue, light mauve); the owner confirmed they are EMPTY inside. The coloured square on the lid is a removable sticker: do NOT show it (plain black lid). The side has a small grey label: do NOT show it (plain body, no text). Sold by the piece in assorted colours: MAIN image shows a single light pink jar with black lid; scenes show one jar each (any of the 4 colours), e.g. bathroom shelf with cream inside? NO — never show it filled with a named product; show it closed, or open and empty, in bathroom/vanity/travel/desk storage settings.

## Fire lighting cubes multipacks (added later)
Reference: ref/Q07-firecubes.jpg (owner's phone photo). Product: a blue cardboard box (about 15 x 9 x 2.5 cm, landscape) of "12 Barbecue Lighting Cubes" (white solid fuel cubes inside), printed with an orange/red flame over a white cube, Arabic text "مكعبات الإشعال", small grill and fireplace icons, a red "highly flammable" pictogram. The box art carries a third-party mark "HMD": the owner sells this box as-is.
SKUs (each = N identical boxes, same box art as the real photo):
- HB-FIRECUBE-3: 3 boxes (36 cubes).  HB-FIRECUBE-5: 5 boxes (60 cubes).
Method (mandatory, AI must NOT redraw the box art because it garbles text): perspective-correct the top box from the real photo into a flat front-facing rectangle with PIL/OpenCV (cv2.getPerspectiveTransform), and clean ONLY the white FNSKU barcode sticker at the bottom right (Magnific edit/inpaint restricted to that area, or rebuild that corner by cloning the surrounding blue; it's acceptable to leave a plain blue area there). Keep everything else pixel-faithful. Then composite:
- _1 MAIN on pure white: exactly N boxes neatly fanned/stacked so every box is visible, soft shadow, no text overlay.
- _2.._4 scenes: generate EMPTY backgrounds with AI (outdoor charcoal BBQ grill in a Saudi desert camp at dusk; a stone fireplace / outdoor fire pit with firewood; a camping table with charcoal bag), then paste the real box cut-out(s) realistically. Optionally show plain white cubes (simple white rectangular blocks, no text) placed under charcoal. No people except hands; no alcohol; no other brands.
- _5 detail: the flat box front large on light beige, plus a few plain white cubes beside it.
Do these for both SKUs (scenes can be shared, but box count in MAIN must match). Save as drive/b1/ai/HB-FIRECUBE-3_1..5.jpg and HB-FIRECUBE-5_1..5.jpg (2000x2000 q92). The coordinator makes _6.._8 infographics.

## Hotel bedding set (added later) — SKU HB-BEDSET-HOTEL
References: drive/b1/ref/bed/R01..R04.jpg are a supplier's promo screenshots (they carry the supplier's AGM logo, prices and Arabic ad text: NEVER reproduce any of that; use them only to see the fabric look). Fabric look: bright white hotel cotton-type percale; the "striped" items have the classic white-on-white satin stripe (about 1 cm stripes, tone-on-tone, as on the duvet in R04); the "plain" item is smooth plain white.
Set contents (exactly these 5 pieces, all white):
 1 striped duvet cover (white satin stripe), 1 plain white bed sheet, 2 striped pillowcases (white satin stripe), 1 white waterproof mattress protector (quilted-look or smooth white top with fitted elastic skirt).
Images (2000x2000 q92, save to drive/b1/ai/HB-BEDSET-HOTEL_<n>.jpg):
 _1 MAIN pure white background: the 5 pieces neatly folded and stacked/arranged so all 5 are visible and countable (striped duvet cover, plain sheet, 2 striped pillowcases, protector), no bed, no extra pillows/inserts, no text.
 _2 a made bed in a modern Saudi bedroom/hotel room: striped duvet cover on a duvet, plain sheet, 2 striped pillowcases on pillows (pillows/duvet insert are props, keep scene tidy, exactly 2 pillows).
 _3 close-up of the satin stripe texture on the duvet cover and pillowcase.
 _4 mattress protector fitted on a mattress (corner view showing elastic skirt); a few water droplets beading on top to show it is water-resistant (no text).
 _5 folded set on a bench at the foot of a bed / in a linen cupboard.
 _6 detail: pillowcase envelope opening and plain sheet hem, light grey background.
No people (or hands only), no logos/text, no rainbow motifs. Keep everything consistently pure white. Write nothing else; no git push.

## ROYAL bedding set family (supersedes HB-BEDSET-HOTEL content), king bed 180x200, all white
Pieces (facts from supplier invoice): duvet cover 240x260 cm, 260 thread count, either PLAIN white or white-on-white SATIN STRIPE; fitted sheet PLAIN white 180x200 with 35 cm elastic pocket; pillowcases PLAIN white 58x86 cm with 15 cm envelope flap; mattress protector white 180x200 (fitted elastic skirt); duvet insert (plain white quilted duvet/comforter filling, no pattern).
Children (save 2000x2000 q92 to drive/b1/ai/<SKU>_<n>.jpg):
- HB-ROYAL-BASIC-PLN: 1 plain duvet cover + 1 plain fitted sheet + 2 plain pillowcases (4 pieces)
- HB-ROYAL-BASIC-STR: 1 STRIPED duvet cover + 1 plain fitted sheet + 2 plain pillowcases (4 pieces)
- HB-ROYAL-MID-PLN: BASIC-PLN pieces + 1 duvet insert + 1 mattress protector (6 pieces)
- HB-ROYAL-MID-STR: BASIC-STR pieces + 1 duvet insert + 1 mattress protector (6 pieces)
For each child: _1 MAIN on pure white with exactly those pieces folded and countable (insert shown as a thicker folded quilted white comforter; protector quilted with elastic band); _2 made king bed in elegant bedroom showing that child's duvet cover style (plain or striped), plain fitted sheet visible at turn-down, exactly 2 pillows in plain pillowcases; _3 texture close-up (stripe for STR, smooth percale for PLN); _4 fitted sheet corner with elastic pocket on a deep mattress; _5 for BASIC: pillowcase envelope flap detail; for MID: protector on mattress with water beads; _6 folded set on a bench at foot of bed.
Reuse the same scene for both tiers of the same style when the pieces shown match (e.g. _2,_3,_4 can be shared between BASIC and MID of the same style). Existing HB-BEDSET-HOTEL_3 (stripe close-up) and _4 (protector) may be reused if they fit.
No people, no text/logos, white only.
