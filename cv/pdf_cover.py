# -*- coding: utf-8 -*-
"""PDF 1페이지 -> 표지 이미지 생성 (논문·특허 공용).

  논문:  python pdf_cover.py <pdf> --kind papers --slug 2026_Journal_Short-title
         -> public/papers/covers/<slug>.webp  (마스터, 원본 해상도급)
         add_paper.py 가 cover 자산이 없으면 자동 호출한다.

  특허:  python pdf_cover.py <pdf> --kind patents --slug 2026_LiDAR_Something
         -> _figures_inbox/patents/<slug>.png  (gitignore 영역)
         특허증에는 주민등록번호·주소가 있어 공개 리포 covers/ 로 바로 내보내지
         않는다. 마스킹 후 public/patents/covers/ 로 직접 옮길 것.

  규격 근거: 기존 covers/*.webp 마스터 2176~2480px (A4 300dpi = 2480px),
  WEBP quality=90 method=6 — scripts/process_paper11_gecco.py 와 동일.
  웹용 800px 파생본은 빌드의 optimize-images.mjs 가 만든다.
"""
import argparse
import csv
import io
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

DPI = 300          # A4 세로 -> 약 2480 x 3508 px
QUALITY, METHOD = 90, 6


def _log(kind, src, out, size_px, out_bytes):
    logdir = os.path.join(ROOT, "_logs")
    os.makedirs(logdir, exist_ok=True)
    path = os.path.join(logdir, "pdf_cover.csv")
    new = not os.path.exists(path)
    with io.open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "kind", "src", "out", "size_px", "out_bytes"])
        w.writerow([datetime.now().isoformat(timespec="seconds"), kind,
                    src, out, size_px, out_bytes])
        f.flush()


def render_cover(pdf_path, out_path, dpi=DPI, force=False, kind=""):
    """PDF 1페이지를 out_path 로 렌더. .webp 면 q90/m6, 그 외 PNG. 멱등."""
    if os.path.exists(out_path) and not force:
        print(f"이미 존재 — 스킵: {out_path}  (--force 로 재생성)")
        return out_path
    import fitz  # PyMuPDF
    from PIL import Image

    doc = fitz.open(pdf_path)
    try:
        pix = doc[0].get_pixmap(dpi=dpi)
    finally:
        doc.close()
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    if out_path.lower().endswith(".webp"):
        im.save(out_path, "WEBP", quality=QUALITY, method=METHOD)
    else:
        im.save(out_path)
    size_px = f"{im.size[0]}x{im.size[1]}"
    print(f"표지 생성: {out_path}  ({size_px}, {os.path.getsize(out_path)//1024}KB)")
    _log(kind or os.path.basename(os.path.dirname(out_path)), pdf_path,
         out_path, size_px, os.path.getsize(out_path))
    return out_path


def main():
    ap = argparse.ArgumentParser(description="PDF 1페이지 -> 표지 이미지")
    ap.add_argument("pdf", help="원본 PDF 경로")
    ap.add_argument("--kind", choices=["papers", "patents"], required=True)
    ap.add_argument("--slug", required=True, help="파일명 (확장자 제외, 명명 규칙 준수)")
    ap.add_argument("--dpi", type=int, default=DPI)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    if not os.path.exists(a.pdf):
        sys.exit(f"PDF 없음: {a.pdf}")

    if a.kind == "papers":
        out = os.path.join(ROOT, "public", "papers", "covers", a.slug + ".webp")
    else:
        out = os.path.join(ROOT, "_figures_inbox", "patents", a.slug + ".png")

    render_cover(a.pdf, out, dpi=a.dpi, force=a.force, kind=a.kind)

    if a.kind == "patents":
        print()
        print("<!> 특허증에는 주민등록번호·주소 등 민감 정보가 있을 수 있습니다.")
        print("    마스킹을 마친 뒤 public/patents/covers/ 로 직접 옮기세요.")
        print("    (출원·등록번호·발명자·출원인·등록일만 노출 — public/patents/README.md)")


if __name__ == "__main__":
    main()
