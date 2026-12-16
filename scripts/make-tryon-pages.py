#!/usr/bin/env python3
"""Build the single-product pages used for the virtual try-on trial.

The Anywear widget only switches on for pages whose top-level JSON-LD is a
schema.org Product, so each garment needs its own page. The homepage's
ClothingStore JSON-LD does not qualify.

These pages are a trial: they are noindex, unlinked from the site, and not
in the sitemap. Edit PRODUCTS or the template below, then rerun:

    python3 scripts/make-tryon-pages.py
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "products"
SITE = "https://daralhaibatrading.com"
PHONE = "971508299582"
ANYWEAR = "https://anywear.decart.ai/widget/latest/anywear.js?domain=daralhaibatrading.com"
DECART_PRIVACY = "https://docs.platform.decart.ai/resources/privacy-policy"

# How to stand for each garment. Phone selfies show head to chest, so
# full-length garments need the phone propped up.
HEAD = ("Hold the phone at eye level, head and shoulders in view.",
        "أمسك الهاتف بمستوى العين، بحيث يظهر الرأس والكتفان.")
UPPER = ("Stand back so you are in view from the waist up.",
         "ابتعد قليلاً بحيث تظهر من الخصر إلى الأعلى.")
FULL = ("Prop the phone up and step back so your whole body is in view.",
        "ثبّت الهاتف وابتعد حتى يظهر جسمك كاملاً.")

PRODUCTS = [
    # slug, name, Arabic name, image, alt, description, framing
    ("bisht", "Bisht", "البشت", "bisht.webp",
     "Bisht — light formal cloak with gold zari trim, worn over a white kandoura",
     "A light, finely woven cloak worn over the kandoura for weddings, Eid and formal "
     "occasions. Made in black, brown, beige or cream, with gold or silver trim.", UPPER),
    ("farwa", "Farwa", "الفروة", "farwa.webp",
     "Farwa — heavier pale gold cloak with gold trim, worn over a kandoura",
     "A heavier, closely woven cloak worn over the kandoura in cold weather. Made in any "
     "colour, with trim chosen to match.", UPPER),
    ("sadiri", "Sadiri", "الصديري", "sadiri.webp",
     "Sadiri — hand-embroidered waistcoat worn over the kandoura",
     "A waistcoat worn over the kandoura, hand-embroidered and cut close for formal "
     "occasions. Cream, white or any colour, with embroidery to match.", UPPER),
    ("ghutra", "Ghutra / Shimagh", "الغترة والشماغ", "ghutra.webp",
     "Ghutra and red-and-white shimagh head scarves, folded",
     "A versatile and iconic scarf, traditionally worn as a head covering in the Middle "
     "East. Plain white, red-and-white check, or any colour on request.", HEAD),
    ("ighal", "Ighal", "العقال", "ighal-new.webp",
     "Ighal — hand-braided black cord worn over the ghutra",
     "Hand-braided cords worn over the ghutra. Classic black, or any colourway you "
     "bring us.", HEAD),
    ("kufi", "Kufi / Gahfiya", "القحفية والكوفية", "kufi.webp",
     "Kufi / gahfiya cap in white openwork embroidery",
     "Traditional head covering worn by men, in a wide range of weaves and finishes. "
     "White and cream as standard, or any colour on request.", HEAD),
    ("kandoura", "Kandoura", "الكندورة", "kandoura-product.webp",
     "White kandoura (thobe) by Dar Al Haiba, Dubai",
     "Also known as a Thobe or Dishdasha, a long, flowing robe traditionally worn by men "
     "in the Gulf region. Available in white, beige, grey or any shade you choose.", FULL),
]


def wa(text):
    return f"https://wa.me/{PHONE}?text={quote(text, safe='')}"


def page(slug, name, name_ar, image, alt, desc, framing):
    e = html.escape
    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Product",
        "name": name,
        "alternateName": name_ar,
        "image": f"{SITE}/assets/{image}",
        "description": desc,
        "url": f"{SITE}/products/{slug}.html",
        "category": "Traditional Arabic menswear",
        "brand": {"@type": "Brand", "name": "Dar Al Haiba"},
    }, ensure_ascii=False, indent=2).replace("</", "<\\/")
    enquire = wa(f"Hello Dar Al Haiba, I tried on the {name} online and would like to enquire.")
    fitting = wa("Hello Dar Al Haiba, I would like to book a fitting.")
    tip_en, tip_ar = framing
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>{e(name)} — Try it on — Dar Al Haiba</title>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<!-- Try-on trial page: kept out of search until the trial is approved. -->
<meta name="robots" content="noindex, nofollow" />
<meta name="theme-color" content="#FBF8F2" />
<meta property="og:type" content="product" />
<meta property="og:title" content="{e(name)} — Dar Al Haiba" />
<meta property="og:image" content="{SITE}/assets/{image}" />
<link rel="icon" href="../favicon-64.png" sizes="64x64" type="image/png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="" />
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Jost:wght@300;400;500&family=Noto+Kufi+Arabic:wght@300;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="product.css" />
<script type="application/ld+json">
{json_ld}
</script>
</head>
<body>
<header class="pp-header">
  <a class="pp-brand" href="../">Dar Al Haiba</a>
  <span class="pp-test">Try-on trial</span>
</header>
<main class="pp-main">
  <div class="pp-photo">
    <img src="../assets/{image}" alt="{e(alt)}" width="1024" height="1536" fetchpriority="high" />
  </div>
  <div>
    <p class="pp-eyebrow">Virtual try-on</p>
    <h1 class="pp-title">{e(name)}</h1>
    <p class="pp-title-ar" lang="ar" dir="rtl">{e(name_ar)}</p>
    <p class="pp-desc">{e(desc)}</p>

    <section class="pp-box">
      <h2>How to try it on</h2>
      <p>Tap the Try On button and allow camera access. {e(tip_en)}</p>
      <p class="pp-ar" lang="ar" dir="rtl">اضغط على زر التجربة واسمح باستخدام الكاميرا. {e(tip_ar)}</p>
    </section>

    <section class="pp-box">
      <h2>Your camera and privacy</h2>
      <p>Try-on is provided by Decart (Anywear). Your camera video is sent to their servers to
        draw the garment on you; Dar Al Haiba does not see or keep it.
        <a href="{DECART_PRIVACY}" target="_blank" rel="noopener">Decart's privacy policy</a>.</p>
      <p>This is a style preview made by AI. Colours and trim may differ from the real garment,
        and it does not show fit. Every piece is tailored to you in store.</p>
      <p class="pp-ar" lang="ar" dir="rtl">تقدّم خدمة التجربة شركة Decart (Anywear)، ويُرسل فيديو الكاميرا إلى خوادمها
        لعرض القطعة عليك، ولا تطّلع عليه دار الهيبة ولا تحتفظ به. هذه معاينة للشكل بالذكاء الاصطناعي،
        وقد تختلف الألوان والحواشي عن القطعة الحقيقية، ولا تُظهر المقاس.</p>
    </section>

    <div class="pp-actions">
      <a class="pp-btn pp-btn-dark" href="{fitting}" target="_blank" rel="noopener">Book a fitting</a>
      <a class="pp-btn pp-btn-line" href="{enquire}" target="_blank" rel="noopener" data-enquire="{e(name)}">Enquire on WhatsApp</a>
    </div>
  </div>
</main>
<script src="{ANYWEAR}" async></script>
</body>
</html>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PRODUCTS:
        (OUT / f"{p[0]}.html").write_text(page(*p), encoding="utf-8")
        print(f"public/products/{p[0]}.html")


if __name__ == "__main__":
    main()
