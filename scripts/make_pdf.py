import csv, qrcode
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import black, white, HexColor
SP="/tmp/claude-0/-home-user-guftagu/158963ad-52e4-5244-963f-85c2e213f14a/scratchpad"
OUT="/home/user/guftagu/Guftagu_QR_Table_Cards_PRINT.pdf"
pdfmetrics.registerFont(TTFont("B","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("R","/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("H","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
rows=list(csv.DictReader(open("/home/user/guftagu/Guftagu_QR_for_Canva/QR_links.csv")))
def lab(k): return k[0]+"-"+k[1:]
W,H=A4; CW,CH=235,324; GAP=16
x0=(W-(2*CW+GAP))/2; ytop=H-(H-(2*CH+GAP))/2
c=canvas.Canvas(OUT,pagesize=A4); c.setTitle("Guftagu QR Table Cards")
def card(x,y,label,url):  # x,y = bottom-left
    c.setStrokeColor(HexColor("#9a9a9a")); c.setLineWidth(0.6); c.setDash(2,2)
    c.roundRect(x,y,CW,CH,10,stroke=1,fill=0); c.setDash()
    cx=x+CW/2
    c.drawImage("/home/user/guftagu/Guftagu_QR_for_Canva/guftagu_logo.png",cx-24,y+CH-16-48,48,48)
    c.setFillColor(black); c.setFont("B",13); c.drawCentredString(cx,y+CH-87,"Scan to view Menu and Order")
    c.setFont("H",19); c.drawCentredString(cx,y+CH-112,label)
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=0); q.add_data(url); q.make(fit=True)
    m=q.get_matrix(); n=len(m); S=150; s=S/n; qx=cx-S/2; qy=y+CH-125-S
    c.setFillColor(black)
    for r in range(n):
        for col in range(n):
            if m[r][col]: c.rect(qx+col*s,qy+(n-1-r)*s,s+0.05,s+0.05,stroke=0,fill=1)
    c.setFillColor(black); c.setFont("R",8.5); c.drawCentredString(cx,y+29,"Guftagu Restaurant")
    c.setFillColor(HexColor("#666666")); c.setFont("R",7.5); c.drawCentredString(cx,y+17,"Guftagu Restaurant")
for i,r in enumerate(rows):
    p=i%4
    if i and p==0: c.showPage()
    x=x0+(p%2)*(CW+GAP); y=ytop-CH-(p//2)*(CH+GAP)
    card(x,y,lab(r["label"]),r["url"])
c.save(); print(OUT)
