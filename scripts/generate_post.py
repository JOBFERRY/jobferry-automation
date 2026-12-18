#!/usr/bin/env python3
"""Create a JOBFERRY social post as editable SVG plus PNG preview.

No paid API or image-generation service is used. Vacancy posts are never invented:
they require supplied vacancy data. The daily workflow uses this script for
career-tip / employer-awareness artwork until a real vacancy feed is connected.
"""
import argparse, html, json, os
from pathlib import Path
from datetime import date

NAVY="#100B70"; CYAN="#20B5F2"; ICE="#EAF4FF"; MINT="#E7F5EF"
LAV="#F0EBFF"; YELLOW="#FFF7DF"; INK="#172033"; MUTED="#586174"

TIPS=[
 ("A stronger resume starts with clarity","Keep your resume easy to scan. Use clear headings and short bullet points.","RESUME TIP"),
 ("Prepare before the interview","Read the job description and prepare examples from your own experience.","INTERVIEW TIP"),
 ("Make your skills easy to find","Add relevant skills near the top of your resume and support them with examples.","CAREER TIP"),
 ("Follow up with confidence","After an interview, send a short thank-you message and stay professional.","JOB SEARCH TIP"),
 ("Build one skill at a time","Choose one useful skill, practise it regularly and show what you have learned.","CAREER GROWTH"),
 ("Keep your profile up to date","Review your contact details, experience and skills before applying.","JOB SEARCH TIP"),
 ("Use specific work examples","Describe what you did, the tools you used and the result you achieved.","RESUME TIP"),
]
PALETTES=[(ICE,"#D8ECFF"),(LAV,"#E5DDFB"),(MINT,"#D5EFE2"),("#FFF1E8","#FFE0D0")]

def e(s): return html.escape(str(s), quote=True)
def wrap(s, limit=28):
    words=s.split(); lines=[]; cur=""
    for w in words:
        if cur and len(cur)+len(w)+1>limit: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines[:3]

def build_svg(kind, headline, body, date_label, variant=0, skill="", location=""):
    # Vacancy template colours are fixed to the three approved JOBFERRY layouts.
    if kind=="vacancy":
        template=(variant%3)+1
        bg, accent=[(ICE,"#D8ECFF"),(LAV,"#E5DDFB"),(MINT,"#D5EFE2")][template-1]
        if template==1: shape='<path d="M0 0 H460 Q360 120 0 255Z" fill="'+bg+'"/>'
        elif template==2: shape='<path d="M1080 0 H570 Q650 120 1080 265Z" fill="'+bg+'"/>'
        else: shape='<path d="M0 0 H460 Q360 120 0 255Z" fill="'+bg+'"/>'
        sub=f'<text x="78" y="470" font-size="34" fill="{INK}">{e(location)}</text>'
        if template==3 and skill:
            sub+=f'<rect x="75" y="505" width="600" height="54" rx="8" fill="{YELLOW}"/><text x="95" y="542" font-size="25" fill="{INK}">Skill: {e(skill)}</text>'
        title_y=405
    else:
        bg, accent=PALETTES[variant%len(PALETTES)]
        template=(variant%3)+1
        shape=('<path d="M0 0 H450 Q350 130 0 250Z" fill="'+bg+'"/>' if template!=2 else '<path d="M1080 0 H590 Q680 130 1080 260Z" fill="'+bg+'"/>')
        sub=""
        title_y=360
    title_lines=wrap(headline, 24 if kind=="vacancy" else 26)
    title_svg="".join(f'<text x="76" y="{title_y+i*72}" font-size="54" font-weight="800" fill="{NAVY}">{e(line)}</text>' for i,line in enumerate(title_lines))
    body_lines=wrap(body, 39)
    body_svg="".join(f'<text x="80" y="{610+i*43}" font-size="27" fill="{INK}">{e(line)}</text>' for i,line in enumerate(body_lines))
    # Fresh, original geometric character illustration; pose/accessories rotate by variant.
    cx=815+(variant%2)*18; arm=variant%3
    art=f"""
    <ellipse cx="{cx}" cy="825" rx="145" ry="22" fill="#DDE5F0"/>
    <path d="M{cx-92} 570 Q{cx} 510 {cx+92} 570 L{cx+112} 810 L{cx-112} 810Z" fill="{accent}" stroke="{NAVY}" stroke-width="8"/>
    <circle cx="{cx}" cy="455" r="83" fill="#F2C7A5" stroke="{NAVY}" stroke-width="8"/>
    <path d="M{cx-80} 445 Q{cx-72} 350 {cx+12} 365 Q{cx+84} 370 {cx+83} 445 Q{cx+20} 405 {cx-80} 445Z" fill="#26324B"/>
    <circle cx="{cx-28}" cy="462" r="7" fill="{NAVY}"/><circle cx="{cx+28}" cy="462" r="7" fill="{NAVY}"/>
    <path d="M{cx-20} 500 Q{cx} 518 {cx+22} 498" fill="none" stroke="#A65D55" stroke-width="6" stroke-linecap="round"/>
    <path d="M{cx-78} 605 L{cx-145} {690+arm*15} L{cx-125} {710+arm*15} L{cx-35} 660 M{cx+78} 605 L{cx+145} {690-arm*12} L{cx+124} {710-arm*12} L{cx+35} 660" fill="none" stroke="{NAVY}" stroke-width="24" stroke-linecap="round"/>
    <path d="M{cx-65} 810 L{cx-80} 925 L{cx-25} 925 L{cx} 810 M{cx+25} 810 L{cx+45} 925 L{cx+100} 925 L{cx+65} 810" fill="{NAVY}"/>
    <path d="M{cx-92} 925 L{cx-10} 925 L{cx-4} 950 L{cx-110} 950Z M{cx+38} 925 L{cx+112} 925 L{cx+130} 950 L{cx+44} 950Z" fill="#26324B"/>
    """
    logo_path=Path("assets/jobferry-logo.svg")
    if logo_path.exists():
        logo='<image href="jobferry-logo.svg" x="720" y="42" width="300" height="78" preserveAspectRatio="xMaxYMid meet"/>'
    else:
        logo=f'<text x="1000" y="92" text-anchor="end" font-size="38" font-weight="800" fill="{NAVY}">JOB<tspan fill="{CYAN}">FERRY</tspan></text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080">
    <rect width="1080" height="1080" fill="#FFFFFF"/>{shape}{logo}
    <text x="78" y="190" font-size="43" font-weight="800" fill="{CYAN}">WE'RE HERE FOR YOUR NEXT STEP</text>
    {title_svg}{sub}{body_svg}
    <g>{art}</g>
    <rect x="0" y="990" width="1080" height="90" fill="{bg}"/>
    <text x="540" y="1045" text-anchor="middle" font-size="22" font-weight="700" fill="{NAVY}">9646222295  •  info@jobferry.in  •  www.jobferry.in</text>
    </svg>'''

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--date",default=date.today().isoformat())
    ap.add_argument("--type",default="career_tip",choices=["career_tip","vacancy"])
    ap.add_argument("--title",default="")
    ap.add_argument("--location",default="")
    ap.add_argument("--skill",default="")
    ap.add_argument("--out",default="output")
    a=ap.parse_args()
    d=date.fromisoformat(a.date); idx=d.toordinal()%len(TIPS); headline,body,kicker=TIPS[idx]
    if a.type=="vacancy":
        if not a.title.strip() or not a.location.strip(): raise SystemExit("Vacancy posts need a real supplied title and location.")
        headline=a.title.strip(); body=""; kicker="WE'RE HIRING"
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    svg=build_svg(a.type,headline,body,d.strftime("%d %b %Y"),d.toordinal()%4,a.skill,a.location)
    stem=f"jobferry-{d.isoformat()}"
    (out/f"{stem}.svg").write_text(svg,encoding="utf-8")
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode(),write_to=str(out/f"{stem}.png"),output_width=1080,output_height=1080)
    except ImportError:
        print("SVG created. Install cairosvg to render PNG for Meta publishing.")
    caption=(f"Hiring: {headline} | {a.location}"+(f" | Skill: {a.skill}" if a.skill else "") if a.type=="vacancy"
             else f"{headline}\n\n{body}\n\nFollow JOBFERRY for more career tips and job updates.")
    hashtags="#JOBFERRY #CareerTips #CareerGrowth #JobSearch #InterviewTips" if a.type!="vacancy" else "#JOBFERRY #Hiring #Jobs"
    (out/f"{stem}.json").write_text(json.dumps({"date":a.date,"type":a.type,"headline":headline,"caption":caption,"hashtags":hashtags,"svg":f"{stem}.svg","png":f"{stem}.png"},indent=2),encoding="utf-8")
    print(f"Created {out}/{stem}.svg, PNG (if cairosvg installed), and JSON caption.")

if __name__=="__main__": main()
