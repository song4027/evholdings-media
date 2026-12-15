# EV HOLDINGS — daily Instagram ad post (runbook)

The owner (송인규, EV HOLDINGS) asked for: every day, one post per market, in the
"From Korea — to the UAE." style (photorealistic AI car scene + headline overlay),
planned together with ChatGPT each time, posted automatically, then a short Korean report.

- Instagram @evholdings.korea, account id `17841480781345418` (Windsor connector `instagram`).
- Markets: **KZ** = Almaty, Kazakhstan, Russian copy. **UAE** = Dubai, English copy + one Arabic line.
- Repo: `github.com/song4027/evholdings-media` (this folder = `daily/`).

## Hard rules (never break)
1. Never show or invent personal data, VINs, documents, real plate numbers. Plates in the image must be blank.
2. Never claim vehicle condition (no "accident-free", "one owner", "no damage" etc.).
3. Never state a shipping time/duration, a price, or superlatives ("No.1", "best", "cheapest").
4. Never mention Russia/Belarus export or transit.
5. Hashtags: max 5, aimed at that country's car buyers (not city names, not #Almaty/#Dubai).
6. Real-world car designs only (current-generation, real brand, recognisable). No invented cars,
   no sketches/line-art, no flyer clutter. Brand/model must be clearly identifiable.
7. Do not repeat the same model as any of the last 6 posts in `log.md`; avoid G-Class more than once per 7 days
   (G-Class ads attracted only G-Wagon inquiries). Rotate brands.
8. Message must sell the SERVICE ("tell us the car you want — we find it in Korea and export it"),
   not a single car in stock.
9. Organic post only. NEVER boost, promote or create any paid ad, and never touch existing ads, budgets, payments,
   accounts or settings — the owner explicitly forbade paid ads from this task. Only create the one post.

## Goal: attract GOOD buyers (owner's words: "좋은 바이어를 찾고 싶어")
Serious buyers = dealers/showrooms, importers, fleet buyers and private buyers with a clear model + budget.
Vary the message every day. Pick the theme by weekday (Asia/Seoul) and tell GPT the theme:

| Day | Theme | Headline idea (adapt per language) |
|---|---|---|
| Mon | Sourcing service | "You choose. We source." / "Какое авто вам найти?" |
| Tue | For dealers & showrooms (B2B, regular supply, several cars per order) | "Stock for your showroom — from Korea." |
| Wed | Brand range: one model, but stress "any brand, Hyundai to Rolls-Royce" | "From Korea. Any brand." |
| Thu | Process & transparency: photos/video and inspection report before purchase, export documents done by us | "See it before you buy." |
| Fri | Why Korea: large choice of near-new imports and Korean models, left-hand drive | "Korea's market. Your next car." |
| Sat | Request call: "What are your clients asking for?" (B2B) | "Your clients want it. We find it." |
| Sun | Lifestyle/local landmark hero shot + sourcing line | free |
Model mix: alternate luxury/super cars with high-volume models that sell in that market
(KZ: Toyota Land Cruiser / Lexus LX, Camry, Hyundai Palisade/Santa Fe, Kia Sorento/Carnival, Genesis GV80, Mercedes, BMW, Porsche;
UAE: Land Cruiser/Patrol-class SUVs, Lexus LX, Range Rover, Mercedes S/G/Maybach, Porsche, Ferrari, Lamborghini, Rolls-Royce).
Do not claim specs/eligibility you can't verify (e.g., GCC spec, warranty).

Caption must qualify buyers: end with "Send: model · year · budget · quantity · destination" (in the market language),
plus DM + WhatsApp CTA.

Hashtags (exactly 5, rotate, no city names): 2 market buyer tags + 2 B2B/trade tags + 1 brand/model tag. Pools:
- KZ buyer: #автоизкореи #авторынок #автоподбор #купитьавто #машинаизкореи #автоказахстан
- KZ trade: #автобизнес #автодилер #автоимпорт #экспортавто #автооптом
- UAE buyer: #LuxuryCarsUAE #SupercarsUAE #CarsForSale #CarImport #CarSourcing
- UAE trade: #CarDealer #CarExporter #CarTrading #AutoTrade #CarWholesale
- brand/model: e.g. #Porsche911 #LandCruiser #RangeRover #Palisade #GV80 (match the car shown)

## Steps
1. `git clone https://github.com/song4027/evholdings-media && cd evholdings-media/daily`;
   `pip install pillow --break-system-packages` if missing; check `python3 -c "from PIL import features;print(features.check('raqm'))"`
   (needed for the Arabic line; if False, omit `ar`).
2. Read `log.md` (past posts) to pick a fresh model/scene. If `log.md` already has a row for TODAY (Asia/Seoul date)
   and this market, it was posted manually — do nothing and report "오늘 <시장> 게시물은 이미 올라가 있어 건너뜀".
3. Built-in browser on the owner's PC: load all `mcp__remote-devices__Claude_Browser__` tools in one ToolSearch.
   Open a new tab with `preview_start` url `https://chatgpt.com/` (start a NEW chat).
   If ChatGPT is not logged in or the browser/PC is unreachable: do not post; report in Korean that the PC or
   ChatGPT login is needed and stop.
4. Discuss with GPT (write in Korean). Give it: market, rules above, last 6 models from log.md. Ask for:
   (a) 3 model ideas popular with buyers in that market + 1 recommended (real current model, why it sells there);
   (b) a local scene for that market (KZ: Almaty mountains/Medeu/Kok-Tobe road/city at dusk, snow season etc.;
       UAE: Dubai skyline, Burj Khalifa, desert road, Palm, marina at night etc.);
   (c) copy: tag line (≤5 words), headline line1 + line2 (each ≤ ~18 chars), sub1 (≤60 chars), sub2 (≤50 chars),
       for UAE also one Arabic line (≤6 words); caption (≤600 chars, CTA DM/WhatsApp, ≤5 hashtags).
   Review GPT's answer against the rules; fix anything that breaks them (you decide, you are the editor).
5. CAR IMAGE — owner feedback 2026-12-15: fully AI-generated cars looked wrong (an Urus SUV came out low and flat
   like a sports car). From now on:
   (a) PREFERRED: use OUR REAL stock photo of the chosen model from `stock/<key>/00.jpg` (see `stock/inventory.json`,
       skip keys in `stock/sold.txt`). Upload it to ChatGPT with the <img crossOrigin> + DataTransfer method from
       STOCK_RUNBOOK.md step 4 and ask: "차량 자체는 절대 바꾸지 마(차체 비율·높이·색상·휠·엠블럼·번호판 커버 그대로).
       배경과 조명만 <scene>으로 바꿔. 세로 4:5, 차는 화면 아래쪽 절반, 위쪽 45%는 하늘/여백, 차 밑 자연스러운 그림자, 포토리얼."
       This keeps real proportions. Use the real stock model even if GPT suggested another car.
   (b) Only if the market needs a model we do not have in stock (e.g. a volume model), generate it — and add to the
       prompt: "exact factory proportions and ride height of the real <model>, not lowered, not widened, not stretched,
       SUVs must look tall like the real SUV". 
   REVIEW before posting (mandatory): compare the car with real photos of that model you know — roof height vs wheel
   size, ground clearance, body length. If an SUV looks low/flat, a sedan looks stretched, wheels look oversized, or
   badges/lights are wrong → reject and regenerate (max 2), else skip posting and report.
6. Extract the image with `javascript_tool` on the ChatGPT tab (largest generated image in the last reply):
   ```js
   (async()=>{const imgs=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>=700);
   const im=imgs[imgs.length-1]; const r=await fetch(im.src); const b=await r.blob();
   const bm=await createImageBitmap(b); const c=document.createElement('canvas');
   const w=1080; c.width=w; c.height=Math.round(bm.height*w/bm.width);
   c.getContext('2d').drawImage(bm,0,0,c.width,c.height);
   return 'B64START'+c.toDataURL('image/jpeg',0.9).split(',')[1]+'B64END';})()
   ```
   The long result is saved to a file under `/tmp/claude-tool-results/`; extract with python
   `re.search(r'B64START(.+?)B64END', text)` and base64-decode to `bg/<date>_<mkt>.jpg`.
   Look at it (Read). Reject and ask GPT to regenerate (max 2 retries) if: wrong/invented design, garbled text or
   fake logos, readable plate, distorted wheels/body, car in the top half. If still bad, skip posting and report.
7. Write `spec.json` {tag,l1,l2,sub1,sub2,(ar)} and run
   `python3 compose.py bg/<date>_<mkt>.jpg out/<date>_<mkt>.jpg spec.json`. Look at the result; fix overlaps
   (shorten text) before posting.
8. `git add bg out log.md && git commit && git push`. Image URL =
   `https://raw.githubusercontent.com/song4027/evholdings-media/<commit-sha>/daily/out/<date>_<mkt>.jpg`
   (check it returns 200 with curl -sI).
9. Post: Windsor `execute_action` connector `instagram`, action `create_image_post`, account `17841480781345418`,
   params `{image_url, caption, is_ai_generated: true}`.
10. Append one line to `log.md`: `| date | mkt | model | scene | headline | media_id |`, commit & push.
11. Final answer in Korean, short (KakaoTalk style): 게시 완료 여부, 차량·배경, 헤드라인(+한국어 뜻), media id,
    GPT와 의논한 핵심 1줄. If anything failed, say what and what the owner must do.
