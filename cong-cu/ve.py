"""Vẽ các hình chuyển động cho trang profile. Chạy: python -X utf8 cong-cu/ve.py
GitHub không cho chạy JavaScript và không tải phông ngoài, nên chuyển động dùng CSS trong SVG và phông được nhúng thẳng (chỉ những chữ cần dùng)."""
import base64, re, sys, urllib.parse, urllib.request
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
THAN, DAM, SIM, BANG, HOA, KHOAI, NGHE = "#24104A", "#4B2191", "#6D3BD1", "#A77FEA", "#D3C0F6", "#F1EAFB", "#F0B23E"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36"


def tai(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read()


def phong(ho, chu):
    chu = "".join(sorted(set(chu)))
    css = tai(f"https://fonts.googleapis.com/css2?family={ho}&text={urllib.parse.quote(chu)}").decode()
    ra = []
    for khoi in re.findall(r"@font-face \{.*?\}", css, re.S):
        url = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", khoi).group(1)
        ra.append(khoi.replace(url, "data:font/woff2;base64," + base64.b64encode(tai(url)).decode()))
    return "".join(ra)


def hinh(ten, w, h, nen, ta, css, than, dung_yen=""):
    chu = "".join(re.findall(r">([^<>]+)<", than))
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{ta}">
<style>{phong("Anybody:wdth,wght@112,720", chu)}{phong("Be+Vietnam+Pro:wght@500", chu)}
.t{{font-family:'Anybody','Segoe UI',sans-serif;font-weight:720;font-stretch:112%}}
.n{{font-family:'Be Vietnam Pro','Segoe UI',sans-serif;font-weight:500}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}{dung_yen}}}</style>
<clipPath id="k"><rect width="{w}" height="{h}" rx="22"/></clipPath><g clip-path="url(#k)"><rect width="{w}" height="{h}" fill="{nen}"/>
{than}
</g></svg>'''
    (GOC / "hinh" / f"{ten}.svg").write_text(s, encoding="utf-8", newline="\n")
    print(ten, len(s) // 1024, "KB")


# ---------- đầu trang: camera lệch rồi tự hiệu chỉnh ----------
def dau_trang():
    lan = [262, 330, 398, 466]
    xe = [(470, 296, 0), (655, 364, 1), (830, 432, 2), (985, 296, 3), (1105, 432, 4)]
    def o(kieu):
        return "".join(f'<g class="x{i}"><rect x="{x-29}" y="{y-14}" width="58" height="28" rx="7" class="{kieu}"/></g>' for x, y, i in xe)
    css = f"""
.v{{stroke:{BANG};stroke-opacity:.38;stroke-width:3;stroke-dasharray:34 30;animation:chay 1.5s linear infinite}}
@keyframes chay{{to{{stroke-dashoffset:64}}}}
.that{{fill:none;stroke:{HOA};stroke-width:2.5}}
.doan{{animation:mau 16s infinite;fill:{BANG};fill-opacity:.85}}
@keyframes mau{{0%,22%,76%,100%{{fill:{BANG}}}34%,64%{{fill:{NGHE}}}}}
.lech{{transform-origin:150px 364px;animation:lech 16s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes lech{{0%,20%,78%,100%{{transform:rotate(0)}}34%,62%{{transform:rotate(-4.6deg)}}}}
.non{{fill:url(#non)}}
.a,.b,.c{{animation:chu-a 16s infinite;font-size:23px}}.b{{animation-name:chu-b;opacity:0;fill:{NGHE}}}.c{{animation-name:chu-c;opacity:0}}
@keyframes chu-a{{0%,22%{{opacity:1}}25%,97%{{opacity:0}}100%{{opacity:1}}}}
@keyframes chu-b{{0%,25%{{opacity:0}}28%,63%{{opacity:1}}66%,100%{{opacity:0}}}}
@keyframes chu-c{{0%,66%{{opacity:0}}69%,94%{{opacity:1}}97%,100%{{opacity:0}}}}
""" + "".join(f".x{i}{{animation:troi{i} {t}s ease-in-out infinite alternate}}@keyframes troi{i}{{from{{transform:translateX({a}px)}}to{{transform:translateX({b}px)}}}}\n"
              for i, (t, a, b) in enumerate([(7, -36, 40), (9, 34, -44), (8, -30, 36), (6.5, 24, -40), (8.5, 28, -34)]))
    than = f"""<defs><linearGradient id="non" x1="150" x2="1050" gradientUnits="userSpaceOnUse"><stop stop-color="{BANG}" stop-opacity=".42"/><stop offset="1" stop-color="{BANG}" stop-opacity="0"/></linearGradient></defs>
<text x="54" y="112" class="t" font-size="72" fill="#fff">Nguyễn Minh Đức</text>
<text x="57" y="165" class="n" font-size="30" fill="{HOA}">Tôi làm hệ thống AI, rồi đo xem nó sai ở đâu</text>
<rect y="{lan[0]}" width="1200" height="{lan[3]-lan[0]}" fill="#1A0A38"/>
<path d="M0 {lan[0]}H1200M0 {lan[3]}H1200" stroke="{BANG}" stroke-opacity=".6" stroke-width="3"/>
<path class="v" d="M0 {lan[1]}H1264"/><path class="v" d="M0 {lan[2]}H1264"/>
<g class="lech"><path class="non" d="M180 364L1050 246V482Z"/>{o('doan')}</g>
{o('that')}
<rect x="118" y="349" width="64" height="30" rx="8" fill="#fff"/><rect x="152" y="353" width="12" height="22" rx="3" fill="{DAM}"/>
<g fill="{HOA}" class="n" text-anchor="start"><text x="57" y="228" class="n a">Camera đặt đúng: khối màu trùng với xe thật</text><text x="57" y="228" class="n b">Camera lệch một chút: AI nhìn xe sai chỗ</text><text x="57" y="228" class="n c">Tự hiệu chỉnh: hình lại khớp với xe</text></g>"""
    hinh("dau-trang", 1200, 500, THAN, "Nguyễn Minh Đức. Tôi làm hệ thống AI, rồi đo xem nó sai ở đâu. Hình động: camera của xe bị lệch làm vị trí đoán trượt khỏi xe thật, rồi tự hiệu chỉnh lại.", css, than)


W, H = 1200, 210
def ten(s, mau="#fff"):
    return f'<text x="54" y="128" class="t" font-size="62" fill="{mau}">{s}</text>'


# ---------- MAPHub: quét trang đề, tách từng câu ----------
def maphub():
    cau = [(34, 3), (76, 2), (110, 3), (152, 2)]
    dong = lambda n, x, y, mau: "".join(f'<rect x="{x}" y="{y+k*11}" width="{[118,96,64][k] if n==3 else [118,72][k]}" height="6" rx="3" fill="{mau}"/>' for k in range(n))
    css = "\n".join(f".c{i}{{animation:tach{i} 8s cubic-bezier(.5,0,.2,1) infinite}}@keyframes tach{i}{{0%,{8+i*9}%{{transform:translate(0,0);opacity:0}}{10+i*9}%{{transform:translate(0,0);opacity:1}}{22+i*9}%,92%{{transform:translate({x}px,{y}px);opacity:1}}97%,100%{{transform:translate({x}px,{y}px);opacity:0}}}}"
                    for i, (x, y) in enumerate([(252, 0), (424, -42), (252, 14), (424, -28)]))
    css += f"\n.quet{{animation:quet 8s linear infinite}}@keyframes quet{{0%,4%{{transform:translateY(0);opacity:0}}7%{{opacity:1}}42%{{transform:translateY(168px);opacity:1}}45%,100%{{transform:translateY(168px);opacity:0}}}}"
    than = ten("MAPHub") + '<rect x="560" y="18" width="160" height="230" rx="8" fill="#fff"/>' + "".join(dong(n, 578, y, "#C9B4EF") for y, n in cau)
    than += "".join(f'<g class="c{i}"><rect x="568" y="{y-12}" width="150" height="{58 if n==3 else 46}" rx="9" fill="{THAN}"/>{dong(n, 584, y, HOA)}</g>' for i, (y, n) in enumerate(cau))
    than += f'<rect class="quet" x="546" y="18" width="188" height="5" rx="2.5" fill="{NGHE}"/>'
    hinh("maphub", W, H, SIM, "MAPHub. Hình động: một trang đề được quét và tách thành từng câu hỏi.", css, than)


# ---------- Sentinel: lỗi lan ngược, agent tìm đến gốc ----------
def sentinel():
    nut = [("Gateway", 640), ("Payment", 850), ("Dependency", 1070)]
    css = f"""
.g{{stroke:{BANG};stroke-width:3;stroke-dasharray:5 11;animation:goi 1s linear infinite}}@keyframes goi{{to{{stroke-dashoffset:-16}}}}
.o{{fill:{DAM};stroke:{BANG};stroke-width:2.5}}
.o2{{animation:hong2 10s infinite}}.o1{{animation:hong1 10s infinite}}.o0{{animation:hong0 10s infinite}}
@keyframes hong2{{0%,12%{{stroke:{BANG};fill:{DAM}}}15%,84%{{stroke:{NGHE};fill:#7A4B06}}90%,100%{{stroke:{BANG};fill:{DAM}}}}}
@keyframes hong1{{0%,19%{{stroke:{BANG}}}22%,84%{{stroke:{NGHE}}}90%,100%{{stroke:{BANG}}}}}
@keyframes hong0{{0%,26%{{stroke:{BANG}}}29%,84%{{stroke:{NGHE}}}90%,100%{{stroke:{BANG}}}}}
.kinh{{animation:di 10s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes di{{0%,32%{{transform:translateX(0);opacity:0}}35%,40%{{transform:translateX(0);opacity:1}}48%,53%{{transform:translateX(210px);opacity:1}}61%,84%{{transform:translateX(430px);opacity:1}}88%,100%{{transform:translateX(430px);opacity:0}}}}
.kl{{animation:kl 10s infinite;opacity:0}}@keyframes kl{{0%,63%{{opacity:0;transform:translateY(8px)}}67%,84%{{opacity:1;transform:none}}88%,100%{{opacity:0}}}}
"""
    than = ten("Sentinel") + '<path class="g" d="M715 92H775M925 92H985"/>'
    than += "".join(f'<rect class="o o{i}" x="{x-75 if i<2 else x-85}" y="62" width="{150 if i<2 else 170}" height="60" rx="14"/><text x="{x}" y="100" class="n" font-size="23" fill="#fff" text-anchor="middle">{t}</text>' for i, (t, x) in enumerate(nut))
    than += f'<g class="kinh" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"><circle cx="640" cy="146" r="15"/><path d="M651 157l13 13"/></g>'
    than += f'<text x="1020" y="164" class="n kl" font-size="24" fill="{NGHE}" text-anchor="end">Nguyên nhân gốc ở đây</text>'
    hinh("sentinel", W, H, "#190936", "Sentinel. Hình động: lỗi bắt đầu ở Dependency, lan ngược lên Gateway; agent lần theo và chỉ ra nguyên nhân gốc.", css, than, ".kl{opacity:1}")


# ---------- P-087: từ khung hình video sang vật 3D có vùng va chạm ----------
def p087():
    def hop(x, y, a, b, c, i):  # hộp nhìn xiên: rộng a, sâu b, cao c
        dx, dy = .86, .5
        P = lambda u, v, w: (x + u*dx - v*dx, y + u*dy + v*dy - w)
        d = lambda *q: "M" + "L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in q) + "Z"
        tren = d(P(0,0,c), P(a,0,c), P(a,b,c), P(0,b,c)); trai = d(P(0,b,c), P(a,b,c), P(a,b,0), P(0,b,0)); phai = d(P(a,0,c), P(a,b,c), P(a,b,0), P(a,0,0))
        m = 7
        Q = lambda u, v, w: P(-m if u == 0 else a+m, -m if v == 0 else b+m, -3 if w == 0 else c+m)
        day = d(Q(0,0,1), Q(1,0,1), Q(1,1,1), Q(0,1,1)) + d(Q(0,1,1), Q(1,1,1), Q(1,1,0), Q(0,1,0)) + d(Q(1,0,1), Q(1,1,1), Q(1,1,0), Q(1,0,0))
        return f'<g class="h h{i}"><path d="{tren}" fill="{HOA}"/><path d="{trai}" fill="{BANG}"/><path d="{phai}" fill="{SIM}"/></g><path class="d d{i}" d="{day}" pathLength="100"/>'
    ds = [(790, 104, 56, 42, 58), (900, 122, 44, 44, 34), (1002, 104, 66, 40, 68), (1105, 130, 40, 36, 30)]
    css = f""".d{{fill:none;stroke:{NGHE};stroke-width:2.5;stroke-linejoin:round;stroke-dasharray:100 100}}
.quay{{animation:quay 9s linear infinite}}@keyframes quay{{from{{transform:translateX(0)}}to{{transform:translateX(-160px)}}}}
.ghi{{animation:ghi 1.4s infinite}}@keyframes ghi{{50%{{opacity:.15}}}}
""" + "\n".join(f".h{i}{{animation:h{i} 9s cubic-bezier(.2,.8,.3,1) infinite}}@keyframes h{i}{{0%,{8+i*7}%{{opacity:0;transform:translateY(-26px)}}{16+i*7}%,92%{{opacity:1;transform:none}}98%,100%{{opacity:0;transform:none}}}}.d{i}{{animation:d{i} 9s ease-in-out infinite}}@keyframes d{i}{{0%,{40+i*6}%{{stroke-dashoffset:100}}{56+i*6}%,92%{{stroke-dashoffset:0;opacity:1}}98%,100%{{stroke-dashoffset:0;opacity:0}}}}" for i in range(4))
    ke = "".join(f'<path d="M{x} 60V160M{x+62} 60V160M{x} 84H{x+62}M{x} 118H{x+62}" stroke="{BANG}" stroke-width="4"/><rect x="{x+8}" y="66" width="20" height="16" fill="{HOA}"/><rect x="{x+34}" y="98" width="22" height="18" fill="{SIM}"/><rect x="{x+10}" y="136" width="30" height="22" fill="{HOA}"/>' for x in range(490, 811, 80))
    than = ten("P-087") + f'<clipPath id="v"><rect x="480" y="42" width="210" height="126" rx="10"/></clipPath><g clip-path="url(#v)"><rect x="480" y="42" width="210" height="126" fill="{THAN}"/><g class="quay">{ke}</g><path d="M480 160H690" stroke="{HOA}" stroke-width="3"/></g><rect x="480" y="42" width="210" height="126" rx="10" fill="none" stroke="#fff" stroke-width="3"/><circle class="ghi" cx="498" cy="60" r="6" fill="{NGHE}"/>'
    than += "".join(hop(*v, i) for i, v in enumerate(ds))
    hinh("p-087", W, H, DAM, "P-087, Real2Sim Studio. Hình động: video nhà kho biến thành các vật 3D, mỗi vật có vùng va chạm bao quanh.", css, than)


# ---------- Bốn phép đo: đường sai số thật của fusetrack ----------
def phep_do():
    s = (GOC.parent / "Portfolio" / "du-lieu" / "mo-phong.js").read_text(encoding="utf-8")
    lay = lambda k: [float(x) for x in re.search(rf'"{k}":\[([^\]\[]+)\]', s).group(1).split(",")]
    yaw, xau, tot, lidar = lay("yaws"), lay("fusion"), lay("self_calibrated"), lay("lidar")[0]
    X = lambda v: 620 + v / 2 * 330; Y = lambda v: 186 - (v - .1) / .27 * 150
    d = lambda ds: "M" + "L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in zip(yaw, ds))
    css = f""".p{{fill:none;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:100 100;animation:keo 8s ease-in-out infinite}}
@keyframes keo{{0%,6%{{stroke-dashoffset:100;opacity:1}}46%,92%{{stroke-dashoffset:0;opacity:1}}98%,100%{{stroke-dashoffset:0;opacity:0}}}}
.y{{animation:hien 8s infinite}}@keyframes hien{{0%,40%{{opacity:0}}48%,92%{{opacity:1}}98%,100%{{opacity:0}}}}"""
    than = ten("Bốn phép đo", THAN) + f'<path d="M610 {Y(lidar):.1f}H960" stroke="#8D78B8" stroke-width="2.5" stroke-dasharray="8 7"/><path d="M610 24V190H960" stroke="#8D78B8" stroke-width="2.5" fill="none"/>'
    than += f'<path class="p" pathLength="100" d="{d(xau)}" stroke="#B97400"/><path class="p" pathLength="100" d="{d(tot)}" stroke="{SIM}"/>'
    than += f'<g font-size="23" fill="{THAN}"><text x="972" y="{Y(xau[-1])+2:.0f}" class="n y">Camera lệch</text><text x="972" y="{Y(lidar)+12:.0f}" class="n">Chỉ LiDAR</text><text x="972" y="{Y(tot[-1])+20:.0f}" class="n y">Tự hiệu chỉnh</text></g>'
    hinh("phep-do", W, H, KHOAI, "Bốn phép đo. Biểu đồ động: sai số khi camera lệch tăng vượt mức chỉ dùng LiDAR, còn bản tự hiệu chỉnh giữ thấp.", css, than)


for f in (dau_trang, maphub, sentinel, p087, phep_do):
    if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
