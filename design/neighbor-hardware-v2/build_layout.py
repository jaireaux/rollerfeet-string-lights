from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="1250" viewBox="0 0 1500 1250"><rect width="1500" height="1250" fill="#f3f5f7"/><style>text{font-family:Arial,sans-serif;fill:#182c3d} .small{font-size:20px} .body{font-size:23px} .title{font-size:31px;font-weight:bold}</style>']
def rect(x,y,w,h,fill,stroke='#c6d2dc',r=16):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
def text(x,y,t,c='body'):s.append(f'<text x="{x}" y="{y}" class="{c}">{escape(t)}</text>')
def line(x1,y1,x2,y2,col='#526d82',width=4):s.append(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{col}" stroke-width="{width}"/>')
text(45,55,'NEIGHBOR KIT • FOUR BUTTONS + TWO INDICATORS','title');text(45,88,'Component layout and wiring destinations • 30 Nov 2026 • not to scale','small')
rect(35,115,1430,265,'#ffffff');text(60,152,'1   LARGE MODE / LIGHTS BUTTONS ON CASE SIDE','title')
rect(60,174,675,150,'#e8eef3');text(80,205,'CASE SIDE WALL • gland-hole positions to measure','small')
for x,label,pin,desc in [(100,'MODE','GPIO32 → GND','Next / hold: rejoin'),(405,'LIGHTS','GPIO33 → GND','Off-on / hold: dim')]:
 s.append(f'<circle cx="{x+40}" cy="244" r="22" fill="#c4d5e2" stroke="#526d82" stroke-width="3"/>');text(x+78,250,label);text(x,286,pin,'small');text(x,312,desc,'small')
for x,col,label,route in [(850,'#47b56a','POWER','5V → 1kΩ → LED'),(1170,'#f6c449','STATUS','25 → 1kΩ → LED')]:
 s.append(f'<circle cx="{x+60}" cy="206" r="22" fill="{col}" stroke="#263e50" stroke-width="2"/>');text(x+15,255,label);text(x-5,290,route,'small');text(x+8,318,'Cathode → GND','small')
text(65,352,'C3: select two individually tested momentary NO buttons. LED mounting positions still to choose.','small')
rect(35,400,1430,575,'#e8edf2');text(60,438,'2   EXISTING PRINTED TRAY v3','title')
rect(60,460,700,420,'#d8eadb','#648a6b');text(85,498,'CZH-LABS D-1356 + ESP32','title');text(85,530,'90 × 72.5 mm carrier • corner supports','small')
rect(90,555,220,265,'#c8d8e5');text(110,590,'WROOM-32D');rect(115,610,165,82,'#b6c4ce');text(128,657,'ESP32');text(110,755,'Micro-USB access','small')
rect(335,555,395,260,'#fff');
for i,t in enumerate(['18 → buffer input (pixel data)','25 → status LED resistor','32 / 33 → MODE / LIGHTS','EN / 0 → RESET / BOOT','5V ← buck output','GND ↔ common ground']):text(350,590+i*39,t,'small')
text(85,854,'Keep PCB antenna and USB access clear.','small')
rect(805,460,635,440,'#efe0b9','#a48b51');text(830,498,'50 × 70 mm PERFBOARD','title')
rect(830,525,275,115,'#add4ea');text(850,562,'LM2596 BUCK');text(850,595,'12V in → measured 5V out','small');text(850,622,'Insulating spacers / screws','small')
rect(1130,525,285,115,'#fff');text(1145,561,'LOW-CURRENT TERMINALS','small');text(1145,595,'12V / GND in','small');text(1145,622,'5V / GND out','small')
rect(830,665,275,120,'#c8d8e5');text(845,702,'74AHCT125N + socket');text(845,738,'100nF beside pins 14 / 7','small');text(845,770,'10kΩ: input → GND','small')
rect(1130,665,285,120,'#fff');text(1145,700,'330Ω: buffer → DATA','small');text(1145,737,'2 × 1kΩ LED resistors','small');text(1145,772,'Insulated panel leads','small')
for x,label,pin in [(830,'RESET','EN → button → GND'),(1130,'BOOT','0 → button → GND')]:
 rect(x,800,275,75,'#fff');s.append(f'<circle cx="{x+22}" cy="825" r="10" fill="#526d82"/>');text(x+43,832,label,'small');text(x+10,861,pin,'small')
text(830,892,'G5 small buttons on perfboard, reachable together','small')
line(760,705,805,705);text(595,932,'Interboard wires pass through existing open-top notch','small')
text(60,953,'Fuse holder secured below carrier with ties; lift carrier to service. Keep side-button leads clear of caps.','small')
rect(35,995,1430,205,'#fff');text(60,1035,'3   POWER PATH — HIGH CURRENT BYPASSES BOTH BOARDS','title')
text(60,1080,'12V PSU → correctly sized fuse → insulated power wiring → pixel +12V');text(60,1117,'PSU GND → pixel GND + buck GND + controller GND');text(60,1154,'Buck input branches from protected 12V distribution; size protection for every wire / connector.','small');text(60,1183,'Existing 20A fuse is NOT automatically the right value. Verify load, cable ratings and fuse-holder fit.','small')
text(45,1230,'Planned GPIO assignments / animation controls require firmware work. No tray CAD or production firmware changed.','small')
s.append('</svg>');(p/'hardware-layout.svg').write_text('\n'.join(s))
