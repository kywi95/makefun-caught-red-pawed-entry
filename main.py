import math, struct, zlib
from pathlib import Path

W = H = 1024
DETAIL = False
px = bytearray(W * H * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy-ry, cy+ry+1):
        for x in range(cx-rx, cx+rx+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                setp(x, y, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys)+1):
        xs = []
        for (x1,y1),(x2,y2) in zip(pts, pts[1:]+pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(int(x1 + (y-y1)*(x2-x1)/(y2-y1)))
        xs.sort()
        for a,b in zip(xs[::2], xs[1::2]):
            for x in range(a, b+1):
                setp(x, y, c)

def line(x1,y1,x2,y2,w,c):
    n = max(abs(x2-x1), abs(y2-y1), 1)
    for i in range(n+1):
        circle(int(x1+(x2-x1)*i/n), int(y1+(y2-y1)*i/n), w, c)

def draw():
    rect(0,0,W,H,(247,231,206))
    rect(0,820,W,H,(190,132,92))
    for i in range(0,W,128):
        line(i,820,i-60,H,3,(165,110,74))
    poly([(300,90),(150,430),(450,430)],(35,105,62))
    poly([(300,250),(110,610),(490,610)],(28,92,54))
    poly([(300,430),(80,820),(520,820)],(22,80,47))
    rect(268,800,332,880,(110,70,40))
    star=[]
    for i in range(10):
        r=58 if i%2==0 else 24
        a=-math.pi/2+i*math.pi/5
        star.append((int(300+r*math.cos(a)),int(95+r*math.sin(a))))
    poly(star,(250,190,45))
    for x,y,c in [(300,300,(220,55,55)),(225,470,(250,190,45)),(380,500,(70,130,220)),(200,680,(220,55,55)),(410,700,(250,190,45)),(300,620,(235,120,180))]:
        circle(x,y,26,c); circle(x-8,y-8,7,(255,255,255))
    if DETAIL:
        for x,y,c in [(255,380,(255,255,255)),(350,390,(220,55,55)),(160,760,(70,130,220)),(300,770,(255,255,255)),(455,610,(235,120,180))]:
            circle(x,y,20,c); circle(x-6,y-6,5,(255,255,255))
        line(170,430,430,560,7,(250,205,70))
        line(130,610,470,740,7,(250,205,70))
    rect(95,830,235,950,(205,55,60)); rect(155,830,175,950,(250,205,70)); rect(95,880,235,900,(250,205,70))
    ellipse(700,760,190,130,(205,155,95))
    ellipse(700,800,150,95,(225,180,120))
    ellipse(575,500,58,130,(150,95,55))
    ellipse(825,500,58,130,(150,95,55))
    ellipse(700,520,165,150,(220,170,110))
    ellipse(700,590,95,65,(245,215,170))
    ellipse(700,560,34,24,(45,35,35))
    line(700,584,700,610,5,(90,60,45))
    line(700,610,665,630,5,(90,60,45))
    line(700,610,735,630,5,(90,60,45))
    circle(635,500,34,(255,255,255)); circle(765,500,34,(255,255,255))
    circle(622,482,16,(35,30,30)); circle(752,482,16,(35,30,30))
    circle(617,477,5,(255,255,255)); circle(747,477,5,(255,255,255))
    line(590,445,665,465,9,(120,75,45))
    line(810,445,735,465,9,(120,75,45))
    ellipse(560,880,85,42,(220,170,110))
    ellipse(845,880,85,42,(220,170,110))
    circle(500,905,52,(215,45,50)); circle(482,885,13,(255,255,255))
    ellipse(500,855,62,34,(220,170,110))
    for dx in (-32,0,32):
        line(500+dx,845,500+dx,875,5,(150,95,55))
    if DETAIL:
        line(560,640,840,760,8,(215,45,50))
        for x,y in [(430,950),(560,970),(700,955)]:
            ellipse(x,y,26,18,(160,105,70))
            for dx in (-28,-10,10,28):
                ellipse(x+dx,y-28,9,13,(160,105,70))

def chunk(t, data):
    return struct.pack('>I',len(data))+t+data+struct.pack('>I',zlib.crc32(t+data)&0xffffffff)

def main():
    draw()
    raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    out=Path('output'); out.mkdir(exist_ok=True)
    (out/'entry.png').write_bytes(png)

if __name__=='__main__':
    main()
