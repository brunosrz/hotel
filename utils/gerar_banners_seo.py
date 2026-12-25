import base64
import io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HOTEL = Path.home() / "workspace/Annotations/hotel"
SAIDA = HOTEL / "public/social"
SAIDA.mkdir(parents=True, exist_ok=True)
FONTE = str(HOTEL / "fonts/PPNeueWorld-CondensedRegular.otf")
FONTE2 = str(HOTEL / "fonts/PPNeueWorld-Regular.otf")

PAGINAS = [
    (
        "home",
        "Casa Grande Hotel",
        "Resort & Spa · Praia da Enseada, Guarujá",
        [
            "public/home/home-04.jpg",
            "public/home/home-01.jpg",
            "public/home/home-18.jpg",
        ],
    ),
    (
        "o-resort",
        "O Resort",
        "Ícone da arquitetura colonial brasileira",
        [
            "public/o-resort/o-resort-02.jpg",
            "public/home/home-02.jpg",
            "public/home/home-03.jpg",
        ],
    ),
    (
        "suites",
        "Suítes",
        "Varandas privativas e jardins",
        [
            "public/suite/suite-01.jpg",
            "public/suite/suite-02.jpg",
            "public/suite/suite-03.jpg",
        ],
    ),
    (
        "estruturas",
        "Estruturas",
        "Lazer completo, o ano todo",
        [
            "public/estruturas/estruturas-01.jpg",
            "public/estruturas/estruturas-02.jpg",
            "public/estruturas/estruturas-03.jpg",
        ],
    ),
    (
        "acomodacoes",
        "Acomodações",
        "Standard, Premium, Luxo, Master e Chalé",
        [
            "public/home/home-08.jpg",
            "public/home/home-10.jpg",
            "public/home/home-12.jpg",
        ],
    ),
    (
        "suite-standard",
        "Suíte Standard",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/suite/suite-01.jpg",
            "public/suite/suite-02.jpg",
            "public/suite/suite-03.jpg",
        ],
    ),
    (
        "suite-premium",
        "Suíte Premium",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/suite/suite-02.jpg",
            "public/suite/suite-03.jpg",
            "public/suite/suite-01.jpg",
        ],
    ),
    (
        "suite-premium-varanda",
        "Suíte Premium Varanda",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/suite/suite-03.jpg",
            "public/suite/suite-01.jpg",
            "public/suite/suite-02.jpg",
        ],
    ),
    (
        "suite-luxo",
        "Suíte Luxo",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/home/home-14.jpg",
            "public/suite/suite-01.jpg",
            "public/suite/suite-02.jpg",
        ],
    ),
    (
        "suite-luxo-varanda",
        "Suíte Luxo Varanda",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/home/home-18.jpg",
            "public/suite/suite-02.jpg",
            "public/suite/suite-03.jpg",
        ],
    ),
    (
        "suite-master",
        "Suíte Master",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/suite/suite-08.jpg",
            "public/suite/suite-01.jpg",
            "public/suite/suite-03.jpg",
        ],
    ),
    (
        "suite-master-varanda",
        "Suíte Master Varanda",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/home/home-13.jpg",
            "public/suite/suite-08.jpg",
            "public/suite/suite-02.jpg",
        ],
    ),
    (
        "suite-chale",
        "Chalé",
        "Casa Grande Hotel Resort & Spa",
        [
            "public/home/home-12.jpg",
            "public/suite/suite-03.jpg",
            "public/suite/suite-01.jpg",
        ],
    ),
]


def capa(caminho, w, h):
    im = Image.open(HOTEL / caminho).convert("RGB")
    escala = max(w / im.width, h / im.height)
    im = im.resize(
        (int(im.width * escala) + 1, int(im.height * escala) + 1), Image.LANCZOS
    )
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def b64(im):
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=72)
    return base64.b64encode(buf.getvalue()).decode()


for slug, titulo, sub, imgs in PAGINAS:
    # montagem: foto grande esquerda 720, duas empilhadas direita 480
    grande = capa(imgs[0], 720, 630)
    t1 = capa(imgs[1], 480, 315)
    t2 = capa(imgs[2], 480, 315)
    png = Image.new("RGB", (1200, 630), (29, 45, 29))
    png.paste(grande, (0, 0))
    png.paste(t1, (720, 0))
    png.paste(t2, (720, 315))
    faixa = Image.new("RGBA", (1200, 190), (29, 45, 29, 235))
    png.paste(
        Image.alpha_composite(
            png.crop((0, 440, 1200, 630)).convert("RGBA"), faixa
        ).convert("RGB"),
        (0, 440),
    )
    d = ImageDraw.Draw(png)
    d.text((48, 462), titulo, font=ImageFont.truetype(FONTE, 64), fill=(248, 244, 235))
    d.text((50, 545), sub, font=ImageFont.truetype(FONTE2, 30), fill=(220, 215, 200))
    logo = (
        Image.open(HOTEL / "public/logo.webp")
        .convert("RGBA")
        .resize((120, 120), Image.LANCZOS)
    )
    png.paste(logo, (1032, 462), logo)
    png.save(SAIDA / f"social-card-{slug}-pt.png")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#1D2D1D"/>
<image x="0" y="0" width="720" height="630" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64(grande)}"/>
<image x="720" y="0" width="480" height="315" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64(t1)}"/>
<image x="720" y="315" width="480" height="315" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64(t2)}"/>
<rect x="0" y="440" width="1200" height="190" fill="#1D2D1D" opacity="0.92"/>
<text x="48" y="525" font-family="PP Neue World Condensed, serif" font-size="64" fill="#F8F4EB">{titulo}</text>
<text x="50" y="575" font-family="PP Neue World, serif" font-size="30" fill="#DCD7C8">{sub}</text>
</svg>"""
    (SAIDA / f"social-card-{slug}-pt.svg").write_text(svg)
    print(slug, "ok")
