from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=1024; H=1024
IVORY=(243,234,216); PAPER=(252,248,238); INK=(29,39,51); DARK=(35,48,68)
SLATE=(43,58,74); RUST=(184,74,43); TEAL=(23,107,107); GOLD=(201,151,0)
RED=(165,38,38); GREEN=(52,110,64); PURPLE=(96,66,128); BLUE=(44,88,150)
SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,int(s))
img=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(img)
def wrap(text,font,width,maxlines=3):
    words=text.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines[:maxlines]
def text(x,y,s,font,fill=INK,anchor=None):
    d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def block(x,y,s,font,width,fill=INK,lh=13,maxlines=3):
    for i,ln in enumerate(wrap(s,font,width,maxlines)):
        text(x,y+i*lh,ln,font,fill)
    return y+len(wrap(s,font,width,maxlines))*lh
def crenel(x,y,w,color,h=9,step=18):
    for cx in range(int(x),int(x+w)-8,step):
        d.rectangle([cx,y,cx+10,y+h],fill=color)
def bastion(x,y,w,h,fill=PAPER,band=RUST):
    d.rounded_rectangle([x,y,x+w,y+h],radius=7,fill=fill,outline=(190,175,150),width=1)
    d.rectangle([x,y,x+w,y+13],fill=band)
    crenel(x+4,y-6,w-8,band,h=7,step=17)
def badge(x,y,n,color=RUST,r=11):
    d.ellipse([x-r,y-r,x+r,y+r],fill=color,outline=PAPER,width=2)
    text(x,y,str(n),F(BOLD,11 if n<10 else 10),PAPER,anchor="mm")
# ticker strip on top
d.rectangle([0,0,W,32],fill=DARK)
d.rectangle([0,0,118,32],fill=RED)
text(59,16,"LIVE WIRE",F(BOLD,14),PAPER,anchor="mm")
tick="64 DEAD PAPUA-KENDARI \u00b7 11,111 DISPLACED \u00b7 SAROV 5 (THU) \u00b7 HORMUZ CLAIM \u00b7 US -6,000 \u00b7 RBI 6.00%"
text(126,16,tick,F(BOLD,13),IVORY,anchor="lm")
# KPI bastion strip
d.rectangle([0,32,W,62],fill=(232,219,192))
crenel(6,32,1012,DARK,h=6,step=22)
kpis=[("64","dead series"),("11,111","displaced"),("-6,000","US payrolls"),("6.00%","RBI repo"),("~$51,100","BTC Fri")]
kx=10
for val,lab in kpis:
    text(kx,40,val,F(BOLD,15),RUST)
    text(kx+d.textlength(val,font=F(BOLD,15))+5,44,lab,F(SANS,9.5),INK)
    kx+=148
d.rectangle([748,32,1024,62],fill=GOLD)
text(886,47,"ALSO TODAY  \u00b7  14\u201341",F(BOLD,14),DARK,anchor="mm")
# lead card, left
bastion(8,70,360,262,PAPER,RUST)
badge(30,96,1,RUST,13)
text(50,84,"INDONESIA \u00b7 PAPUA \u00b7 OFFICIAL",F(BOLD,11),RUST)
block(20,106,"62 dead in Papua, +2 in Kendari",F(SERIF,24),336,INK,27,2)
# mini scene: highland ridge, houses, tents
sx,sy,sw,sh=20,164,336,72
d.rectangle([sx,sy,sx+sw,sy+sh],fill=(214,226,220))
d.ellipse([sx+286,sy+8,sx+318,sy+40],fill=(232,178,76))
d.polygon([(sx,sy+sh),(sx+70,sy+18),(sx+140,sy+sh)],fill=(86,116,96))
d.polygon([(sx+90,sy+sh),(sx+190,sy+8),(sx+290,sy+sh)],fill=(62,94,78))
d.polygon([(sx+220,sy+sh),(sx+300,sy+30),(sx+sw,sy+sh)],fill=(102,132,104))
for hx in (36,86,150,214,272):
    d.rectangle([sx+hx,sy+50,sx+hx+24,sy+68],fill=(238,228,204),outline=INK)
    d.polygon([(sx+hx-3,sy+50),(sx+hx+12,sy+40),(sx+hx+27,sy+50)],fill=RUST)
for tx in (118,184,244):
    d.polygon([(sx+tx,sy+70),(sx+tx+13,sy+54),(sx+tx+26,sy+70)],fill=TEAL)
text(sx+6,sy+4,"WAMENA \u00b7 39 DEAD",F(BOLD,10),DARK)
# KPI row inside lead
for i,(v,l) in enumerate([("62+2=64","series dead"),("69","injured"),("11,111","displaced")]):
    cx=20+i*114
    d.rectangle([cx,242,cx+106,282],fill=DARK)
    text(cx+53,256,v,F(BOLD,17),GOLD,anchor="mm")
    text(cx+53,273,l,F(SANS,9),PAPER,anchor="mm")
block(20,288,"Police Fri. Main unrest 1\u20132 Dec \u2014 not all deaths on Friday. Reuters \u00b7 AP",F(SANS,10),336,INK,12,3)
# map, centre
mx,my,mw,mh=376,70,364,262
bastion(mx,my,mw,mh,(38,62,72),TEAL)
text(mx+14,my+18,"WHERE IT HAPPENED",F(BOLD,13),GOLD)
text(mx+mw-12,my+18,"pins = story no.",F(SANS,9.5),PAPER,anchor="ra")
# rough continents in normalised map coords
land=[[(.03,.32),(.10,.20),(.22,.15),(.30,.22),(.28,.34),(.22,.42),(.16,.40),(.13,.48),(.07,.44)],
[(.17,.52),(.25,.50),(.30,.60),(.27,.80),(.23,.94),(.19,.78),(.16,.62)],
[(.42,.30),(.46,.20),(.54,.16),(.70,.12),(.88,.16),(.94,.26),(.88,.36),(.82,.34),(.80,.46),(.74,.58),(.70,.48),(.66,.54),(.63,.44),(.58,.46),(.56,.38),(.50,.40),(.46,.36),(.42,.38)],
[(.44,.46),(.54,.44),(.58,.54),(.55,.74),(.50,.88),(.46,.72),(.43,.56)],
[(.79,.62),(.90,.60),(.95,.70),(.89,.83),(.80,.78)]]
for poly in land:
    pts=[(mx+14+px*(mw-28),my+42+py*(mh-58)) for px,py in poly]
    d.polygon(pts,fill=(240,230,205),outline=(120,140,128))
pins=[(1,.90,.64,RUST),(2,.63,.20,RED),(3,.565,.27,PURPLE),(4,.565,.40,RUST),(5,.635,.43,RED),
(6,.475,.235,BLUE),(7,.16,.33,TEAL),(8,.685,.46,GREEN),(9,.355,.50,GOLD),(10,.10,.38,PURPLE),
(11,.805,.375,BLUE),(12,.855,.295,RED),(13,.60,.475,GREEN)]
for n,px,py,c in pins:
    badge(mx+14+px*(mw-28),my+42+py*(mh-58),n,c,10)
text(mx+14,my+mh-18,"1 Papua  5 Hormuz CLAIM  11/12 Koreas  7/10 USA",F(BOLD,9.5),PAPER)
cards=[
(2,"RUSSIA \u00b7 NUCLEAR SITE","5 dead at Sarov arms centre","Thu-night blast, told Fri. Gunpowder self-detonated; radiation normal.","OFFICIAL \u00b7 Reuters\u00b7AP",RED,"flame"),
(3,"UKRAINE \u00b7 WAR","Ukraine hits Sverdlov plant","Overnight into Fri, Dzerzhinsk; Arsenal No.53 targeted. Governor: 2 sites drone-damaged.","REPORTED \u00b7 Reuters",PURPLE,"factory"),
(4,"GAZA \u00b7 AID","Shelters called 'disaster zones'","Winter committee Fri urged higher ground. 22,500 tents flooded/damaged (Thu figure).","REPORTED \u00b7 Anadolu",RUST,"tent"),
(5,"IRAN \u00b7 HORMUZ \u00b7 CLAIM","IRGC claims 3 tankers mined","CLAIM, unverified: overnight, 2 N of Khasab, 1 near Musandam, said ablaze. No names given.","CLAIM \u00b7 AP\u00b7Arab News",RED,"ship"),
(6,"RUSSIA \u00b7 UK/FRANCE","Transcript row: 'fake', says UK","Amb. Casey at Russian MFA Fri; Paris summoned Russian official. Alleged call 16 Oct.","CONFIRMED \u00b7 Reuters\u00b7AP",BLUE,"speech"),
(7,"UNITED STATES \u00b7 JOBS","Payrolls fall 6,000 in Nov","Vs +90,000 expected. Jobless 4.1%\u21924.0% as labour force shrank. Oct revised +144,000.","OFFICIAL \u00b7 Reuters\u00b7BLS",TEAL,"chart"),
(8,"INDIA \u00b7 RATES","RBI hikes repo 50bp to 6.00%","From 5.50%, MPC 5\u20131 Fri. Oct retail inflation 6.09%, above 6% tolerance cap.","OFFICIAL \u00b7 RBI\u00b7Reuters",GREEN,"pct"),
(9,"MARKETS \u00b7 CRYPTO","Bitcoin tests $50,000","Fri snapshot ~$51,100, lowest since Aug 2024. US spot BTC ETFs lost $715.6m Thu.","TODAY \u00b7 CoinDesk\u00b7Reuters",GOLD,"coin"),
(10,"TECH \u00b7 OPENAI","OpenAI revenue ~$50bn, flat","WSJ Fri: annualised to end-Nov, flat ~2 months, ~20% below Q4 target. Nvidia ~-4% early.","REPORTED \u00b7 WSJ",PURPLE,"chip"),
(11,"SOUTH KOREA \u00b7 COURTS","Yoon sentence cut 30\u219223 years","Seoul appeal Fri, N.Korea drone case. Kim Yong-hyun 23y; Yeo In-hyung 10y.","CONFIRMED \u00b7 Reuters\u00b7Yonhap",BLUE,"scale"),
(12,"NORTH KOREA \u00b7 SUBMARINE","Nuclear sub exterior near done","S.Korea intel Fri: 8,700-ton first boat, final stage. Reactor / service date unclear.","REPORTED \u00b7 Reuters\u00b7Yonhap",SLATE,"sub"),
(13,"SAUDI \u00b7 HOUTHI","Saudi intercepts cruise missile","Toward Riyadh Fri, 2nd night running. Debris injuring 4 was Thursday, not Friday.","REPORTED \u00b7 Al Jazeera\u00b7SPA",GREEN,"shield")]
def icon(kind,x,y,c):
    d.ellipse([x-13,y-13,x+13,y+13],fill=PAPER,outline=c,width=2)
    if kind=="flame": d.polygon([(x,y-9),(x+7,y+4),(x+3,y+9),(x-4,y+9),(x-7,y+2)],fill=RUST)
    elif kind=="factory":
        d.rectangle([x-8,y-1,x+8,y+9],fill=c); d.rectangle([x-7,y-9,x-3,y-1],fill=c); d.rectangle([x+2,y-7,x+6,y-1],fill=c)
    elif kind=="tent": d.polygon([(x-9,y+8),(x,y-8),(x+9,y+8)],outline=c,width=2); d.line([x,y-8,x,y+8],fill=c,width=2)
    elif kind=="ship":
        d.polygon([(x-10,y+3),(x+10,y+3),(x+6,y+9),(x-6,y+9)],fill=c); d.rectangle([x-5,y-6,x+5,y+3],outline=c,width=2)
    elif kind=="speech": d.rounded_rectangle([x-9,y-7,x+9,y+5],radius=3,outline=c,width=2); d.polygon([(x-3,y+5),(x+2,y+5),(x-2,y+10)],fill=c)
    elif kind=="chart":
        d.line([x-8,y+8,x-8,y-8],fill=c,width=2); d.line([x-8,y+8,x+9,y+8],fill=c,width=2); d.line([x-6,y-4,x-1,y+1,x+3,y-2,x+8,y+6],fill=RUST,width=2)
    elif kind=="pct": text(x,y,"%",F(BOLD,15),c,anchor="mm")
    elif kind=="coin": d.ellipse([x-8,y-8,x+8,y+8],fill=GOLD,outline=c); text(x,y,"B",F(BOLD,11),DARK,anchor="mm")
    elif kind=="chip":
        d.rectangle([x-7,y-7,x+7,y+7],outline=c,width=2); d.rectangle([x-3,y-3,x+3,y+3],fill=c)
        for o in (-5,0,5): d.line([x+o,y-11,x+o,y-7],fill=c,width=2); d.line([x+o,y+7,x+o,y+11],fill=c,width=2)
    elif kind=="scale":
        d.line([x,y-9,x,y+8],fill=c,width=2); d.line([x-9,y-6,x+9,y-6],fill=c,width=2)
        d.polygon([(x-9,y-6),(x-13,y+2),(x-5,y+2)],outline=c); d.polygon([(x+9,y-6),(x+5,y+2),(x+13,y+2)],outline=c)
    elif kind=="sub":
        d.rounded_rectangle([x-11,y-3,x+11,y+6],radius=4,fill=c); d.rectangle([x-3,y-9,x+4,y-3],fill=c)
    else:
        d.polygon([(x,y-10),(x+8,y-6),(x+8,y+2),(x,y+10),(x-8,y+2),(x-8,y-6)],outline=c,width=2); d.line([x-4,y,x-1,y+4,x+5,y-4],fill=c,width=2)
for i,(n,kick,head,deck,src,c,kind) in enumerate(cards):
    cx=8+(i%3)*246; cy=340+(i//3)*106
    bastion(cx,cy,240,100,PAPER,c)
    badge(cx+18,cy+27,n,c,11); icon(kind,cx+218,cy+27,c)
    text(cx+34,cy+18,kick,F(BOLD,9),c)
    block(cx+12,cy+36,head,F(BOLD,13),216,INK,15,2)
    block(cx+12,cy+64,deck,F(SANS,9.3),216,(58,66,76),11,2)
    text(cx+12,cy+89,src,F(BOLD,8.3),c)
also=[
"OECD lifts world growth 3.2% in 2026, 3.3% 2027\u201328 \u2014 OECD\u00b7Reuters",
"EU duties: China tyres 23.89\u201324.01%, thermal paper 28.8\u201370.5%, 5y \u2014 Reuters\u00b7MLex",
"Mercosur leaders in Montevideo; Milei\u2013Lula tension \u2014 Reuters\u00b7CNA",
"Abby Choi ex-husband + 2 ex-in-laws jailed for life, HK \u2014 AP\u00b7BBC",
"Ethiopia: amended constitution effective 8 Dec \u2014 Abay/Fana\u00b7EBC",
"Paris: ~40 states on Russia 'shadow fleet' sanctions \u2014 Reuters\u00b7Le Monde",
"Estonia: would close Baltic to Russia if EU/NATO hit \u2014 RND\u00b7DW",
"Kyiv mourning Fri; sometimes 700MW of 1,600MW needed \u2014 Reuters",
"4 Syrian officers' bodies reach Damascus; died Thu in Saudi \u2014 SANA\u00b7MEE",
"Trump: Putin not expected at Florida G20 14\u201315 Dec \u2014 AP\u00b7NYP",
"Bolton sentencing Fri 09:30 EST; seek 5y + $2.25m \u2014 Reuters\u00b7AP",
"Japan weighs ~\u00a570tn ($439bn) 5y defence vs \u00a543tn plan \u2014 Reuters",
"France to back EU Tesla assisted-driving approval, vote 15 Dec \u2014 Reuters",
"6 EU public banks: \u2265\u20ac500m defence-infrastructure funds 2027 \u2014 Reuters",
"Tesla sends assisted-driving upgrade in China Fri \u2014 Reuters\u00b7CarNewsChina",
"Kioxia files US listing; buyback up to 25%, \u00a52.2tn \u2014 Reuters\u00b7Morningstar",
"AirAsia carbon surcharge RM2\u2013RM15 intl from 15 Jan \u2014 Reuters\u00b7AFP",
"Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 \u2014 HBL",
"STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 rises \u2014 Reuters",
"Brent ~$93, gold ~$3,735/oz Fri snapshot \u2014 Moneycontrol\u00b7HBL",
"Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 \u2014 BBC\u00b7F1i",
"Real Madrid extend captain Valverde to 30 Jun 2031 \u2014 RM\u00b7Reuters",
"Andhra 204/5 chase Punjab 203/8, first SMAT final \u2014 IANS",
"KL Rahul replaces Iyer as India ODI vice-captain vs SL \u2014 Reuters",
"Amarinder Singh quits BJP, returns to Congress after 5y \u2014 HBL",
"Esther Wanja back in Kenya with baby; verdict quashed 28 Nov \u2014 People Daily",
"M5.3 quake 12:47 UTC, 113km NW of Lata, Solomons \u2014 USGS",
"Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final Sun \u2014 Hollywoodbets"]
d.rectangle([748,62,1024,912],fill=(240,228,202))
crenel(752,62,268,RUST,h=7,step=20)
for i,s in enumerate(also):
    ay=72+i*30
    if i%2==0: d.rectangle([748,ay-2,1024,ay+28],fill=(230,216,186))
    text(766,ay+13,str(i+14),F(BOLD,10),RUST,anchor="mm")
    block(782,ay+1,s,F(SANS,9.2),234,INK,11,2)
# masthead bottom-left
d.rectangle([8,766,368,912],fill=(250,242,222),outline=RUST,width=3)
crenel(12,760,352,RUST,h=8,step=20)
text(24,778,"THE IVORY BASTION",F(SERIF,25),DARK)
text(24,812,"FRIDAY",F(BOLD,30),RUST)
text(24,846,"4 DECEMBER 2026",F(BOLD,30),DARK)
text(24,886,"41 stories \u00b7 13 leads \u00b7 28 also \u00b7 one day, worldwide",F(SANS,11),INK)
# date check beside masthead
bastion(376,766,364,146,DARK,RED)
text(392,782,"DATE CHECK \u2014 READ THE DATES",F(BOLD,14),GOLD)
block(392,806,"Sarov blast Thu night, told Fri. Gaza tent count Thu. Houthi injuries Thu. Papua unrest 1\u20132 Dec, toll Fri.",F(SANS,11),332,PAPER,14,3)
block(392,852,"Hormuz = IRGC CLAIM, unverified. Bitcoin = Fri snapshot, not a close. Bolton outcome unconfirmed at research cut-off.",F(BOLD,10.5),332,IVORY,13,3)
# timeline along the bottom
d.rectangle([8,920,1016,1016],fill=DARK)
text(20,926,"TIMELINE",F(BOLD,12),GOLD)
d.line([28,962,996,962],fill=GOLD,width=3)
steps=[("1\u20132 DEC","Papua unrest;\ntoll told Fri"),("THU NIGHT","Sarov blast;\ndisclosed Fri"),
("THU","Gaza 22,500 tents;\nHouthi debris hurts 4"),("FRI OVERNIGHT","Hormuz 3-tanker\nCLAIM, unverified"),
("FRI","US jobs, RBI hike,\nSensex close"),("FRI","Kyiv mourning;\nmissile intercepted")]
for i,(when,what) in enumerate(steps):
    tx=92+i*168
    d.ellipse([tx-8,954,tx+8,970],fill=RUST,outline=PAPER,width=2)
    text(tx,946,when,F(BOLD,10.5),GOLD,anchor="mm")
    for j,ln in enumerate(what.split("\n")):
        text(tx,976+j*13,ln,F(SANS,9.5),PAPER,anchor="mm")
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"),optimize=True)
print("saved",img.size)
