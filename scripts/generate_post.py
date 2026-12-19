#!/usr/bin/env python3
"""Create JOBFERRY drafts using the approved poster artwork."""
import argparse, json
from pathlib import Path
from datetime import date
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
VACANCY_TEMPLATES = {
    1: "36F64554-4FE5-48A4-9888-A046F06CAAD7.PNG",
    2: "7BF18732-98F7-4992-9FF0-8853E64306A4.PNG",
    3: "9C436A91-E9FA-4200-B5E4-E514D097D2B7.PNG",
}
PROMOTION_TEMPLATES = [
    ("Skills to New Opportunities Poster.png", "Turn Your Skills into New Opportunities", "Discover jobs that match your skills and goals."),
    ("Small Steps, Big Career Growth.png", "Small Steps. Big Career Growth.", "Keep learning, keep improving, and move closer to your dream job."),
    ("JobFerry Right People Team Poster.png", "Find the Right People for Your Team", "Post your jobs, reach qualified candidates, and hire with ease."),
]
NAVY = "#100B70"
CYAN = "#20B5F2"
INK = "#172033"

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def fit_font(draw, text, max_width, start, bold=True):
    size = start
    while size > 22:
        f = font(size, bold)
        if draw.textbbox((0, 0), text, font=f)[2] <= max_width:
            return f
        size -= 2
    return font(size, bold)

def vacancy_image(title, location, skill, template):
    path = ASSETS / VACANCY_TEMPLATES[template]
    if not path.exists():
        raise SystemExit(f"Approved hiring template missing: {path}")
    im = Image.open(path).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    # Clear only the old sample vacancy copy; preserve the approved logo,
    # curves, illustration, footer and overall layout.
    if template == 2:
        # Template 2 keeps the vacancy text on the right of the illustration.
        box = (int(.47*w), int(.43*h), int(.97*w), int(.77*h))
        x = int(.50*w); maxw = int(.45*w)
    else:
        # Templates 1 and 3 keep vacancy text on the left.
        box = (int(.045*w), int(.43*h), int(.64*w), int(.77*h))
        x = int(.07*w); maxw = int(.54*w)
    draw.rectangle(box, fill="white")
    words = title.strip().split()
    if not words:
        raise SystemExit("Vacancy title is required.")
    first = words[0]
    rest = " ".join(words[1:])
    top = int(.445*h)
    f1 = fit_font(draw, first, maxw, int(.060*w))
    draw.text((x, top), first, font=f1, fill=INK)
    if rest:
        f2 = fit_font(draw, rest, maxw, int(.052*w))
        draw.text((x, top + int(.085*h)), rest, font=f2, fill=CYAN)
    loc_y = top + int(.175*h)
    fl = fit_font(draw, location.strip(), maxw, int(.032*w), False)
    draw.text((x, loc_y), location.strip(), font=fl, fill="#111111")
    if template == 3 and skill.strip():
        y = loc_y + int(.055*h)
        draw.rounded_rectangle((x, y, min(w-int(.04*w), x+int(.48*w)), y+int(.048*h)), radius=5, fill="#FFF7DF")
        fs = fit_font(draw, skill.strip(), int(.44*w), int(.024*w), False)
        draw.text((x+int(.012*w), y+int(.007*h)), skill.strip(), font=fs, fill=INK)
    return im

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", default=date.today().isoformat())
    p.add_argument("--type", default="career_tip", choices=["career_tip", "vacancy"])
    p.add_argument("--title", default="")
    p.add_argument("--location", default="")
    p.add_argument("--skill", default="")
    p.add_argument("--out", default="output")
    a = p.parse_args()
    day = date.fromisoformat(a.date)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stem = f"jobferry-{a.date}"
    if a.type == "vacancy":
        if not a.title.strip() or not a.location.strip():
            raise SystemExit("Vacancy posts need a supplied job title and location.")
        template = (day.toordinal()-1) % 3 + 1
        im = vacancy_image(a.title, a.location, a.skill, template)
        headline = a.title.strip()
        caption = f"Hiring: {headline} | {a.location.strip()}" + (f" | Skill: {a.skill.strip()}" if a.skill.strip() else "")
        hashtags = "#JOBFERRY #Hiring #Jobs"
    else:
        index = day.toordinal() % len(PROMOTION_TEMPLATES)
        filename, headline, body = PROMOTION_TEMPLATES[index]
        source = ASSETS / filename
        if not source.exists():
            raise SystemExit(f"Approved promotion poster missing: {source}")
        im = Image.open(source).convert("RGB")
        template = f"promotion-{index+1}"
        caption = f"{headline}\n\n{body}\n\nFollow JOBFERRY for more career and hiring updates."
        hashtags = "#JOBFERRY #CareerGrowth #JobSearch #Hiring"
    im.save(out / f"{stem}.png", format="PNG", optimize=True)
    metadata = {"date": a.date, "type": a.type, "template": template, "headline": headline,
                "caption": caption, "hashtags": hashtags, "png": f"{stem}.png"}
    (out / f"{stem}.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Created {stem}.png and {stem}.json using approved artwork ({template}).")

if __name__ == "__main__":
    main()
