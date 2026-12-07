import os
from xml.sax.saxutils import escape
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(A, exist_ok=True)
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SANS = "'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
CY, VI, BG, PN, BD, TX, MU = "#00F2FE", "#7C3AED", "#0B0F19", "#111827", "#1F2937", "#E5E7EB", "#9CA3AF"
DEFS = f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VI}"/></linearGradient><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B0F19"/><stop offset="1" stop-color="#0F1A2E"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#162033" stroke-width="1"/></pattern></defs>'
def w(name, body, W, H, title=""):
    ttl = f"<title>{escape(title)}</title>" if title else ""
    with open(os.path.join(A, name), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">{ttl}{DEFS}{body}</svg>')
def t(x, y, s, size=14, fill=TX, font=SANS, weight=400, anchor="start", ls=0):
    s = escape(s)
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>'
def chip(x, y, s, col=CY):
    wd = len(s) * 7.9 + 24
    return f'<rect x="{x}" y="{y}" width="{wd:.0f}" height="28" rx="14" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-opacity="0.55"/>' + t(x + wd / 2, y + 19, s, 12.5, TX, MONO, 500, "middle"), wd

# ---------- HERO ----------
nodes = [(760,70),(850,40),(940,90),(1040,50),(1120,110),(800,150),(900,170),(1000,150),(1090,200),(770,240),(870,260),(980,240),(1070,280),(1150,230)]
edges = [(0,1),(1,2),(2,3),(3,4),(0,5),(1,6),(2,6),(2,7),(3,7),(4,8),(5,6),(6,7),(7,8),(5,9),(6,10),(7,11),(8,12),(9,10),(10,11),(11,12),(8,13),(4,13),(12,13)]
b = f'<rect width="1200" height="320" rx="20" fill="url(#bgg)"/><rect width="1200" height="320" rx="20" fill="url(#grid)"/><rect x="0.5" y="0.5" width="1199" height="319" rx="20" fill="none" stroke="{BD}"/>'
for i,(a,c) in enumerate(edges):
    (x1,y1),(x2,y2) = nodes[a], nodes[c]
    b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{CY}" stroke-opacity="0.22"/>'
    if i % 3 == 0:
        b += f'<circle r="2.6" fill="{CY}"><animateMotion dur="{2.5+i%4*0.6:.1f}s" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>'
for i,(x,y) in enumerate(nodes):
    col = CY if i % 2 == 0 else VI
    b += f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"><animate attributeName="r" values="4;8;4" dur="{2+i%3}s" begin="{i*0.2:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0.45;1" dur="{2+i%3}s" begin="{i*0.2:.1f}s" repeatCount="indefinite"/></circle>'
b += t(56,70,"$ whoami",15,CY,MONO,500) + f'<rect x="140" y="57" width="9" height="16" fill="{CY}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>'
b += t(56,140,"ANKIT SINGH",52,"#FFFFFF",SANS,800,ls=1) + t(56,196,"RAWAT",52,"url(#g)",SANS,800,ls=1)
b += t(56,232,"Full Stack Engineer  ·  IoT × AI Systems Builder",18,MU,SANS,500)
x = 56
for s,c in [("MERN",CY),("IoT",VI),("AI Integration",CY),("Patent Filed",VI)]:
    g,wd = chip(x,258,s,c); b += g; x += wd + 10
w("hero.svg", b, 1200, 320, "Ankit Singh Rawat - Full Stack Engineer, IoT x AI Systems Builder")

# ---------- DIVIDER ----------
w("divider.svg", f'<rect y="8" width="1200" height="2" fill="url(#g)" opacity="0.5"/><circle cy="9" r="5" fill="{CY}"><animate attributeName="cx" values="0;1200" dur="4s" repeatCount="indefinite"/></circle>', 1200, 18)

# ---------- ACHIEVEMENTS ----------
cards = [("trophy","INDIA INNOVATES 2026","National Finalist","Top finalist among 25,000+ registrations · Mar 2026",CY),
         ("medal","TECH EXPO · IIT GUWAHATI","4th Position","National-level tech showcase · Aug 2025",VI),
         ("doc","PATENT FILED","ResiDhan","AI & IoT-enabled stubble management · May 2025",CY)]
ICONS = {
    "trophy": '<path d="M8 3h14v9a7 7 0 0 1-14 0z"/><path d="M8 6H3v3a5 5 0 0 0 5 5M22 6h5v3a5 5 0 0 1-5 5"/><path d="M15 19v5M10 28h10"/>',
    "medal": '<circle cx="15" cy="19" r="8"/><path d="M9 2l4.5 9M21 2l-4.5 9"/><path d="M13 16.5l2-1.5v8" />',
    "doc": '<rect x="5" y="2" width="20" height="26" rx="3"/><path d="M10 10h10M10 15h10M10 20h6"/>',
}
b = ""
for i,(ic,k,v,d,c) in enumerate(cards):
    x = i*400
    b += f'<clipPath id="ac{i}"><rect x="{x+4}" y="4" width="388" height="192" rx="16"/></clipPath>'
    b += f'<rect x="{x+4}" y="4" width="388" height="192" rx="16" fill="{PN}" stroke="{BD}"/><rect x="{x+4}" y="4" width="388" height="5" fill="{c}" clip-path="url(#ac{i})"/>'
    b += f'<g transform="translate({x+30},34)" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{ICONS[ic]}</g>'
    b += t(x+30,106,k,12.5,c,MONO,600,ls=2) + t(x+30,142,v,26,"#FFFFFF",SANS,700)+ t(x+30,172,d,12.5,MU,SANS)
w("achievements.svg", b, 1200, 200, "Achievements")

# ---------- PROJECT CARDS ----------
def project(name, file, tag, sub, bullets, tags, status):
    H = 396
    b = f'<clipPath id="pc"><rect x="2" y="2" width="586" height="{H-4}" rx="18"/></clipPath>'
    b += f'<rect x="2" y="2" width="586" height="{H-4}" rx="18" fill="{PN}" stroke="{BD}"/><rect x="2" y="2" width="586" height="5" fill="url(#g)" clip-path="url(#pc)"/>'
    b += t(30,50,tag,12,CY,MONO,600,ls=2) + t(30,92,name,34,"#FFFFFF",SANS,800) + t(30,120,sub,14,MU,SANS)
    sw = len(status)*7.4+28
    b += f'<rect x="{560-sw:.0f}" y="28" width="{sw:.0f}" height="24" rx="12" fill="{VI}" fill-opacity="0.18" stroke="{VI}"/>' + t(560-sw/2,44,status,11.5,TX,MONO,600,"middle")
    for i,s in enumerate(bullets):
        y = 164+i*30
        b += f'<circle cx="38" cy="{y-4}" r="3.5" fill="{CY}"/>' + t(52,y,s,14.5,TX,SANS)
    x,y = 30,300
    for i,s in enumerate(tags):
        wd = len(s)*7.9+24
        if x+wd > 560: x,y = 30,y+36
        g,wd = chip(x,y,s,CY if i%2==0 else VI)
        b += g; x += wd+8
    assert y+28 <= H-12, "tags overflow card"
    w(file, b, 590, H, f"{name} project card")
project("FinMate","project-finmate.svg","PERSONAL FINANCE PLATFORM","Expense & budget management built for PG students",
  ["JWT authentication & secure sessions","Bill splitting and expense tracking","Analytics dashboards for spending insight","Rent reminders and savings goals"],
  ["React.js","Node.js","Express.js","MongoDB","JWT","REST API"],"SEP 2026")
project("ResiDhan","project-residhan.svg","SMART STUBBLE MANAGEMENT","Agri-residue marketplace connecting farmers & industries",
  ["Role-based dashboards and authentication","IoT-enabled residue quality monitoring","AI-powered residue classification","Multilingual chatbot for decision support"],
  ["React.js","Node.js","Express.js","MongoDB","IoT","AI/ML","REST API"],"PATENT FILED")

# ---------- STACK ----------
rows = [("LANGUAGES",["C++","JavaScript","SQL"]),("FRONTEND",["HTML","CSS","React.js","Tailwind CSS"]),
        ("BACKEND",["Node.js","Express.js","REST APIs","JWT"]),("DATABASES",["MongoDB","MySQL","Mongoose"]),
        ("TOOLS",["Git","GitHub","VS Code","Postman"]),("IOT & EMBEDDED",["Sensor Interfacing","Microcontrollers","Embedded Systems","Data Acquisition"])]
b = f'<rect x="1" y="1" width="1198" height="{len(rows)*64+28}" rx="18" fill="{PN}" stroke="{BD}"/>'
for i,(k,items) in enumerate(rows):
    y = 24+i*64
    b += t(34,y+30,k,12.5,CY,MONO,600,ls=2)
    x = 240
    for j,s in enumerate(items):
        g,wd = chip(x,y+10,s,CY if j%2==0 else VI); b += g; x += wd+12
    if i < len(rows)-1: b += f'<line x1="30" x2="1170" y1="{y+52}" y2="{y+52}" stroke="{BD}"/>'
w("stack.svg", b, 1200, len(rows)*64+30, "Tech stack")

# ---------- ARCHITECTURE ----------
def box(x,y,wd,h,title,sub,col):
    return f'<rect x="{x}" y="{y}" width="{wd}" height="{h}" rx="14" fill="{PN}" stroke="{col}" stroke-opacity="0.8"/>' + t(x+wd/2,y+h/2-3,title,15,"#FFFFFF",SANS,700,"middle") + t(x+wd/2,y+h/2+18,sub,11.5,MU,MONO,400,"middle")
def arrow(x1,y1,x2,y2):
    return f'<line marker-end="url(#ah)" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{CY}" stroke-width="2" stroke-dasharray="6 6"><animate attributeName="stroke-dashoffset" from="24" to="0" dur="1.2s" repeatCount="indefinite"/></line>'
b = f'<rect width="1200" height="400" rx="20" fill="url(#bgg)"/><rect width="1200" height="400" rx="20" fill="url(#grid)"/><rect x="0.5" y="0.5" width="1199" height="399" rx="20" fill="none" stroke="{BD}"/>'
b += f'<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{CY}"/></marker>'
b += t(36,46,"// RESIDHAN · HIGH-LEVEL SYSTEM FLOW",13,CY,MONO,600,ls=3)
b += box(36,150,200,100,"IoT Sensors","quality data",VI) + box(300,150,200,100,"Express API","REST · JWT",CY) + box(564,60,200,100,"AI Classifier","residue grading",VI) + box(564,240,200,100,"MongoDB","data layer",CY) + box(828,60,200,100,"Chatbot","multilingual",CY) + box(828,240,200,100,"React Dashboards","role-based",VI)
b += arrow(236,200,300,200) + arrow(500,180,564,120) + arrow(500,220,564,290) + arrow(764,110,828,110) + arrow(764,290,828,290) + arrow(664,160,664,240)
b += t(1100,200,"Farmers",13,TX,SANS,600,"middle") + t(1100,220,"↔ Industries",13,MU,SANS,400,"middle") + arrow(1028,290,1070,230)
w("architecture.svg", b, 1200, 400, "ResiDhan high-level system flow")

# ---------- ABOUT TERMINAL ----------
lines = [("$ cat about.json",CY),("{",MU),('  "role":       "Full Stack Developer (MERN) · IoT Enthusiast",',TX),('  "education":  "B.Tech ECE @ Lovely Professional University",',TX),
         ('  "location":   "Phagwara, Punjab, India",',TX),('  "building":   ["FinMate", "AI + IoT solutions"],',TX),('  "focus":      ["Problem Solving", "Analytical Thinking", "Teamwork"],',TX),
         ('  "open_to":    ["Internships", "Hackathons", "Open-source"]',TX),("}",MU)]
b = f'<rect width="1200" height="{len(lines)*30+70}" rx="16" fill="#0A0E17" stroke="{BD}"/><circle cx="30" cy="26" r="6" fill="#EF4444"/><circle cx="52" cy="26" r="6" fill="#F59E0B"/><circle cx="74" cy="26" r="6" fill="#22C55E"/>' + t(600,31,"ankit@portfolio: ~",12.5,MU,MONO,400,"middle")
D = len(lines)*0.35 + 0.6
for i,(s,c) in enumerate(lines):
    a, z = i*0.35/D, (i*0.35+0.2)/D
    b += f'<g><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{a:.4f};{z:.4f};1" dur="{D:.2f}s" begin="0s" fill="freeze"/>' + t(36,76+i*30,s.replace(" ","\u00a0"),15,c,MONO) + '</g>'
w("about.svg", b, 1200, len(lines)*30+70, "about.json terminal")
print("ok")
