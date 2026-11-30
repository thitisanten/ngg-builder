# NGG Layout Builder

เครื่องมือ drag-and-drop สำหรับออกแบบ layout หน้าเว็บ NGG Jewellery ช่วยดีไซเนอร์สื่อสาร spec รูปภาพและโครงสร้างหน้าให้ทีมกราฟิก / dev

---

## 🌐 Production URL

```
https://ngg-builder-<hash>.vercel.app
```

> ตรวจดู URL จริงที่ [vercel.com/dashboard](https://vercel.com/dashboard) → project `ngg-builder`

---

## 📦 Tech Stack

- **HTML ไฟล์เดียว** — ไม่มี build step, ไม่ต้อง install dependencies
- **Vanilla JavaScript** — native HTML5 drag-and-drop API
- **Fonts:** Prompt + JetBrains Mono (Google Fonts)
- **Image capture:** html2canvas-pro@1.5.8 (CDN)
- **Hosting:** Vercel (static)
- **Storage:** localStorage (persists per browser)

---

## ✨ Features

### Layout Building
- ลาก section จาก library 29 ตัว วางลงใน canvas
- ดู 3 viewports พร้อมกัน (1440 / 768 / 375)
- Section controls: ↑ ↓ ⧉ Duplicate ✕ Delete
- Click section → Inspector แสดง spec รายละเอียด
- Undo/Redo: ⌘Z / ⌘⇧Z

### Templates (Welcome Modal)
- เปิดอัตโนมัติครั้งแรก หรือกด **＋ New** ใน topbar
- **Homepage** (4 templates): NGG Default, Minimal, Brand Story, E-commerce Focus
- **Landing Page** (4 templates): Product Launch, Event, Lead Gen, Coming Soon
- **Custom**: Blank Canvas + บันทึก template ของตัวเองได้ (เก็บ localStorage)
- Page-type chip ใน topbar แสดง type ปัจจุบัน
- Library filter "Match page type only" — dim sections ที่ไม่เข้ากับ page type

### Image Upload (per device)
- **Single click** placeholder → select section
- **Double click** placeholder → เปิด file picker
- เก็บรูปแยกได้ 3 device: 🖥 Desktop / Tablet / Mobile
- Fallback ↳ desktop ถ้า viewport ไหนยังไม่มีรูป
- Aspect ratio mismatch warning ⚠

### Custom Ratios
- Preset: Default, 1:1, 4:3, 3:2, 16:9, 2:1, 21:9, Custom
- กำหนด W×H เองได้
- ปุ่ม ↺ Reset กลับเป็น default

### Text Editing (9 sections)
- Inspector มี TEXT CONTENT section พิมพ์แก้ได้
- รองรับ: Hero (Centered/Split), Text Block, Image + Text, Feature + Text, Product Grid, CTA Banner, Newsletter, Testimonials
- ปุ่ม ↺ Reset แต่ละข้อความ
- บันทึก inline ตอน blur

### 📸 NGG 2026 Homepage — Shoot Planner
- Template **NGG 2026 Homepage (Shoot)** (ตัวแรกในแท็บ Homepage) และแท็บ library **NGG 2026** (13 sections)
- Section และสัดส่วนรูปตรงกับ `~/NGG 2026/ngg-web-prototype` (`app/page.tsx` + `home.module.css`)
- รูปมี crop แยก 2 ชุด: **Desktop (≥1024)** และ **Mobile (<1024)** ซึ่งใช้ทั้ง viewport 768 และ 375 (breakpoint ของ prototype คือ 1024)
- **Guides** (topbar): กรอบ COPY = พื้นที่ข้อความทับรูป, แถบ NAV OVERLAY = เมนูโปร่งใสที่วางทับ, ป้ายประเภทภาพมุมซ้ายล่าง
- Inspector → **Shoot brief** ต่อรูป: ประเภทภาพ, นายแบบ/นางแบบ, พื้นที่ข้อความ (desktop/mobile), สถานะ (mood ref / final), brief
- **⬇ Shot list**: ดาวน์โหลด CSV (เปิดใน Excel/Sheets ได้) 1 แถวต่อรูปต่อ device ระบุ ratio, ขนาดไฟล์ที่ต้องส่ง, brief
- Hero / แบรนด์: ใช้ปุ่มสลับสไลด์ใต้ section (แถบนี้เป็น builder only ไม่ใช่ส่วนของดีไซน์)
- ช่อง Rolex = "Supplied" ใช้ไฟล์จาก Rolex Brand Centre ไม่ต้องถ่าย
- ฟอนต์ใน preview ตรงกับ prototype: หัวข้อ **NGG FONT** (TH) / **Moret** (EN) Light ตัวพิมพ์ใหญ่สีแดง, เนื้อหา **Anuphan** (TH) / **Nunito Sans** (EN) — ไฟล์ `fonts/*.woff2` ต้อง deploy ไปพร้อม `index.html`
- รูปที่อัปโหลดถูกย่อเหลือ JPEG ด้านยาว 1600px เพื่อไม่ให้ localStorage (~5 MB) เต็ม ถ้าเต็มจะมี toast แจ้ง

### Pan + Zoom (Figma-style)
- กด **Space** ค้าง + drag = pan canvas
- **⌘+** / **⌘−** / **⌘0** = zoom in / out / 100%
- **⌘ + scroll wheel** = zoom
- ปุ่ม +/−/% ใน canvas toolbar

### Export
- **JSON**: copy โครงสร้าง layout (รวมรูปที่อัปโหลด)
- **Image (JPG)**: capture viewport เป็น JPG พร้อม watermark
  - เลือก viewport: 1440 / 768 / 375
  - Live preview ก่อน download
  - ใช้ html2canvas-pro รองรับ `aspect-ratio` + CSS grid

### Import
- Paste JSON → load layout
- Migration อัตโนมัติ (รองรับ format เก่า)

### EN / TH Toggle
- สลับภาษาทุก string รวม notes, template names
- ฟอนต์ Prompt รองรับภาษาไทยสวยงาม

### Theme
- Light (default) / Dark toggle ใน topbar
- เก็บค่าใน localStorage

---

## 📑 Sections Library (29 ตัว)

### NGG (15)
| Section | Images | Note |
|---|---|---|
| Site Header | — | nav bar with logo + menu |
| Hero Banner | 1440×500 | full-width main banner |
| Hero (Centered) | 1440×600 | centered text + CTA overlay |
| Hero (Split) | 720×600 | text left, image right |
| Sub Banner | 1200×500 | secondary banner |
| Product Grid (4-col) | 4× 262×262 | featured products |
| Promo Split (2-col) | 2× 584×320 | side-by-side promos |
| Image + Text | 584×320 | image + heading + body |
| Square Grid (3-col) | 3× 345×345 | category tiles |
| Feature + Text | 637×412 | large feature + text |
| Sub-brand Logo Strip | 6× 120×40 | brand logos |
| Tall Cards (3-col) | 3× 386×580 | portrait cards |
| Feature Cards (3-col) | 3× 367×275 | landscape cards |
| Text Block | — | heading + body, centered |
| Site Footer | 240×32 | 4-col footer + payment icons |

### Generic (14)
- Nav Bar, Auth Form, Pricing (3-tier), Features Bento, CTA Banner
- Testimonials, FAQ Accordion, Stats, Newsletter, Blog Cards (3-col)
- Contact Form, Team Grid, Gallery Grid, Dashboard Stats

---

## 🎨 Design Tokens

| Token | Hex | ใช้ |
|---|---|---|
| `--accent` | `#C7B695` | gold accent |
| `--accent-strong` | `#907962` | gold dark |
| `--brand` | `#AA182C` | brand red (logo, CTA) |
| `--bg` (light) | `#fafafa` | page bg |
| `--bg` (dark) | `#0f1115` | dark page bg |
| `--panel` (light) | `#ffffff` | cards / panels |
| `--panel` (dark) | `#1a1d27` | dark panels |

---

## ⌨️ Keyboard Shortcuts

| Action | Shortcut |
|---|---|
| Pan canvas | Hold Space + drag |
| Zoom in | ⌘ + |
| Zoom out | ⌘ − |
| Reset zoom | ⌘ 0 |
| Zoom by wheel | ⌘ + scroll |
| Undo | ⌘ Z |
| Redo | ⌘ ⇧ Z |
| Delete section | Delete / Backspace |
| Duplicate section | ⌘ D |
| Deselect / Close modal | Esc |

---

## 🔄 Update Workflow (สำหรับผู้พัฒนา)

1. แก้ไฟล์ `index.html` ที่ root
2. Commit + push:
   ```bash
   cd /Users/thitisan.se/NGG
   git add index.html
   git commit -m "update: <สั้นๆ บอกการเปลี่ยน>"
   git push
   ```
3. Vercel auto-deploy ภายใน 30 วินาที
4. ทีม refresh URL → เห็นเวอร์ชันใหม่ทันที
5. **localStorage ของแต่ละคนยังอยู่** (URL คงที่)

> ⚠️ มีไฟล์ 2 ตัวคู่กัน: `ngg-layout-builder.html` (working file) และ `index.html` (Vercel serves). อย่าลืม sync ก่อน push:
> ```bash
> cp ngg-layout-builder.html index.html
> ```

---

## 🚀 Local Development

### เปิดไฟล์ตรงๆ
ดับเบิลคลิก `ngg-layout-builder.html` → เปิดใน browser ได้เลย

### Run local server
```bash
cd /Users/thitisan.se/NGG
python3 -m http.server 8766
# เปิด http://localhost:8766/index.html
```

---

## 🐛 Bug Fixes Log

| รอบ | ปัญหา | แก้โดย |
|---|---|---|
| 1 | Viewport ว่างเปล่า | แก้ phEl() signature ดึง spec จาก SECTIONS เอง |
| 2 | Viewport กว้าง 1440px เพี้ยน | ใช้ `zoom` แทน `transform: scale` |
| 3 | รูป crop เพี้ยนตอน responsive | ใช้ `aspect-ratio` + per-device variants |
| 4 | ปุ่ม Inspector กลายเป็น "Apply" | ลบ `data-i18n="apply"` จากปุ่ม modal |
| 5 | Export JPG ratio ผิด | เปลี่ยนเป็น html2canvas-pro (รองรับ aspect-ratio + grid) |
| 6 | Export grey strip ด้านขวา | Capture จาก clone นอกจอ ไม่ทับ viewport ข้างเคียง |
| 7 | Inspector scroll ไม่ได้ | เพิ่ม `flex: 1; min-height: 0; overflow: hidden` |
| 8 | Click placeholder เปิด file picker | เปลี่ยน click → select, dblclick → upload |

---

## 📁 File Structure

```
/Users/thitisan.se/NGG/
├── index.html              ← Vercel serves this at /
├── ngg-layout-builder.html ← working file (same content)
├── vercel.json             ← Vercel config (framework: null, static)
├── .gitignore
└── NGG-LAYOUT-BUILDER.md   ← this file
```

> Note: โฟลเดอร์นี้มี Next.js project อยู่ด้วย (`package.json`, `src/`) แต่ Vercel config บอกให้ ignore Next.js แล้ว serve static เท่านั้น

---

## 🔗 Links

- **Production:** `https://ngg-builder-<hash>.vercel.app`
- **GitHub:** `https://github.com/thitisanten/ngg-builder`
- **Vercel Dashboard:** `https://vercel.com/<team>/ngg-builder`

---

## 👤 Maintainer

- Designer/Developer: thitisan.se@gmail.com
- Last updated: 2026-05-14
