"""Draw the illustration PNGs for the Mac guide into docs/img.

Each picture is a small HTML mock-up, screenshotted with Microsoft Edge (headless) so Thai
text is shaped correctly. game.png is a real frame from starter.py (needs pygame-ce).
    python docs/src/make_images.py            # all pictures
    python docs/src/make_images.py open-anyway # only the named ones
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
OUT = REPO / 'docs' / 'img'
MOCK = HERE / 'mock'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: %(w)dpx; height: %(h)dpx; background: #EEF2F8; font-family: 'Leelawadee UI', Tahoma, sans-serif;
       color: #1B2440; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.win { background: #FFFFFF; border-radius: 14px; box-shadow: 0 12px 40px rgba(20,30,60,.25); overflow: hidden; position: relative; }
.bar { height: 38px; background: #E9EBEF; display: flex; align-items: center; padding: 0 14px; gap: 8px; border-bottom: 1px solid #D5D8DE; }
.dot { width: 13px; height: 13px; border-radius: 50%%; }
.r { background: #FF5F57; } .y { background: #FEBC2E; } .g { background: #28C840; }
.title { flex: 1; text-align: center; font: 600 15px -apple-system, 'Segoe UI', sans-serif; color: #4A4F5A; margin-right: 60px; }
.url { flex: 1; margin: 0 40px; background: #FFFFFF; border-radius: 8px; padding: 5px 14px; font: 14px 'Segoe UI', sans-serif; color: #3A4050; }
.term { background: #1E1F29; color: #E8E8E8; font: 19px/1.6 Consolas, Menlo, monospace; padding: 20px 26px; }
.term .p { color: #7FD87F; } .term .hl { color: #FFD866; }
.callout { position: absolute; background: #E8533D; color: #FFFFFF; font-weight: 700; font-size: 20px;
           padding: 8px 16px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,.2); }
.btn { display: inline-block; border-radius: 8px; padding: 9px 22px; font: 600 16px 'Segoe UI', sans-serif; }
.primary { background: #2DA44E; color: #FFFFFF; }
.blue { background: #0A66D8; color: #FFFFFF; }
.ghost { background: #F2F3F5; color: #333; border: 1px solid #CCD; }
.ring { outline: 4px solid #E8533D; outline-offset: 3px; }
"""

DOTS = '<span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>'

MOCKS = {
    'flow': (1200, 400, """
<div style="display:flex;align-items:center;gap:18px">
  <div style="width:300px;background:#16224A;color:#fff;border-radius:18px;padding:22px;text-align:center">
    <div style="font-size:42px">☁️</div><div style="font-size:24px;font-weight:700">GitHub ต้นฉบับ</div>
    <div style="font:15px Consolas">jiraphat-ai/Ram-jump-obby</div></div>
  <div style="text-align:center;color:#2B50C8;font-weight:700;font-size:22px">git clone<br><span style="font-size:46px">➜</span></div>
  <div style="width:260px;background:#FFF0B3;border-radius:18px;padding:22px;text-align:center">
    <div style="font-size:42px">💻</div><div style="font-size:24px;font-weight:700">Mac ของน้อง</div>
    <div style="font-size:16px">แก้เกม · เล่น · เซฟ</div></div>
  <div style="text-align:center;color:#2DA44E;font-weight:700;font-size:22px">git push<br><span style="font-size:46px">➜</span></div>
  <div style="width:300px;background:#E2F2C8;border-radius:18px;padding:22px;text-align:center">
    <div style="font-size:42px">⭐</div><div style="font-size:24px;font-weight:700">GitHub ของน้องเอง</div>
    <div style="font:15px Consolas">ชื่อบัญชี/ram-jump-obby</div></div>
</div>"""),

    'signup': (1000, 640, f"""
<div class="win" style="width:900px;height:560px">
  <div class="bar">{DOTS}<span class="url">🔒 github.com/signup</span></div>
  <div style="background:#0D1117;height:522px;color:#E6EDF3;padding:40px 120px;font-family:'Segoe UI',sans-serif">
    <div style="font-size:28px;font-weight:600;margin-bottom:26px">Welcome to GitHub!</div>
    <div style="font-size:15px;color:#9AA4B2">Email*</div>
    <div style="border:1px solid #30363D;border-radius:6px;padding:10px;margin:6px 0 16px;font-size:17px">parent@example.com</div>
    <div style="font-size:15px;color:#9AA4B2">Password*</div>
    <div style="border:1px solid #30363D;border-radius:6px;padding:10px;margin:6px 0 16px;font-size:17px">••••••••••••</div>
    <div style="font-size:15px;color:#9AA4B2">Username*</div>
    <div style="border:1px solid #30363D;border-radius:6px;padding:10px;margin:6px 0 22px;font-size:17px">ram-codes-games</div>
    <span class="btn primary ring">Continue</span>
  </div>
  <div class="callout" style="left:560px;top:150px">ผู้ปกครองกรอกอีเมล + รหัสผ่าน</div>
  <div class="callout" style="left:560px;top:345px;background:#2B50C8">ชื่อเล่นสนุก ๆ ไม่ใช่ชื่อจริง</div>
</div>"""),

    'python-pkg': (1000, 620, f"""
<div class="win" style="width:860px;height:540px">
  <div class="bar">{DOTS}<span class="title">Install Python</span></div>
  <div style="display:flex;height:502px;font-family:'Segoe UI',sans-serif">
    <div style="width:220px;background:#F4F5F7;padding:30px 24px;font-size:16px;line-height:2.1;color:#555">
      ● Introduction<br>○ Read Me<br>○ License<br>○ Destination<br>○ Installation Type<br>○ Installation<br>○ Summary</div>
    <div style="flex:1;padding:34px;position:relative">
      <div style="font-size:21px;font-weight:600;margin-bottom:14px">Welcome to the Python Installer</div>
      <div style="font-size:16px;color:#444;line-height:1.6">Python for macOS 3.12.x<br>This package will install Python…</div>
      <div style="position:absolute;right:30px;bottom:26px;display:flex;gap:12px">
        <span class="btn ghost">Go Back</span><span class="btn blue ring">Continue</span></div>
    </div>
  </div>
  <div class="callout" style="left:380px;top:330px">กด Continue ไปเรื่อย ๆ → Agree → Install</div>
</div>"""),

    'terminal-git': (1000, 560, f"""
<div class="win" style="width:900px;height:480px">
  <div class="bar">{DOTS}<span class="title">Terminal</span></div>
  <div class="term" style="height:442px">ram@Mac ~ % <span class="hl">git --version</span><br>&nbsp;</div>
  <div style="position:absolute;left:150px;top:150px;width:600px;background:#F6F6F6;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.4);padding:26px;font-family:'Segoe UI',sans-serif">
    <div style="font-size:17px;font-weight:600;margin-bottom:10px">The "git" command requires the command line developer tools. Would you like to install the tools now?</div>
    <div style="display:flex;gap:10px;justify-content:flex-end;margin-top:18px"><span class="btn ghost">Get Xcode</span><span class="btn ghost">Not Now</span><span class="btn blue ring">Install</span></div>
  </div>
  <div class="callout" style="left:560px;top:400px">กด Install แล้วรอ 5–15 นาที</div>
</div>"""),

    'gh-login': (1000, 560, f"""
<div class="win" style="width:900px;height:480px">
  <div class="bar">{DOTS}<span class="title">Terminal</span></div>
  <div class="term" style="height:442px;font-size:18px">ram@Mac ~ % <span class="hl">gh auth login</span><br>
  ? Where do you use GitHub? <span class="p">GitHub.com</span><br>
  ? What is your preferred protocol for Git operations? <span class="p">HTTPS</span><br>
  ? Authenticate Git with your GitHub credentials? <span class="p">Yes</span><br>
  ? How would you like to authenticate GitHub CLI? <span class="p">Login with a web browser</span><br><br>
  ! First copy your one-time code: <span class="hl">ABCD-1234</span><br>
  Press Enter to open github.com in your browser...<br>
  ✓ Logged in as <span class="p">ram-codes-games</span></div>
  <div class="callout" style="left:520px;top:300px">ผู้ปกครองล็อกอินในเบราว์เซอร์<br>แล้วกรอกรหัส 8 ตัวนี้</div>
</div>"""),

    'vscode-ext': (1100, 640, f"""
<div class="win" style="width:1000px;height:560px">
  <div class="bar">{DOTS}<span class="title">Extensions — Visual Studio Code</span></div>
  <div style="display:flex;height:522px;font-family:'Segoe UI',sans-serif">
    <div style="width:56px;background:#2C2C32;display:flex;flex-direction:column;align-items:center;gap:22px;padding-top:18px;font-size:24px;color:#888">
      <span>📄</span><span>🔍</span><span>⑂</span><span style="color:#fff;border-left:3px solid #0A84FF;padding-left:6px">▦</span></div>
    <div style="width:420px;background:#252529;color:#CCC;padding:16px">
      <div style="font-size:13px;letter-spacing:1px;margin-bottom:10px">EXTENSIONS</div>
      <div style="background:#3A3A40;border-radius:4px;padding:7px 10px;color:#fff;margin-bottom:16px">python</div>
      <div style="display:flex;gap:12px;align-items:flex-start;background:#37373D;padding:12px;border-radius:6px">
        <div style="width:46px;height:46px;border-radius:8px;background:linear-gradient(#3776AB,#FFD43B)"></div>
        <div style="flex:1"><div style="color:#fff;font-weight:600">Python</div><div style="font-size:13px">IntelliSense, Linting, Debugging…</div>
        <div style="font-size:13px;color:#4AA3FF">Microsoft ✔</div></div>
        <span class="btn blue ring" style="padding:5px 14px;font-size:14px">Install</span></div>
    </div>
    <div style="flex:1;background:#1E1E1E"></div>
  </div>
  <div class="callout" style="left:520px;top:300px">1) กดไอคอนสี่เหลี่ยม 4 ช่อง<br>2) พิมพ์ python<br>3) เลือกของ Microsoft → Install</div>
</div>"""),

    'vscode-venv': (1200, 720, f"""
<div class="win" style="width:1120px;height:650px">
  <div class="bar">{DOTS}<span class="title">starter.py — Ram-jump-obby</span></div>
  <div style="display:flex;height:586px;font-family:'Segoe UI',sans-serif">
    <div style="width:250px;background:#252529;color:#CCC;padding:12px 14px;font-size:15px;line-height:1.75">
      <div style="font-size:12px;letter-spacing:1px">EXPLORER</div>
      <div style="font-weight:600;color:#fff">⌄ RAM-JUMP-OBBY</div>
      &nbsp;› .venv<br>&nbsp;› docs<br>&nbsp;› fonts<br>&nbsp;› images<br>&nbsp;&nbsp;check_work.py<br>&nbsp;&nbsp;README.md<br>&nbsp;&nbsp;requirements.txt<br>&nbsp;&nbsp;run.sh<br>
      <span style="background:#37373D;color:#fff">&nbsp;&nbsp;starter.py&nbsp;</span><br>&nbsp;&nbsp;studio.py</div>
    <div style="flex:1;display:flex;flex-direction:column">
      <div style="flex:1;background:#1E1E1E;color:#D4D4D4;font:16px/1.6 Consolas,monospace;padding:14px 18px">
        <span style="color:#6A9955"># Ram's Jump Obby · Sky Islands</span><br>
        <span style="color:#C586C0">import</span> studio <span style="color:#C586C0">as</span> g<br><br>
        speed = <span style="color:#B5CEA8">200</span><br>GRAVITY = <span style="color:#B5CEA8">1200</span><br>
        TIME_LIMIT = <span style="color:#B5CEA8">20.0</span>&nbsp;&nbsp;<span style="color:#6A9955"># 20 วินาที</span></div>
      <div style="height:250px;background:#181818;border-top:1px solid #333;color:#CCC;font:16px/1.6 Consolas,monospace;padding:10px 18px">
        <div style="font:12px 'Segoe UI';letter-spacing:1px;margin-bottom:6px">TERMINAL</div>
        ram@Mac Ram-jump-obby % <span style="color:#FFD866">python3.12 -m venv .venv</span><br>
        ram@Mac Ram-jump-obby % <span style="color:#FFD866">source .venv/bin/activate</span><br>
        <span style="color:#7FD87F">(.venv)</span> ram@Mac Ram-jump-obby % <span style="color:#FFD866">pip install -r requirements.txt</span><br>
        Successfully installed pygame-ce-2.5.8<br>
        <span style="color:#7FD87F">(.venv)</span> ram@Mac Ram-jump-obby % <span style="color:#FFD866">python starter.py</span></div>
    </div>
  </div>
  <div style="height:26px;background:#0A66D8;color:#fff;font:13px 'Segoe UI';display:flex;align-items:center;justify-content:flex-end;padding:0 14px;gap:18px">
    <span>Python</span><span class="ring" style="padding:0 6px">3.12.x ('.venv': venv)</span></div>
  <div class="callout" style="left:560px;top:330px">(.venv) ขึ้นหน้าบรรทัด = ห้องพร้อมใช้</div>
  <div class="callout" style="left:700px;top:560px;background:#2B50C8">มุมขวาล่างต้องเป็น .venv</div>
</div>"""),

    'newrepo': (1000, 680, f"""
<div class="win" style="width:900px;height:600px">
  <div class="bar">{DOTS}<span class="url">🔒 github.com/new</span></div>
  <div style="background:#0D1117;height:562px;color:#E6EDF3;padding:30px 80px;font-family:'Segoe UI',sans-serif">
    <div style="font-size:26px;font-weight:600;margin-bottom:20px">Create a new repository</div>
    <div style="font-size:15px;color:#9AA4B2">Repository name *</div>
    <div style="border:1px solid #30363D;border-radius:6px;padding:9px;margin:6px 0 18px;font-size:17px;width:360px">ram-jump-obby</div>
    <div style="border:1px solid #30363D;border-radius:6px;padding:12px 16px;margin-bottom:10px;color:#9AA4B2">○ Public&nbsp;&nbsp;Anyone on the internet can see this repository.</div>
    <div class="ring" style="border:1px solid #30363D;border-radius:6px;padding:12px 16px;margin-bottom:18px">● <b>Private</b>&nbsp;&nbsp;You choose who can see and commit to this repository.</div>
    <div style="margin-bottom:22px;color:#9AA4B2">☐ Add a README file&nbsp;&nbsp;&nbsp;☐ .gitignore&nbsp;&nbsp;&nbsp;☐ license</div>
    <span class="btn primary ring">Create repository</span>
  </div>
  <div class="callout" style="left:540px;top:90px">ตั้งชื่อ ram-jump-obby</div>
  <div class="callout" style="left:560px;top:395px;background:#2B50C8">ไม่ติ๊กอะไรเลยตรงนี้!</div>
</div>"""),

    'terminal-clone': (1000, 520, f"""
<div class="win" style="width:900px;height:440px">
  <div class="bar">{DOTS}<span class="title">Terminal</span></div>
  <div class="term" style="height:402px;font-size:18px">ram@Mac ~ % <span class="hl">mkdir -p ~/Projects</span><br>
  ram@Mac ~ % <span class="hl">cd ~/Projects</span><br>
  ram@Mac Projects % <span class="hl">git clone https://github.com/jiraphat-ai/Ram-jump-obby.git</span><br>
  Cloning into 'Ram-jump-obby'...<br>
  Receiving objects: 100% (25/25), done.<br>
  ram@Mac Projects % <span class="hl">cd Ram-jump-obby</span><br>
  ram@Mac Ram-jump-obby % <span class="hl">ls</span><br>
  README.md  check_work.py  docs  fonts  images  requirements.txt  run.sh  starter.py  studio.py</div>
  <div class="callout" style="left:520px;top:330px">เห็นไฟล์เกมครบ = clone สำเร็จ!</div>
</div>"""),

    'open-anyway': (1000, 600, f"""
<div class="win" style="width:900px;height:520px">
  <div class="bar">{DOTS}<span class="title">Privacy &amp; Security</span></div>
  <div style="display:flex;height:482px;font-family:'Segoe UI',sans-serif">
    <div style="width:230px;background:#F4F5F7;padding:22px 18px;font-size:15px;line-height:2.2;color:#444">
      General<br>Appearance<br>Desktop &amp; Dock<br>Displays<br><span style="background:#0A66D8;color:#fff;border-radius:6px;padding:3px 8px">Privacy &amp; Security</span><br>Touch ID &amp; Password</div>
    <div style="flex:1;padding:30px 34px">
      <div style="font-size:22px;font-weight:600;margin-bottom:18px">Security</div>
      <div style="font-size:15px;color:#555;margin-bottom:10px">Allow applications from</div>
      <div style="font-size:16px;margin-bottom:22px">App Store &amp; Known Developers ⌄</div>
      <div style="background:#F6F7F9;border:1px solid #E1E3E8;border-radius:10px;padding:16px;display:flex;align-items:center;gap:16px">
        <div style="flex:1;font-size:16px">“RamJumpObby” was blocked to protect your Mac.</div>
        <span class="btn ghost ring">Open Anyway</span></div>
    </div>
  </div>
  <div class="callout" style="left:400px;top:400px">เลื่อนลงมาหาบรรทัดนี้ แล้วกด Open Anyway</div>
</div>"""),

    'song': (1200, 330, """
<div style="display:flex;align-items:center;gap:14px">
  <div style="width:250px;background:#E6EEFD;border-radius:18px;padding:18px;text-align:center"><div style="font-size:34px">🔍</div><div style="font:700 22px Consolas">git status</div><div style="font-size:18px">1 ดูว่าอะไรเปลี่ยน</div></div>
  <div style="font-size:40px;color:#2B50C8">➜</div>
  <div style="width:250px;background:#FFF0B3;border-radius:18px;padding:18px;text-align:center"><div style="font-size:34px">🧺</div><div style="font:700 22px Consolas">git add .</div><div style="font-size:18px">2 ใส่ตะกร้า</div></div>
  <div style="font-size:40px;color:#2B50C8">➜</div>
  <div style="width:250px;background:#E2F2C8;border-radius:18px;padding:18px;text-align:center"><div style="font-size:34px">💾</div><div style="font:700 20px Consolas">git commit -m "…"</div><div style="font-size:18px">3 กดเซฟ + โน้ต</div></div>
  <div style="font-size:40px;color:#2B50C8">➜</div>
  <div style="width:250px;background:#E6EEFD;border-radius:18px;padding:18px;text-align:center"><div style="font-size:34px">🚀</div><div style="font:700 22px Consolas">git push</div><div style="font-size:18px">4 ส่งขึ้น GitHub</div></div>
</div>"""),
}


def shoot(name, w, h, body):
    MOCK.mkdir(exist_ok=True)
    path = MOCK / f'{name}.html'
    css = BASE_CSS % {'w': w, 'h': h}
    path.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>'
                    f'<body>{body}</body></html>', encoding='utf-8')
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=2', f'--window-size={w},{h}',
                    f'--screenshot={OUT / (name + ".png")}', path.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def game_shot():
    """A real frame from starter.py. Run with a Python that has pygame-ce."""
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    sys.path.insert(0, str(REPO))
    import pygame
    import studio as g
    g.held = lambda k: False
    import starter as s
    pygame.init()
    g.screen = pygame.display.set_mode((800, 600))
    s.reset(); s.x, s.y, s.on_ground, s.vy, s.time_left = 230, 470, False, -200, 12.4
    s.draw()
    pygame.image.save(g.screen, str(OUT / 'game.png'))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = sys.argv[1:] or list(MOCKS) + ['game']
    for name in wanted:
        if name == 'game':
            game_shot()
        else:
            w, h, body = MOCKS[name]
            shoot(name, w, h, body)
        print('drew', name)
