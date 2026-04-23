import fitz
import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SECTION_PATTERNS = [
    re.compile(r'^Abstract$', re.I),
    re.compile(r'^Introduction$', re.I),
    re.compile(r'^\d+\.\s+[A-Z]'),
    re.compile(r'^\d+\.\d+\s+[A-Z]'),
    re.compile(r'^Conclusion$', re.I),
    re.compile(r'^References$', re.I),
]

def filter_header_footer(block, page_height):
    y0, y1 = block[1], block[3]
    font_size = block[4] if len(block)>=5 else 1.0
    top = page_height * 0.1
    bottom = page_height * 0.85
    return (y0 < top or y1 > bottom) and font_size < 10

def get_section(text):
    text = text.strip()
    for p in SECTION_PATTERNS:
        if p.match(text):
            return text
    return "Unknown"

def extract_pdf_pages(pdf_path):
    try:
        doc = fitz.open(pdf_path)
    except:
        logger.warning(f"无法打开：{pdf_path}")
        return []
    res = []
    for idx, page in enumerate(doc):
        blocks = page.get_text("blocks")
        txt = ""
        sec = "Unknown"
        h = page.rect.height
        for b in blocks:
            t = b[4].strip()
            if not t: continue
            if filter_header_footer(b, h): continue
            s = get_section(t)
            if s: sec = s
            txt += t + "\n"
        if len(txt.strip()) < 20:
            logger.warning(f"扫描版/无文本：{pdf_path} 第{idx+1}页")
            continue
        res.append({
            "page": idx+1,
            "text": txt.strip(),
            "section": sec
        })
    doc.close()
    return res