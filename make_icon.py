# 치지직 다시보기 댓글 타임라인 아이콘 (진행바 + 마커 + 재생 삼각형)
from PIL import Image, ImageDraw


def make(S=1024):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    m = int(S * 0.06)
    box = [m, m, S - m, S - m]
    r = int(S * 0.24)
    bw = max(2, int(S * 0.055))
    d.rounded_rectangle(box, radius=r, fill=(20, 22, 26, 255))
    d.rounded_rectangle(box, radius=r, outline=(0, 255, 163, 255), width=bw)

    # 진행바
    y = S * 0.58
    x0, x1 = S * 0.20, S * 0.80
    th = S * 0.045
    d.rounded_rectangle([x0, y - th / 2, x1, y + th / 2],
                        radius=th / 2, fill=(60, 64, 72, 255))
    # 채워진 부분
    fillx = S * 0.46
    d.rounded_rectangle([x0, y - th / 2, fillx, y + th / 2],
                        radius=th / 2, fill=(0, 255, 163, 255))

    # 댓글 마커 (진행바 위 점들)
    rad = S * 0.045
    for fx in (0.32, 0.50, 0.66):
        cx = x0 + (x1 - x0) * fx
        d.ellipse([cx - rad, y - rad, cx + rad, y + rad],
                  fill=(20, 22, 26, 255))
        d.ellipse([cx - rad, y - rad, cx + rad, y + rad],
                  outline=(0, 255, 163, 255), width=max(2, int(S * 0.022)))

    # 재생 삼각형 (위쪽)
    cx, cy = S * 0.5, S * 0.36
    s = S * 0.085
    d.polygon([(cx - s * 0.8, cy - s), (cx - s * 0.8, cy + s), (cx + s, cy)],
              fill=(0, 255, 163, 255))
    return img


base = make(1024)
for sz in (128, 48, 16):
    base.resize((sz, sz), Image.LANCZOS).save(f"icon{sz}.png")
base.resize((256, 256), Image.LANCZOS).save("icon256.png")
print("icons written: 16, 48, 128, 256")
