"""Package a silent 1080 by 500 game capture with its studio and website."""
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
COURT = "<title>Prism Court" in (ROOT/"public/index.html").read_text(encoding="utf-8")
TITLE = "Prism Court" if COURT else "Tidemark 72"
ACCENT = "#86f6ff" if COURT else "#ff733d"
STEM = TITLE.replace(" ", "-")
HOME = "https://heartbeatobservatory.com/"
SLUG = STEM.lower()
TARGET = ROOT/(STEM+".mp4")


def card():
    emblem = ('<path d="M130 22L249 228H182L130 133L101 185H121L113 171L131 145L170 218H13Z"/>'
              if COURT else
              '<path fill="none" stroke="currentColor" stroke-width="14" stroke-linejoin="miter" '
              'd="M0 135H62L88 74L132 193L169 105L190 135H264"/>')
    title, ending = TITLE.upper().split(" ")
    return f"""<!doctype html><meta charset="utf-8">
    <style>
    @font-face{{font-family:Tall;src:url(./public/assets/barlow-condensed.woff2);font-weight:100 900}}
    @font-face{{font-family:Barlow;src:url(./public/assets/barlow.woff2);font-weight:100 900}}
    html{{background:#061826}}
    body{{height:100vh;margin:0;background:#061826 radial-gradient(ellipse 74% 130% at 87% 78%,#164258,#061826 78%);
    color:#fff9ee;font:600 20px Barlow;letter-spacing:.3px;overflow:hidden}}
    main{{position:absolute;top:76px;left:72px}}
    h1{{font:800 101px/.96 Tall;transform:skew(-7deg);margin:22px 0 20px -1px;letter-spacing:-2px}}
    b{{color:{ACCENT};font-weight:800}}
    strong{{font:700 31px Tall;letter-spacing:4px;text-transform:uppercase}}
    address{{font:600 32px Barlow;color:{ACCENT};font-style:normal}}
    footer{{margin-top:46px;font:500 19px/1.45 Barlow;color:#c7dce4}}
    i{{display:inline-block;width:28px;height:4px;margin:0 13px 8px 1px;background:{ACCENT}}}
    svg{{position:absolute;right:-110px;top:-67px;width:640px;height:640px;color:{ACCENT};fill:currentColor}}
    </style>
    <svg viewBox="-190 -190 640 640">
     <g fill="none" stroke="currentColor" stroke-width="1" opacity=".30">
      <circle cx="130" cy="130" r="164"/><circle cx="130" cy="130" r="198" stroke-dasharray="2 10"/>
      <circle cx="130" cy="130" r="208"/><circle cx="130" cy="130" r="245"/>
      <circle cx="130" cy="130" r="268" stroke-dasharray="1 6"/>
      <circle cx="130" cy="130" r="280"/><path d="M130 -195V-36M130 296V465M-188 130H-34M294 130H467"/>
     </g>
     <path fill="none" stroke="currentColor" stroke-width="5" d="M-78 130A208 208 0 0 1 130 -78"/>
     <g transform="translate(12,5) scale(.91)">{emblem}</g>
    </svg>
    <main><strong><i></i>Heartbeat Observatory</strong><h1>{title} <b>{ending}</b></h1>
    <address>heartbeatobservatory.com</address>
    <footer>Idea by Jaron K. Bragg &nbsp; · &nbsp; Built by Codex &nbsp; · &nbsp; Launch by Claude<br>
    Heartbeat Observatory LLC &nbsp; / &nbsp; Fort Wayne, Indiana</footer></main>"""


def export(source, start=0):
    source = Path(source).resolve()
    assert source != TARGET and source.is_file()
    with TemporaryDirectory(dir=ROOT,prefix=".promo-") as temp:
        work=Path(temp)
        html=work/"card.html"
        html.write_text(card().replace("url(./public/", "url(../public/"),encoding="utf-8")
        with sync_playwright() as browser_api:
            browser=browser_api.chromium.launch(headless=True)
            page=browser.new_page(viewport={"width":1080,"height":500})
            page.goto(html.as_uri())
            page.evaluate("document.fonts.ready")
            assert page.evaluate("document.querySelector('h1').getBoundingClientRect().right < 740")
            assert page.evaluate("getComputedStyle(document.body).backgroundColor === 'rgb(6, 24, 38)'")
            page.screenshot(path=work/"card.png")
            browser.close()
        output=work/"release.mp4"
        graph=("[0:v]fps=25,setsar=1,setpts=PTS-STARTPTS[play];"
               "[1:v]fps=25,setsar=1,format=yuv420p,fade=t=in:d=0.22,setpts=PTS-STARTPTS[end];"
               "[play][end]concat=n=2:v=1:a=0[out]")
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-nostdin","-ss",str(start),
                        "-i",str(source),"-loop","1","-framerate","25","-t","3.8","-i",str(work/"card.png"),
                        "-filter_complex",graph,"-map","[out]","-an","-c:v","libx264","-threads","3",
                        "-crf","17","-preset","veryfast","-pix_fmt","yuv420p","-movflags","+faststart",
                        "-metadata","title="+TITLE+" | Heartbeat Observatory",
                        "-metadata","artist=Heartbeat Observatory LLC",
                        "-metadata","comment="+HOME+"games/"+SLUG+"/",str(output)],check=True)
        output.replace(TARGET)
        print("Packaged",TITLE,TARGET.stat().st_size)


if __name__=="__main__":
    export(sys.argv[1])
