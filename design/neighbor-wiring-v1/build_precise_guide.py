from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="2860" viewBox="0 0 1600 2860"><defs><linearGradient id="blue" x2="0" y2="1"><stop stop-color="#9de1ff"/><stop offset=".45" stop-color="#38a9ef"/><stop offset="1" stop-color="#1772bd"/></linearGradient></defs><rect width="1600" height="2860" fill="#f3f6fa"/><style>text{font-family:Arial,sans-serif;fill:#152d43}.t{font-size:38px;font-weight:700}.h{font-size:29px;font-weight:700}.b{font-size:24px}.sm{font-size:21px}.white{fill:white}</style>']
def box(x,y,w,h,fill='#fff',stroke='#b8cad9',r=16):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
def txt(x,y,t,c='b',fill=None):s.append(f'<text x="{x}" y="{y}" class="{c}"'+(f' style="fill:{fill}"' if fill else '')+'>'+escape(t)+'</text>')
def circle(x,y,r,fill,stroke='#526678'):s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
def wire(points,col,w=7):s.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def resistor(x,y,value,scale=1):
 colors={'330Ω':['#f57c00','#f57c00','#171717','#171717','#713f20'],'1kΩ':['#713f20','#171717','#171717','#713f20','#713f20'],'10kΩ':['#713f20','#171717','#171717','#e22528','#713f20']}[value]
 s.append(f'<g transform="translate({x},{y}) scale({scale})">')
 wire([(0,30),(220,30)],'#718096',5);box(25,6,170,48,'url(#blue)','#2472ac',22)
 for xx,col in zip([47,72,97,122,167],colors):s.append(f'<rect x="{xx}" y="7" width="10" height="46" fill="{col}"/>')
 s.append('</g>')
def terminal(x,y,label):circle(x,y,8,'#d5dee6');txt(x+15,y+7,label,'sm')
red='#cf3035';black='#253545';orange='#d97906';green='#20874d';purple='#793fc4';data='#2870c3'
txt(45,55,'NEIGHBOR LIGHTS — PRECISE WIRING GUIDE','t');txt(45,94,'Blue five-band resistors • terminal positions simplified • power OFF while wiring','b')
box(25,115,1550,425);txt(48,157,'1  POWER — LIGHTS OFF LEAVES THE ESP32 POWERED','h')
box(55,190,230,220,'#dce3e8');txt(78,230,'12V SUPPLY','h')
for yy in range(250,325,15):
 for xx in range(75,265,20):box(xx,yy,10,5,'#6e7b86','#6e7b86',1)
terminal(90,373,'+12V');terminal(206,373,'GND')
box(345,205,150,70,'#303e4a');txt(375,247,'FUSE','b','#fff');wire([(90,373),(90,310),(320,310),(320,240),(345,240)],red)
wire([(495,240),(550,240),(550,192),(1460,192),(1460,235)],red);circle(550,240,8,red)
box(1250,235,270,95,'#e1eddc');txt(1270,274,'PIXELS VIA 3-POSITION','sm');txt(1270,308,'+12V / GND (see section 4)','sm')
wire([(206,373),(206,439),(1460,439),(1460,330)],black)
box(600,245,315,175,'#b5d8ee');txt(625,278,'LM2596 BUCK','h');circle(750,340,34,'#555f69');box(835,295,38,30,'#2874ba');txt(612,310,'IN+','sm');txt(612,389,'IN−','sm');txt(840,350,'OUT+','sm');txt(840,398,'OUT−','sm')
wire([(550,240),(550,302),(600,302)],red);wire([(540,439),(540,382),(600,382)],black);circle(540,439,7,black)
box(1000,350,230,130,'#c9e4d0');txt(1020,386,'ESP32 carrier','b');txt(1020,424,'5V','sm');txt(1020,463,'GND','sm')
wire([(915,342),(960,342),(960,418),(1000,418)],orange);wire([(915,392),(945,392),(945,460),(1000,460)],black)
wire([(960,342),(960,220)],orange);txt(978,220,'5V to buffer + green LED','sm')
wire([(945,460),(945,496)],black);txt(975,501,'Common GND for every section','sm')
txt(55,502,'Measure buck OUT = 5.0V first. Fuse for the wire/load; pixel current bypasses the perfboard.','sm')
box(25,560,1550,680);txt(48,603,'2  DATA BUFFER — ON PERFBOARD','h');txt(48,638,'74AHCT125N in DIP-14 socket • notch at TOP • pin numbers shown from above','b')
box(480,680,300,480,'#e7d6a7','#bda56d');
for xx in range(495,770,20):
 for yy in range(695,1150,20):circle(xx,yy,2,'#bba16d','#bba16d')
box(565,713,120,350,'#26343e','#526678',5);circle(625,714,13,'#e7d6a7','#e7d6a7');txt(588,748,'notch','sm','#fff')
for i in range(7):
 yy=775+i*40
 box(548,yy-6,17,12,'#bdc7d0','#bdc7d0',1);box(685,yy-6,17,12,'#bdc7d0','#bdc7d0',1)
 txt(577,yy+7,str(i+1),'sm','#fff');txt(653,yy+7,str(14-i),'sm','#fff')
# actual used pin wiring, routes avoid shared crossings
wire([(548,815),(450,815),(450,720),(75,720)],green);txt(60,693,'ESP32 terminal 18','b')
wire([(548,855),(350,855)],data);resistor(130,825,'330Ω');wire([(130,855),(75,855)],data);txt(65,905,'330Ω → 3-position DATA','b')
wire([(450,815),(450,940),(350,940)],green);circle(450,815,7,green);resistor(130,910,'10kΩ');wire([(130,940),(75,940),(75,1110),(450,1110),(450,1015),(548,1015)],black);txt(80,1002,'10kΩ: input → GND','sm')
wire([(548,775),(505,775),(505,1090),(450,1090)],black);circle(450,1090,6,black)
wire([(702,775),(815,775)],orange);txt(705,748,'+5V','sm')
# capacitor physical disc with separated leads and pin references
circle(730,920,24,'#edaa43');txt(713,927,'104','sm');wire([(718,943),(718,1090),(505,1090)],black,5);wire([(742,943),(765,943),(765,775)],orange,5);circle(765,775,6,orange)
txt(60,1188,'Wire crossings without a dot are separate insulated wires. Perfboard holes are NOT connected internally.','sm')
box(900,690,625,230,'#e8f0f6');txt(925,728,'Connections to check','h')
for i,t in enumerate(['14 → 5V     7 → GND     1 → GND','2 ← ESP32 terminal 18','3 → 330Ω → pixel DATA','100nF (104): between pins 14 and 7']):txt(925,771+i*37,t,'b')
box(900,945,625,210,'#e8f0f6');txt(925,984,'Unused channels (wires omitted)','h')
for i,t in enumerate(['4, 10, 13 → 5V','5, 9, 12 → GND','6, 8, 11 → leave unconnected']):txt(925,1027+i*37,t,'b')
box(25,1260,1550,530);txt(48,1302,'3  BUTTONS + INDICATORS','h')
box(50,1325,490,350,'#ecf1f6');txt(70,1361,'CASE SIDE','h')
circle(95,1410,24,'#3d8ac9');txt(137,1403,'MODE — momentary','b');txt(137,1440,'Contacts: GPIO32 ↔ GND','sm')
circle(95,1508,29,'#c3cbd2');circle(95,1508,21,'#2e9de2');txt(137,1495,'LIGHTS — latching','b');txt(137,1531,'COM → GND; NO → GPIO33','sm');txt(137,1565,'NC unused; verify actual terminals','sm');txt(70,1617,'Pressed ON / released OFF','b');txt(70,1650,'12V ring wiring pending — separate from GPIO','sm')
box(560,1325,370,350,'#f1e4c5');txt(580,1361,'SMALL PERFBOARD BUTTONS','sm')
for yy,label,dest in [(1430,'RESET','EN ↔ GND'),(1550,'BOOT','0 ↔ GND (NOT D0)')]:
 box(590,yy-30,60,60,'#c2cad0');circle(620,yy,18,'#394b58');txt(675,yy-4,label,'b');txt(675,yy+28,dest,'sm')
box(950,1325,600,350,'#ecf1f6');txt(970,1361,'INDICATORS — EACH HAS ITS OWN 1kΩ','sm')
for yy,label,source,col in [(1418,'POWER','5V', '#54bd65'),(1555,'STATUS','GPIO25','#f4cb39')]:
 txt(970,yy-20,source,'sm');wire([(970,yy),(1070,yy)],orange if source=='5V' else purple);resistor(1070,yy-30,'1kΩ');wire([(1290,yy),(1340,yy)],black)
 circle(1365,yy,22,col);wire([(1387,yy),(1510,yy)],black);txt(1450,yy-15,'GND','sm');txt(1330,yy+52,label,'sm');txt(970,yy+52,'1kΩ','sm');txt(1318,yy-13,'+','sm');txt(1395,yy-13,'−','sm')
txt(55,1720,'LIGHTS is a software input. ESP32 stays powered. Never connect the 12V ring to a GPIO.','b');txt(55,1758,'MODE / LIGHTS / STATUS require firmware support. Check button contacts before connecting.','sm')
box(25,1810,1550,365);txt(48,1854,'FIVE-BAND COLOR REFERENCE — brown last band = 1% assumed','h')
for yy,val,label in [(1900,'330Ω','330Ω: orange / orange / black / black / brown'),(1980,'1kΩ','1kΩ: brown / black / black / brown / brown'),(2060,'10kΩ','10kΩ: brown / black / black / red / brown')]:
 resistor(50,yy-35,val,1.35);txt(395,yy+10,label,'h')
txt(55,2150,'Blue body does not determine tolerance. Read toward the spaced fifth band; verify actual parts.','sm')
box(25,2195,1550,635);txt(48,2238,'4  BLUE SCREW TERMINALS — MATCHING YOUR PHOTO','h')
txt(48,2274,'Proposed labels: 3-position above 2-position, screws facing you as in the photo.','b')
def blueblock(x,y,labels):
 box(x,y,150,len(labels)*65,'#2378ca','#15568e',5)
 for i,label in enumerate(labels):
  yy=y+32+i*65
  circle(x+48,yy,20,'#ccd4da');wire([(x+35,yy+10),(x+61,yy-10)],'#56616a',4)
  txt(x+82,yy+8,str(i+1),'b','#fff')
blueblock(600,2310,['+12V','GND','DATA']);txt(600,2300,'3-POSITION: PIXEL OUTPUT','sm')
for i,(left,right,col) in enumerate([
 ('From protected +12V distribution','To pixel +12V',red),
 ('From common GND distribution','To pixel GND',black),
 ('From buffer pin 3 through 330Ω','To pixel DATA input',data)]):
 yy=2342+i*65
 wire([(535,yy),(600,yy)],col);wire([(750,yy),(835,yy)],col)
 txt(55,yy+8,left,'b');txt(850,yy+8,right,'b')
blueblock(600,2550,['+12V','GND']);txt(600,2540,'2-POSITION: POWER INPUT','sm')
for i,(left,right,col) in enumerate([
 ('PSU +12V through suitable fuse','+12V distribution + buck IN+',red),
 ('PSU GND','Common GND + buck IN−',black)]):
 yy=2582+i*65
 wire([(535,yy),(600,yy)],col);wire([(750,yy),(835,yy)],col)
 txt(55,yy+8,left,'b');txt(850,yy+8,right,'b')
txt(55,2734,'Join the +12V and GND paths with suitably sized insulated wires BELOW the board.','b')
txt(55,2772,'Do not carry pixel current through perfboard pads. Terminal current / wire ratings still need checking.','sm')
txt(55,2805,'Terminal order is a proposed assignment, not a reading of existing solder joints. Check before connecting.','sm')
s.append('</svg>');(p/'precise-wiring-guide.svg').write_text('\n'.join(s))
