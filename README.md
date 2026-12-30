# claude-code-project

สไลด์นำเสนอสถานประกอบการที่ต้องการร่วมงานด้วย (งาน 1.2 สหกิจศึกษา)

- `สถานประกอบการที่ต้องการร่วมงานด้วย.pptx` / `.pdf` : สไลด์ 11 หน้า พร้อมใช้
- `full/project/` : ต้นฉบับสไลด์ 11 หน้า (สร้างจาก `gfull.py`)
- `deck/project/` : ต้นฉบับสไลด์ชุดสั้น 4 หน้า

## สร้างไฟล์ใหม่

แก้เนื้อหาใน `gfull.py` แล้วรัน (ต้องมี Python, Node และ Playwright)

```bash
npm install && mkdir -p prev cv && python3 cvdata.py && node cv.js && node pdf.js
```

ไฟล์ที่ได้อยู่ใน `cv/` คือ `slides.pptx` และ `deck.pdf`
