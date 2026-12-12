# EV HOLDINGS — daily stock-car carousel (runbook)

Owner (송인규) asked on 2026-12-12: post our IN-STOCK cars in the weekend_auto style
(https://www.instagram.com/p/Dgzt-hxkwoc/): real car, dark luxury studio look, no text on images,
short caption — **at least 7 photos per carousel**. Reference post that the owner approved:
media 18078472397773787 (Rolls-Royce Ghost Black Badge), files in `daily/carousel/gbb135/`.

Instagram @evholdings.korea, account `17841480781345418`, Windsor connector `instagram`.

## Hard rules
1. Only cars listed in `daily/stock/inventory.json` whose key is NOT in `daily/stock/sold.txt`.
   Never post a car already posted as a carousel in the last 21 days (see `daily/log.md`, rows marked `STOCK`).
2. Use ONLY our real photos from `daily/stock/<key>/` (plates already replaced with the I.S AUTOMOBILE cover).
   GPT may change the BACKGROUND and LIGHTING of exterior shots only — the car itself must stay identical
   (shape, colour, wheels, badges, grille, plate cover). If GPT alters the car (different wheels, wrong colour,
   new badges, warped body, readable plate/VIN, garbled text), retry once, else use the original photo.
3. No text, prices, VINs, documents, personal data, condition claims ("accident-free", "one owner"),
   shipping times or superlatives. No paid ads/boosts, never touch ads or budgets.
4. 7–10 images per carousel, Instagram 4:5 (1080x1350).

## Steps
1. `git clone https://github.com/song4027/evholdings-media && cd evholdings-media/daily`.
   Read `stock/inventory.json`, `stock/sold.txt`, `log.md`. Pick the next car (rotate brands; prefer cars not posted
   as carousel yet; order of preference = order in inventory.json).
2. Look at every photo in `stock/<key>/` (Read). Choose 2 exterior shots for GPT (front 3/4 = `00.jpg` usually, plus a
   front or rear view if present) and 6–8 detail/interior shots to use as-is.
3. Built-in browser on the owner's PC (load all `mcp__remote-devices__Claude_Browser__` tools in one ToolSearch).
   `preview_start` https://chatgpt.com/ (new chat). If ChatGPT is logged out or the PC is unreachable: do not post;
   skip today and report in Korean what the owner needs to do.
4. Upload each exterior photo to ChatGPT with javascript_tool (fetch() is blocked by CSP; an <img> with CORS works):
   ```js
   const url='https://raw.githubusercontent.com/song4027/evholdings-media/<SHA>/daily/stock/<key>/00.jpg';
   const img=new Image(); img.crossOrigin='anonymous'; await new Promise(r=>{img.onload=r; img.src=url;});
   const c=document.createElement('canvas'); c.width=img.naturalWidth; c.height=img.naturalHeight;
   c.getContext('2d').drawImage(img,0,0); const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',0.95));
   const f=new File([blob],'car.jpg',{type:'image/jpeg'});
   const t=[...document.querySelectorAll('input[type=file]')].find(i=>(i.accept||'')==='image/*');
   const dt=new DataTransfer(); dt.items.add(f); t.files=dt.files; t.dispatchEvent(new Event('change',{bubbles:true}));
   ```
   Then type into the textbox (find "textbox", form_input, key Return) this request (Korean is fine):
   "첨부한 실차 사진(<brand model>, 우리 실제 재고)을 인스타그램용 고급 딜러 사진으로 편집해줘. 중요: 차량 자체는 절대 바꾸지 마 —
   차체, 색상, 휠, 그릴, 엠블럼, 번호판 커버(I.S AUTOMOBILE)까지 원본 그대로. 배경과 조명만 바꿔. 배경: 어두운 고급 지하 스튜디오 차고,
   천장 각진 흰색 리니어 LED 라인, 짙은 회색 콘크리트 벽, 광택 있는 어두운 바닥 반사, 바닥 쪽 은은한 앰버 라인 조명, 벽에 글자·로고 없음.
   차 밑 자연스러운 그림자. 세로 4:5, 원본과 같은 앵글, 포토리얼." For the 2nd exterior shot, in the same chat:
   "같은 차의 다른 사진도 방금과 똑같은 스튜디오로 편집해줘. 차량은 원본 그대로, 앵글 유지, 세로 4:5."
   Wait ~2 min per image (poll for a new `img` with alt "생성된 이미지").
5. Extract each result (largest/last generated img → canvas 1080x1350 → toDataURL jpeg 0.9 wrapped in
   'B64START…B64END'; the long tool result is saved to a file — regex + base64-decode it). Read it and verify rule 2
   against the original.
6. Detail shots: crop originals to 1080x1350 (scale to height 1350, crop around the subject), brightness 0.9,
   contrast 1.1, soft vignette. Order: GPT front 3/4, GPT 2nd exterior, then interior/cabin, seats, wheels, details.
   Save to `carousel/<key>/01.jpg…`.
7. git add/commit/push (pull --rebase first). URLs = raw.githubusercontent.com/song4027/evholdings-media/<SHA>/daily/carousel/<key>/NN.jpg
   (check 200).
8. Post: `create_carousel_post` with `image_urls` (7–10), `is_ai_generated: true`, caption:
   ```
   <Brand Model>
   <year> · <km> km
   Export from Korea 🇰🇷 → 🇦🇪 🇰🇿
   WhatsApp +82 10 5228 7329

   #<BrandModel> #<Model or trim> #LuxuryCarsUAE #автоизкореи #CarExporter
   ```
   (year/km from inventory.json `line`; exactly 5 hashtags, rotate the market tags with #CarDealer #автодилер #CarSourcing.)
9. Append to `log.md`: `| date | STOCK | <brand model> | dark studio carousel | (no text) | <media_id> |`, commit & push.
10. Final message in Korean, short: 게시 완료, 차량, 장수, media id, GPT 편집 결과 이상 여부.
