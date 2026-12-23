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


# ---------- đầu trang: một sự cố từ lúc lỗi tới lúc người trực nhận tin ----------
def dau_trang():
    tren = [("Khách", 54), ("Gateway", 352), ("Payment", 650), ("Dependency", 948)]; duoi = [("Cảnh báo SLO", 54), ("Agent điều tra", 482), ("Người trực", 910)]
    def buoc(ten, *moc):  # moc: (phần trăm bắt đầu, phần trăm kết thúc, kiểu khi bật); ngoài khoảng đó là kiểu thường
        (a, b, bat), = moc
        return f"@keyframes {ten}{{0%,{a}%{{fill:{DAM};stroke:{BANG}}}{a+2}%,{b}%{{{bat}}}{b+4}%,100%{{fill:{DAM};stroke:{BANG}}}}}\n.{ten}{{animation:{ten} 16s infinite}}\n"
    vang = f"fill:{DAM};stroke:{NGHE}"
    css = f""".o{{fill:{DAM};stroke:{BANG};stroke-width:3}}
.day{{stroke:{SIM};stroke-width:3}}.cho{{stroke:{BANG};stroke-width:3;stroke-dasharray:4 9}}
""" + buoc("o3", (14, 88, f"fill:#7A4B06;stroke:{NGHE}")) + buoc("o2", (17, 88, vang)) + buoc("o1", (20, 88, vang)) + buoc("p0", (32, 88, vang)) + buoc("p1", (36, 70, f"fill:{SIM};stroke:#fff")) + buoc("p2", (73, 88, f"fill:{SIM};stroke:#fff")) + f"""
.r{{fill:{HOA};animation:di 3.2s linear infinite}}@keyframes di{{to{{transform:translateX(690px)}}}}
.khoe{{animation:khoe 16s infinite}}@keyframes khoe{{0%,14%{{opacity:1}}17%,88%{{opacity:0}}94%,100%{{opacity:1}}}}
.l{{fill:{NGHE};animation:ve 3.2s linear infinite}}@keyframes ve{{from{{transform:translateX(690px)}}to{{transform:none}}}}
.hong{{opacity:0;animation:hong 16s infinite}}@keyframes hong{{0%,14%{{opacity:0}}17%,88%{{opacity:1}}92%,100%{{opacity:0}}}}
.kinh{{opacity:0;animation:kinh 16s cubic-bezier(.6,0,.3,1) infinite}}
@keyframes kinh{{0%,37%{{opacity:0;transform:translateX(0)}}39%,45%{{opacity:1;transform:translateX(0)}}50%,56%{{opacity:1;transform:translateX(298px)}}61%,88%{{opacity:1;transform:translateX(596px)}}92%,100%{{opacity:0;transform:translateX(596px)}}}}
.a,.b,.c,.e{{animation:chu-a 16s infinite;font-size:24px}}.b{{animation-name:chu-b;opacity:0;fill:{NGHE}}}.c{{animation-name:chu-c;opacity:0}}.e{{animation-name:chu-e;opacity:0}}
@keyframes chu-a{{0%,13%{{opacity:1}}15%,94%{{opacity:0}}97%,100%{{opacity:1}}}}
@keyframes chu-b{{0%,15%{{opacity:0}}17%,32%{{opacity:1}}34%,100%{{opacity:0}}}}
@keyframes chu-c{{0%,34%{{opacity:0}}36%,71%{{opacity:1}}73%,100%{{opacity:0}}}}
@keyframes chu-e{{0%,73%{{opacity:0}}75%,91%{{opacity:1}}94%,100%{{opacity:0}}}}"""
    hop = lambda t, x, w, y, k: f'<rect class="o {k}" x="{x}" y="{y}" width="{w}" height="66" rx="15"/><text x="{x+w/2}" y="{y+42}" class="n" font-size="24" fill="#fff" text-anchor="middle">{t}</text>'
    than = f"""<text x="54" y="112" class="t" font-size="72" fill="#fff">Nguyễn Minh Đức</text>
<text x="57" y="165" class="n" font-size="30" fill="{HOA}">DevOps/AI Monitoring</text>
<rect y="256" width="1200" height="264" fill="#1A0A38"/>
<path class="day" d="M252 321H352M550 321H650M848 321H948"/><path class="cho" d="M290 455H482M718 455H910"/>
<g class="khoe">{"".join(f'<circle class="r" cx="256" cy="312" r="7" style="animation-delay:{-.8*i}s"/>' for i in range(4))}</g>
<g class="hong">{"".join(f'<circle class="l" cx="256" cy="330" r="7" style="animation-delay:{-.8*i}s"/>' for i in range(4))}</g>
{"".join(hop(t, x, 198, 288, f"o{i}") for i, (t, x) in enumerate(tren))}{"".join(hop(t, x, 236, 422, f"p{i}") for i, (t, x) in enumerate(duoi))}
<g class="kinh" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"><circle cx="446" cy="378" r="14"/><path d="M456 388l12 12"/></g>
<g fill="{HOA}"><text x="57" y="226" class="n a">Hệ thống khoẻ, yêu cầu chạy đều</text><text x="57" y="226" class="n b">Khách đã gặp lỗi, chưa ai biết</text><text x="57" y="226" class="n c">Có báo động, agent lần theo từng dịch vụ</text><text x="57" y="226" class="n e">Người trực nhận nguyên nhân kèm bằng chứng</text></g>"""
    hinh("dau-trang", 1200, 520, THAN, "Nguyễn Minh Đức, DevOps/AI Monitoring. Hình động: Dependency hỏng, lỗi lan về phía khách, cảnh báo SLO bật, agent điều tra tìm đến nơi hỏng rồi báo cho người trực.", css, than)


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


# ---------- Sentinel: log, số đo, triển khai dồn về một kết luận ----------
def sentinel():
    css = f""".k{{fill:{THAN};stroke:{BANG};stroke-width:2.5}}
.xau{{animation:xau 9s infinite}}@keyframes xau{{0%,18%{{fill:{BANG}}}22%,92%{{fill:{NGHE}}}98%,100%{{fill:{BANG}}}}}
.dg{{fill:none;stroke:{NGHE};stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:100 100;animation:dg 9s infinite}}@keyframes dg{{0%{{stroke-dashoffset:100}}34%,92%{{stroke-dashoffset:0;opacity:1}}98%,100%{{stroke-dashoffset:0;opacity:0}}}}
.noi{{stroke:{BANG};stroke-width:3;stroke-dasharray:5 11;animation:goi 1s linear infinite}}@keyframes goi{{to{{stroke-dashoffset:-16}}}}
.the{{animation:the 9s cubic-bezier(.2,.8,.3,1) infinite}}@keyframes the{{0%,44%{{opacity:0;transform:translateX(-24px)}}52%,92%{{opacity:1;transform:none}}98%,100%{{opacity:0;transform:none}}}}"""
    khung = lambda x, t: f'<rect class="k" x="{x}" y="34" width="150" height="108" rx="13"/><text x="{x+75}" y="176" class="n" font-size="22" fill="{HOA}" text-anchor="middle">{t}</text>'
    than = ten("Sentinel") + khung(400, "Log") + khung(566, "Số đo") + khung(732, "Triển khai")
    than += "".join(f'<rect x="418" y="{54+i*16}" width="{w}" height="7" rx="3.5" fill="{BANG}" class="{"xau" if i in (2, 4) else ""}"/>' for i, w in enumerate([96, 72, 112, 60, 104]))
    than += f'<path d="M580 84H702" stroke="{HOA}" stroke-width="2.5" stroke-dasharray="6 6"/><path class="dg" pathLength="100" d="M582 122L604 119L624 121L646 116L664 82L682 56L700 52"/>'
    than += f'<path d="M752 88H862" stroke="{BANG}" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="88" r="9" fill="{BANG}" class="{"xau" if x == 862 else ""}"/>' for x in (752, 807, 862))
    than += f'<path class="noi" d="M886 88H930"/><g class="the"><rect x="934" y="34" width="230" height="108" rx="13" fill="#fff"/><text x="954" y="72" class="n" font-size="23" fill="{THAN}">Nguyên nhân</text><rect x="954" y="88" width="180" height="9" rx="4.5" fill="{NGHE}"/><rect x="954" y="108" width="128" height="9" rx="4.5" fill="#C9B4EF"/></g>'
    hinh("sentinel", W, H, "#190936", "Sentinel. Hình động: log, số đo và lịch sử triển khai được gom lại thành một kết luận về nguyên nhân.", css, than)


# ---------- Giám sát LLM: trace của một yêu cầu chậm (2,65 giây, trong đó tìm tài liệu 2,50 giây) ----------
def giam_sat_llm():
    R = 380; ds = [("Cả yêu cầu", 0, 1, SIM, 0), ("Tìm tài liệu", 0, .943, "#B97400", 6), ("Sinh chữ", .943, .057, SIM, 40)]
    css = "\n".join(f".b{i}{{transform-origin:{770+d*R:.0f}px 0;animation:b{i} 7s ease-in-out infinite}}@keyframes b{i}{{0%,{t}%{{transform:scaleX(0);opacity:1}}{46 if i < 2 else 50}%,92%{{transform:none;opacity:1}}98%,100%{{transform:none;opacity:0}}}}" for i, (_, d, r, m, t) in enumerate(ds))
    than = f'<text x="54" y="126" class="t" font-size="54" fill="{THAN}">Giám sát LLM</text>'
    than += "".join(f'<text x="748" y="{66+i*48}" class="n" font-size="23" fill="{THAN}" text-anchor="end">{t}</text><rect class="b{i}" x="{770+d*R:.0f}" y="{43+i*48}" width="{r*R:.0f}" height="32" rx="7" fill="{m}"/>' for i, (t, d, r, m, _) in enumerate(ds))
    hinh("giam-sat-llm", W, H, HOA, "Giám sát LLM. Hình động: trace một yêu cầu chậm, phần tìm tài liệu chiếm gần hết thời gian.", css, than)


# ---------- Lỗi im lặng: tỉ lệ tìm đúng bài khi dữ liệu hỏng (số thật của ragwatch) ----------
def loi_im_lang():
    ds = [("Mất bản ghi", 66.5), ("Ghép nhầm", 79.5), ("Bị cắt cụt", 89.7)]; sach = 94.6; X = lambda v: v / 100 * 330
    css = f""".ph{{transform-origin:760px 0;animation:ph 8s cubic-bezier(.5,0,.2,1) infinite}}@keyframes ph{{0%,12%{{transform:scaleX(var(--s))}}40%,90%{{transform:none}}100%{{transform:scaleX(var(--s))}}}}
.so{{animation:so 8s infinite}}@keyframes so{{0%,34%{{opacity:0}}42%,90%{{opacity:1}}96%,100%{{opacity:0}}}}"""
    than = f'<text x="54" y="126" class="t" font-size="56" fill="{THAN}">Lỗi im lặng</text>'
    than += "".join(f'<text x="742" y="{74+i*42}" class="n" font-size="23" fill="{THAN}" text-anchor="end">{t}</text><rect class="ph" style="--s:{sach/v:.3f}" x="760" y="{52+i*42}" width="{X(v):.0f}" height="29" rx="6" fill="#B97400"/><text x="{760+X(sach)+16:.0f}" y="{74+i*42}" class="n so" font-size="23" fill="{THAN}">{str(v).replace(".", ",")}%</text>' for i, (t, v) in enumerate(ds))
    than += f'<path d="M{760+X(sach):.0f} 36V180" stroke="{DAM}" stroke-width="3" stroke-dasharray="7 6"/><text x="{760+X(sach):.0f}" y="27" class="n" font-size="20" fill="{DAM}" text-anchor="middle">Dữ liệu sạch 94,6%</text>'
    hinh("loi-im-lang", W, H, KHOAI, "Lỗi im lặng. Biểu đồ động: dữ liệu sạch tìm đúng 94,6%; mất bản ghi còn 66,5%, ghép nhầm còn 79,5%, bị cắt cụt còn 89,7%.", css, than)


# ---------- TwinHouse: từ khung hình video sang vật 3D có vùng va chạm ----------
def twinhouse():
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
    than = ten("TwinHouse").replace('font-size="62"', 'font-size="56"') + f'<clipPath id="v"><rect x="480" y="42" width="210" height="126" rx="10"/></clipPath><g clip-path="url(#v)"><rect x="480" y="42" width="210" height="126" fill="{THAN}"/><g class="quay">{ke}</g><path d="M480 160H690" stroke="{HOA}" stroke-width="3"/></g><rect x="480" y="42" width="210" height="126" rx="10" fill="none" stroke="#fff" stroke-width="3"/><circle class="ghi" cx="498" cy="60" r="6" fill="{NGHE}"/>'
    than += "".join(hop(*v, i) for i, v in enumerate(ds))
    hinh("twinhouse", W, H, DAM, "TwinHouse. Hình động: video nhà kho biến thành các vật 3D, mỗi vật có vùng va chạm bao quanh.", css, than)


for f in (dau_trang, sentinel, giam_sat_llm, loi_im_lang, maphub, twinhouse):
    if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
