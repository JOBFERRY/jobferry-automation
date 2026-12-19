#!/usr/bin/env python3
"""Generate JOBFERRY SVG artwork, PNG preview and caption metadata without paid APIs."""
import argparse, base64, html, json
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

def esc(value):
    return html.escape(str(value), quote=True)

def wrap(value, limit=25, max_lines=3):
    words=str(value).split(); lines=[]; line=""
    for word in words:
        if line and len(line)+len(word)+1>limit:
            lines.append(line); line=word
        else:
            line=(line+" "+word).strip()
    if line: lines.append(line)
    return lines[:max_lines]

def character(cx, accent, mirror=False):
    transform=f'transform="translate(1080 0) scale(-1 1)"' if mirror else ""
    return f"""
    <g {transform}>
      <ellipse cx="{cx}" cy="850" rx="140" ry="20" fill="#DDE5F0"/>
      <path d="M{cx-90} 590 Q{cx} 520 {cx+90} 590 L{cx+112} 815 L{cx-112} 815Z" fill="{accent}" stroke="{NAVY}" stroke-width="8"/>
      <circle cx="{cx}" cy="470" r="78" fill="#F2C7A5" stroke="{NAVY}" stroke-width="8"/>
      <path d="M{cx-77} 460 Q{cx-68} 365 {cx+10} 380 Q{cx+80} 385 {cx+78} 460 Q{cx+15} 420 {cx-77} 460Z" fill="#26324B"/>
      <circle cx="{cx-27}" cy="475" r="6" fill="{NAVY}"/><circle cx="{cx+27}" cy="475" r="6" fill="{NAVY}"/>
      <path d="M{cx-20} 510 Q{cx} 528 {cx+22} 508" fill="none" stroke="#A65D55" stroke-width="6" stroke-linecap="round"/>
      <path d="M{cx-78} 620 L{cx-145} 710 L{cx-124} 728 L{cx-35} 675 M{cx+78} 620 L{cx+145} 710 L{cx+124} 728 L{cx+35} 675" fill="none" stroke="{NAVY}" stroke-width="23" stroke-linecap="round"/>
      <path d="M{cx-65} 815 L{cx-80} 930 L{cx-25} 930 L{cx} 815 M{cx+25} 815 L{cx+45} 930 L{cx+100} 930 L{cx+65} 815" fill="{NAVY}"/>
      <path d="M{cx-92} 930 L{cx-10} 930 L{cx-4} 954 L{cx-110} 954Z M{cx+38} 930 L{cx+112} 930 L{cx+130} 954 L{cx+44} 954Z" fill="#26324B"/>
    </g>"""

def build_svg(kind, headline, body, date_label, template=1, skill="", location=""):
    palette={1:(ICE,"#D8ECFF"),2:(LAV,"#E5DDFB"),3:(MINT,"#D5EFE2")}
    bg,accent=palette[template]
    if template==2:
        curve='<path d="M1080 0 H570 Q650 120 1080 265Z" fill="'+bg+'"/>'
    else:
        curve='<path d="M0 0 H460 Q360 120 0 255Z" fill="'+bg+'"/>'

    if kind=="vacancy":
        if template==2:
            tx=585; anchor="start"; cx=265; mirror=False
            top='<text x="585" y="205" font-size="38" font-weight="800" fill="'+CYAN+'">WE’RE HIRING!!!</text>'
        else:
            tx=78; anchor="start"; cx=820; mirror=False
            top='<text x="78" y="205" font-size="38" font-weight="800" fill="'+CYAN+'">WE’RE HIRING!!!</text>'
        words=headline.split()
        first=esc(words[0]) if words else ""
        second=" ".join(words[1:])
        title_y=390
        title_svg=f'<text x="{tx}" y="{title_y}" text-anchor="{anchor}" font-size="58" font-weight="800" fill="{INK}">{first}</text>'
        if second:
            title_svg+=f'<text x="{tx}" y="{title_y+72}" text-anchor="{anchor}" font-size="58" font-weight="800" fill="{CYAN}">{esc(second)}</text>'
        sub=f'<text x="{tx}" y="545" text-anchor="{anchor}" font-size="34" fill="{INK}">{esc(location)}</text>'
        if template==3 and skill.strip():
            sub+=f'<rect x="{tx}" y="575" width="480" height="54" rx="6" fill="{YELLOW}"/><text x="{tx+16}" y="611" font-size="25" fill="{INK}">Skill: {esc(skill)}</text>'
        art=character(cx,accent,mirror)
    else:
        top=f'<text x="78" y="190" font-size="38" font-weight="800" fill="{CYAN}">{esc("CAREER TIP")}</text>'
        lines=wrap(headline,25,3)
        title_svg="".join(f'<text x="78" y="{350+i*70}" font-size="54" font-weight="800" fill="{NAVY}">{esc(line)}</text>' for i,line in enumerate(lines))
        body_lines=wrap(body,36,3)
        sub="".join(f'<text x="80" y="{610+i*42}" font-size="26" fill="{INK}">{esc(line)}</text>' for i,line in enumerate(body_lines))
        cx=820; art=character(cx,accent)
    # Use the original approved navy/cyan wordmark on the light post backgrounds.
    # Embed the JPG as a data URI so the SVG and PNG render reliably in GitHub Actions.
    logo_path=Path(__file__).resolve().parent.parent / "assets" / "final-logo-dark-blue copy.jpg"
    if logo_path.exists():
        logo_data=base64.b64encode(logo_path.read_bytes()).decode("ascii")
        logo=f'<image href="data:image/jpeg;base64,{logo_data}" x="735" y="42" width="285" height="75" preserveAspectRatio="xMaxYMid meet"/>'
    else:
        raise SystemExit(f"Required official JOBFERRY logo not found: {logo_path}")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080">
    <rect width="1080" height="1080" fill="#FFFFFF"/>{curve}{logo}{top}
    {title_svg}{sub}<g>{art}</g>
    <rect x="0" y="990" width="1080" height="90" fill="{bg}"/>
    <text x="540" y="1045" text-anchor="middle" font-size="22" font-weight="700" fill="{NAVY}">9646222295  •  info@jobferry.in  •  www.jobferry.in</text>
    </svg>'''

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--date",default=date.today().isoformat())
    parser.add_argument("--type",default="career_tip",choices=["career_tip","vacancy"])
    parser.add_argument("--title",default="")
    parser.add_argument("--location",default="")
    parser.add_argument("--skill",default="")
    parser.add_argument("--out",default="output")
    args=parser.parse_args()
    day=date.fromisoformat(args.date)
    template=(day.toordinal()-1)%3+1
    if args.type=="vacancy":
        if not args.title.strip() or not args.location.strip():
            raise SystemExit("Vacancy posts need a real supplied title and location.")
        headline=args.title.strip(); body=""
    else:
        headline,body,_=TIPS[day.toordinal()%len(TIPS)]
    svg=build_svg(args.type,headline,body,day.strftime("%d %b %Y"),template,args.skill,args.location)
    output=Path(args.out); output.mkdir(parents=True,exist_ok=True)
    stem=f"jobferry-{args.date}"
    (output/f"{stem}.svg").write_text(svg,encoding="utf-8")
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode(),write_to=str(output/f"{stem}.png"),output_width=1080,output_height=1080)
    caption=(f"Hiring: {headline} | {args.location}"+(f" | Skill: {args.skill}" if args.skill else "") if args.type=="vacancy"
             else f"{headline}\n\n{body}\n\nFollow JOBFERRY for more career tips and job updates.")
    hashtags="#JOBFERRY #CareerTips #CareerGrowth #JobSearch #InterviewTips" if args.type=="career_tip" else "#JOBFERRY #Hiring #Jobs"
    metadata={"date":args.date,"type":args.type,"template":template,"headline":headline,"caption":caption,"hashtags":hashtags,"svg":f"{stem}.svg","png":f"{stem}.png"}
    (output/f"{stem}.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    print(f"Created {stem}.svg, {stem}.png and {stem}.json using template {template}.")

if __name__=="__main__":
    main()
