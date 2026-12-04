"""Single source for the Mac guide. build_guide.py turns this into README.md and the Word/PDF files.

Block types:
  ('h1', text) ('h2', text) ('p', text) ('steps', [..]) ('bullets', [..])
  ('code', text) ('img', file, caption) ('tip', text) ('warn', text) ('adult', text)
  ('table', [header..], [[row..], ..]) ('pagebreak',)
Inline marks in text: **bold** and `code`.
"""
REPO_URL = 'https://github.com/jiraphat-ai/Ram-jump-obby.git'

TITLE = 'Ram’s Jump Obby · คู่มือสำหรับ Mac'
SUBTITLE = 'โคลนเกม · ติดตั้ง Python + VS Code · ตั้งห้อง .venv · ส่งเกมขึ้น GitHub ของตัวเอง'

BLOCKS = [
    ('p', 'คู่มือนี้พาทำทีละขั้นบน **Mac** ตั้งแต่สมัคร GitHub จนเอาเกม **Ram’s Jump Obby** '
          '(จิ้งจอกเก็บอัญมณี เหยียบด้วง ภายใน **20 วินาที**) มาเล่นและแก้ในเครื่องตัวเอง แล้วส่งขึ้น GitHub ของตัวเอง'),
    ('img', 'flow.png', 'ภาพรวม: ดึงเกมจาก GitHub ต้นฉบับ (clone) → แก้และเล่นบน Mac → ส่งขึ้น GitHub ของตัวเอง (push)'),
    ('table', ['ขั้น', 'ทำอะไร', 'ใครทำ', 'เวลา'], [
        ['ทางลัด', 'ดาวน์โหลดเกมสำเร็จรูป เล่นเลย', 'น้อง + 👨‍👩‍👦', '3 นาที'],
        ['1', 'สมัคร GitHub', '👨‍👩‍👦 ผู้ใหญ่ + น้อง', '10 นาที'],
        ['2', 'ติดตั้ง Python 3.12', '👨‍👩‍👦 ผู้ใหญ่ใส่รหัสเครื่อง', '5 นาที'],
        ['3', 'ติดตั้ง Git', 'น้อง', '5–15 นาที'],
        ['4', 'ล็อกอิน GitHub ในเครื่อง', '👨‍👩‍👦 ผู้ใหญ่ล็อกอิน', '5 นาที'],
        ['5', 'ติดตั้ง VS Code + ส่วนเสริม Python', 'น้อง', '5 นาที'],
        ['6', 'โคลนเกมลงเครื่อง', 'น้อง', '2 นาที'],
        ['7', 'ตั้งห้อง .venv แล้วเล่นเกม', 'น้อง', '5 นาที'],
        ['8', 'ส่งเกมขึ้น GitHub ของตัวเอง', 'น้อง', '5 นาที'],
        ['9', 'ทุกครั้งที่แก้เกม', 'น้อง', '1 นาที'],
    ]),
    ('adult', 'ผู้ปกครอง: GitHub ให้สมัครได้เมื่ออายุ **13 ปีขึ้นไป** จึงต้องใช้ **บัญชีของผู้ปกครอง** '
              'ขั้นที่มีป้าย 👨‍👩‍👦 ผู้ใหญ่ต้องเป็นคนกรอกอีเมล รหัสผ่าน หรือรหัสเครื่องเอง น้องไม่ต้องรู้รหัสผ่าน'),
    ('h2', 'ก่อนเริ่ม: รู้จัก Terminal'),
    ('p', '**Terminal** คือหน้าต่างที่เราพิมพ์คำสั่งให้คอมพิวเตอร์ทำ เปิดได้โดยกด **⌘ Command + Space** '
          'พิมพ์ `Terminal` แล้วกด **Enter**'),
    ('bullets', [
        'พิมพ์คำสั่งให้ **เหมือนเป๊ะ** ทุกตัวอักษร เว้นวรรค และจุด แล้วกด **Enter**',
        'คัดลอกจากคู่มือไปวางได้ (⌘C แล้ว ⌘V)',
        'ตอน Terminal ถามรหัสผ่านเครื่อง จะ **ไม่เห็นตัวอักษรขึ้น** เป็นเรื่องปกติ พิมพ์แล้วกด Enter ได้เลย',
    ]),

    ('h1', 'ทางลัด · เล่นเลยไม่ต้องติดตั้ง 🎮'),
    ('p', 'อยากเล่นเกมอย่างเดียว ยังไม่แก้โค้ด? ดาวน์โหลดตัวเกมสำเร็จรูปได้เลย **ไม่ต้องติดตั้ง Python** '
          '(ถ้าอยากแก้โค้ดและส่งขึ้น GitHub ให้ทำขั้นที่ 1–9 ข้างล่าง)'),
    ('steps', [
        'เปิด Safari เข้า **github.com/jiraphat-ai/Ram-jump-obby/releases/latest**',
        'ดูว่า Mac ใช้ชิปอะไร: กดโลโก้ **Apple มุมซ้ายบน → About This Mac** ดูบรรทัด **Chip**',
        'ชิปขึ้นต้นว่า **Apple M** (M1, M2, M3, M4) → ดาวน์โหลด `RamJumpObby-Mac-AppleSilicon.zip` · ถ้าเป็น **Intel** → ดาวน์โหลด `RamJumpObby-Mac-Intel.zip`',
        'ดับเบิลคลิกไฟล์ `.zip` ในโฟลเดอร์ Downloads จะได้ **RamJumpObby** แล้วลากไปไว้ใน **Applications**',
        'ดับเบิลคลิก RamJumpObby ครั้งแรก Mac จะบอกว่าเปิดไม่ได้ (เพราะไม่ได้มาจาก App Store) กด **Done**',
        '👨‍👩‍👦 เปิด **System Settings → Privacy & Security** เลื่อนลงล่างสุด เจอ “RamJumpObby was blocked” กด **Open Anyway** แล้วผู้ใหญ่ใส่รหัสเครื่อง',
        'ดับเบิลคลิกอีกครั้ง กด **Open** เล่นได้เลย! ครั้งต่อไปเปิดได้ทันที',
    ]),
    ('img', 'open-anyway.png', 'เปิดครั้งแรก: System Settings → Privacy & Security → Open Anyway'),
    ('tip', 'macOS รุ่นเก่า (ก่อน 15 Sequoia) ทำง่ายกว่า: **คลิกขวา** ที่ RamJumpObby → **Open** → **Open**'),
    ('tip', 'เครื่อง **Windows**: ดาวน์โหลด `RamJumpObby-Windows.exe` แล้วดับเบิลคลิก ถ้าขึ้น *Windows protected your PC* กด **More info → Run anyway**'),

    ('h1', 'ขั้นที่ 1 · สมัคร GitHub 👨‍👩‍👦'),
    ('p', '**GitHub** คือเว็บไซต์รับฝากโปรเจกต์ เหมือนตู้เก็บของบนอินเทอร์เน็ต คอมพังงานก็ไม่หาย'),
    ('steps', [
        'เปิด Safari เข้า **github.com/signup**',
        'ผู้ใหญ่กรอก **Email** (อีเมลผู้ปกครอง) และ **Password** (รหัสที่เดายาก)',
        'ตั้ง **Username** เป็นชื่อเล่นสนุก ๆ เช่น `ram-codes-games` **ห้ามใช้ชื่อจริงนามสกุล**',
        'กด **Continue** แล้วทำภารกิจยืนยันว่าเป็นคน (เช่นเลือกภาพ)',
        'เปิดอีเมล เอา **รหัส 8 ตัว** ที่ GitHub ส่งมากรอก',
        'ถ้าถามแผนที่ใช้ เลือก **Free** (ฟรี)',
    ]),
    ('img', 'signup.png', 'หน้าสมัคร GitHub: ผู้ใหญ่กรอกอีเมลกับรหัสผ่าน น้องช่วยคิดชื่อผู้ใช้'),
    ('tip', 'เก็บอีเมลแบบซ่อนไว้: เข้า **Settings → Emails** ติ๊ก **Keep my email addresses private** '
            'แล้วจดอีเมลที่ลงท้าย `@users.noreply.github.com` ไว้ใช้ในขั้นที่ 8'),

    ('pagebreak',),
    ('h1', 'ขั้นที่ 2 · ติดตั้ง Python 3.12 👨‍👩‍👦'),
    ('p', '**Python** คือภาษาที่ใช้เขียนเกมนี้ ต้องใช้ **3.12** (เวอร์ชันที่คอร์สทดสอบแล้ว)'),
    ('steps', [
        'เปิด Safari เข้า **python.org/downloads/macos**',
        'หาหัวข้อ **Python 3.12.x** (เลข x ล่าสุด) แล้วคลิก **macOS 64-bit universal2 installer**',
        'เปิดไฟล์ `.pkg` ในโฟลเดอร์ Downloads',
        'กด **Continue** ไปเรื่อย ๆ → **Agree** → **Install**',
        '👨‍👩‍👦 ผู้ใหญ่ใส่รหัสผ่านเครื่อง Mac → รอจนขึ้น **The installation was successful** → **Close**',
        'มีหน้าต่างโฟลเดอร์ Python 3.12 เด้งขึ้น ดับเบิลคลิก **Install Certificates.command** (ช่วยให้ดาวน์โหลดได้ไม่ติด) แล้วปิดได้',
    ]),
    ('img', 'python-pkg.png', 'ตัวติดตั้ง Python: กด Continue ไปเรื่อย ๆ จนถึง Install'),
    ('p', '**เช็กว่าติดตั้งแล้ว:** เปิด Terminal แล้วพิมพ์'),
    ('code', 'python3.12 --version'),
    ('p', 'ต้องเห็น `Python 3.12.x` ✓'),
    ('warn', 'อย่าติดตั้ง 3.13 หรือ 3.14 แทน เวอร์ชันใหม่กว่าอาจติดตั้งตัวเกมไม่ผ่าน'),

    ('h1', 'ขั้นที่ 3 · ติดตั้ง Git'),
    ('p', '**Git** คือโปรแกรม **กดเซฟที่ย้อนกลับได้** และใช้คุยกับ GitHub'),
    ('steps', [
        'เปิด Terminal แล้วพิมพ์ `git --version` กด Enter',
        'ถ้ามีหน้าต่างถามให้ติดตั้ง **command line developer tools** กด **Install** → **Agree**',
        'รอ 5–15 นาที (ระหว่างนี้ไปขั้นที่ 4 ก่อนได้)',
        'พิมพ์ `git --version` อีกครั้ง ต้องเห็น `git version 2.xx` ✓',
    ]),
    ('img', 'terminal-git.png', 'พิมพ์ git --version ครั้งแรก Mac จะถามให้ติดตั้งเครื่องมือ กด Install'),

    ('pagebreak',),
    ('h1', 'ขั้นที่ 4 · ล็อกอิน GitHub ในเครื่อง 👨‍👩‍👦'),
    ('p', 'ให้ Mac จำไว้ว่าเราเป็นใครบน GitHub จะได้ส่งงานขึ้นไปได้ ใช้โปรแกรมช่วยชื่อ **GitHub CLI** (`gh`)'),
    ('steps', [
        'เข้า **cli.github.com** กด **Download for Mac** แล้วเปิดไฟล์ `.pkg` → **Continue** → **Install**',
        'ใน Terminal พิมพ์ `gh auth login` แล้วตอบด้วยปุ่มลูกศร + Enter:',
        'GitHub.com → **HTTPS** → **Yes** → **Login with a web browser**',
        'Terminal โชว์ **รหัส 8 ตัว** (เช่น `ABCD-1234`) กด Enter เบราว์เซอร์จะเปิดขึ้น',
        '👨‍👩‍👦 ผู้ใหญ่ล็อกอิน GitHub กรอกรหัส 8 ตัว แล้วกด **Authorize**',
        'กลับมาที่ Terminal พิมพ์ `gh auth status` ต้องเห็น **Logged in to github.com** ✓',
    ]),
    ('img', 'gh-login.png', 'gh auth login: ตอบคำถาม 4 ข้อ แล้วให้ผู้ใหญ่ล็อกอินในเบราว์เซอร์'),
    ('warn', 'ถ้า Terminal ถาม **Password** ตอน push หรือ clone **อย่าพิมพ์รหัสบัญชี** (GitHub ไม่รับแล้ว) ให้กด Control + C แล้วทำขั้นที่ 4 ใหม่'),

    ('h1', 'ขั้นที่ 5 · ติดตั้ง VS Code'),
    ('p', '**VS Code** คือโปรแกรมเขียนโค้ด มีสีช่วยอ่าน และมี Terminal อยู่ข้างในด้วย'),
    ('steps', [
        'เข้า **code.visualstudio.com** กด **Download for Mac**',
        'ได้ไฟล์ `.zip` ดับเบิลคลิกให้แตก จะได้แอป **Visual Studio Code**',
        '**ลากแอปไปไว้ในโฟลเดอร์ Applications** (สำคัญ ไม่งั้นอัปเดตไม่ได้)',
        'เปิด VS Code ถ้า Mac ถามว่า “ดาวน์โหลดจากอินเทอร์เน็ต เปิดไหม” กด **Open**',
        'กดไอคอน **สี่เหลี่ยม 4 ช่อง** (Extensions) ทางซ้าย พิมพ์ `python`',
        'เลือก **Python** ของ **Microsoft** (มีเครื่องหมายถูกสีฟ้า) กด **Install**',
    ]),
    ('img', 'vscode-ext.png', 'ติดตั้งส่วนเสริม Python ของ Microsoft ใน VS Code'),
    ('tip', 'ให้พิมพ์ `code .` ใน Terminal แล้วเปิด VS Code ได้: ใน VS Code กด **⌘ + Shift + P** พิมพ์ '
            '`shell command` เลือก **Shell Command: Install ‘code’ command in PATH** (ทำครั้งเดียว)'),

    ('pagebreak',),
    ('h1', 'ขั้นที่ 6 · โคลนเกมลงเครื่อง'),
    ('p', '**clone** = ดึงทั้งโปรเจกต์จาก GitHub ลงมาไว้ในเครื่องเรา เปิด Terminal แล้วพิมพ์ทีละบรรทัด:'),
    ('code', 'mkdir -p ~/Projects\ncd ~/Projects\ngit clone ' + REPO_URL + '\ncd Ram-jump-obby\nls'),
    ('img', 'terminal-clone.png', 'clone สำเร็จ: คำสั่ง ls โชว์ไฟล์เกมครบ'),
    ('table', ['ไฟล์', 'คืออะไร'], [
        ['starter.py', '⭐ ไฟล์เกมของเรา แก้ไฟล์นี้'],
        ['studio.py', 'ตัวช่วยวาดภาพ ห้ามแก้ ห้ามลบ'],
        ['images/ · fonts/', 'ภาพและฟอนต์ของเกม ต้องอยู่ด้วยกันเสมอ'],
        ['check_work.py', 'ตัวตรวจงาน PASS = ผ่าน · NEXT = ยังต้องทำ'],
        ['requirements.txt', 'รายชื่อของที่ต้องติดตั้ง (pygame-ce 2.5.8)'],
        ['run.sh', 'ปุ่มลัดเปิดเกม (สร้าง .venv ให้เอง)'],
        ['.gitignore', 'รายการของที่ไม่ต้องส่งขึ้น GitHub เช่น .venv'],
    ]),
    ('p', '**เปิดโปรเจกต์ใน VS Code:** File → **Open Folder…** → เลือก **Projects → Ram-jump-obby** → **Open** '
          '(ถ้าถาม *Do you trust the authors?* กด **Yes, I trust the authors**)'),

    ('h1', 'ขั้นที่ 7 · ตั้งห้อง .venv แล้วเล่นเกม'),
    ('p', '**.venv** คือ **ห้องส่วนตัวของโปรเจกต์** เก็บตัวเกม pygame-ce ไว้ในห้องนี้ ไม่ปนกับของอื่นในเครื่อง'),
    ('p', 'ใน VS Code เปิด Terminal ด้านล่าง: เมนู **Terminal → New Terminal** แล้วพิมพ์ทีละบรรทัด:'),
    ('code', 'python3.12 -m venv .venv\nsource .venv/bin/activate\npip install -r requirements.txt\npython starter.py'),
    ('table', ['คำสั่ง', 'ทำอะไร'], [
        ['python3.12 -m venv .venv', 'สร้างห้อง .venv (ครั้งเดียว)'],
        ['source .venv/bin/activate', 'เดินเข้าห้อง จะเห็น (.venv) หน้าบรรทัด'],
        ['pip install -r requirements.txt', 'ติดตั้งตัวเกม pygame-ce (ครั้งเดียว ต้องมีเน็ต)'],
        ['python starter.py', 'เปิดเกม! 🎮'],
    ]),
    ('img', 'vscode-venv.png', 'เข้าห้องแล้วจะเห็น (.venv) หน้าบรรทัด และมุมขวาล่างของ VS Code เป็น .venv'),
    ('p', '**ให้ VS Code ใช้ห้องเดียวกัน:** กด **⌘ + Shift + P** พิมพ์ `Python: Select Interpreter` '
          'แล้วเลือกอันที่มีคำว่า **.venv** ครั้งต่อไปกดปุ่ม ▶ มุมขวาบนของ `starter.py` ก็เปิดเกมได้'),
    ('tip', '**ทางลัด:** พิมพ์ `bash run.sh` คำสั่งเดียว มันสร้างห้อง ติดตั้ง และเปิดเกมให้เอง'),
    ('img', 'game.png', 'เกม Ram’s Jump Obby: มุมซ้ายบนมีคะแนน อัญมณีที่เหลือ และเวลา 20 วินาที'),
    ('table', ['ปุ่ม', 'ทำอะไร'], [
        ['← →', 'วิ่ง'],
        ['Space หรือ ↑', 'กระโดด (กระโดดชนใต้แท่น หัวจะชน ไม่ทะลุ)'],
        ['เหยียบด้วงจากข้างบน', '+20 คะแนน · ชนด้านข้าง = แพ้'],
        ['R', 'เริ่มใหม่ (เวลากลับเป็น 20 วินาที)'],
        ['H (กดค้าง)', 'ดูกรอบชน'],
        ['Esc', 'ออกจากเกม'],
    ]),
    ('p', 'เป้าหมาย: เก็บอัญมณีครบ **5 เม็ด** แล้วไปแตะ **ธง** ซ้ายล่าง ภายใน **20 วินาที** ⏱️ '
          '(เหลือไม่ถึง 5 วินาที ตัวเลขเวลาจะเปลี่ยนเป็นสีเหลือง)'),
    ('p', '**ครั้งต่อไปที่เปิด VS Code:** เปิด Terminal ใหม่ แล้วพิมพ์แค่ `source .venv/bin/activate` ตามด้วย `python starter.py` '
          '(ไม่ต้องสร้างห้องหรือติดตั้งซ้ำ)'),

    ('pagebreak',),
    ('h1', 'ขั้นที่ 8 · ส่งเกมขึ้น GitHub ของตัวเอง'),
    ('p', 'ตอนนี้เกมในเครื่องยังผูกกับ GitHub ต้นฉบับ เราจะสร้าง **ตู้ใหม่ของตัวเอง** แล้วส่งเกมขึ้นไป'),
    ('h2', '8.1 สร้าง repository ใหม่บนเว็บ'),
    ('steps', [
        'เข้า **github.com** (ล็อกอินบัญชีของเรา) กดปุ่ม **+** มุมขวาบน → **New repository**',
        'Repository name: `ram-jump-obby`',
        'เลือก **Private** (เห็นได้เฉพาะเรา เพราะมีไฟล์ของคอร์สอยู่ด้วย)',
        '**ไม่ติ๊ก** Add a README / .gitignore / license เพราะเรามีของในเครื่องแล้ว',
        'กด **Create repository** แล้วคัดลอกลิงก์ที่ลงท้าย `.git`',
    ]),
    ('img', 'newrepo.png', 'สร้าง repository ใหม่: ตั้งชื่อ เลือก Private และไม่ติ๊กอะไรเพิ่ม'),
    ('h2', '8.2 บอก Git ว่าเราเป็นใคร (ครั้งเดียวต่อเครื่อง)'),
    ('code', 'git config --global user.name "Ram"\ngit config --global user.email "อีเมล-noreply-จากขั้นที่-1"\ngit config --global init.defaultBranch main'),
    ('h2', '8.3 เปลี่ยนที่อยู่ตู้ แล้วส่งขึ้น'),
    ('p', 'ใน Terminal ของ VS Code (อยู่ในโฟลเดอร์ Ram-jump-obby) พิมพ์ทีละบรรทัด แทน `ชื่อบัญชี` ด้วย Username ของเรา:'),
    ('code', 'git remote rename origin upstream\ngit remote add origin https://github.com/ชื่อบัญชี/ram-jump-obby.git\ngit push -u origin main'),
    ('table', ['คำสั่ง', 'แปลว่า'], [
        ['git remote rename origin upstream', 'เปลี่ยนชื่อตู้ต้นฉบับเป็น upstream (เผื่อดึงอัปเดตทีหลัง)'],
        ['git remote add origin …', 'บอกว่าตู้ของเราอยู่ที่ไหน'],
        ['git push -u origin main', 'ส่งเกมขึ้นตู้ของเราครั้งแรก'],
    ]),
    ('p', 'รีเฟรชหน้า GitHub → เห็นไฟล์เกมครบ 🎉 ครั้งต่อไปพิมพ์แค่ `git push`'),
    ('p', 'เช็กว่าผูกถูกตู้: พิมพ์ `git remote -v` ต้องเห็น **origin** เป็นของเรา และ **upstream** เป็น jiraphat-ai'),

    ('h1', 'ขั้นที่ 9 · ทุกครั้งที่แก้เกม: เพลง 4 ท่า 🎵'),
    ('p', 'แก้ `starter.py` เสร็จ **และเกมยังเล่นได้** แล้วทำ 4 ท่านี้:'),
    ('img', 'song.png', 'เพลง 4 ท่า: ดู → ใส่ตะกร้า → เซฟ → ส่งขึ้น'),
    ('code', 'git status\ngit add .\ngit commit -m "เพิ่มด้วงตัวที่ 4"\ngit push'),
    ('bullets', [
        '**โน้ตที่ดีบอกว่าทำอะไร** เช่น `เพิ่มด้วงตัวที่ 4` ไม่ใช่ `แก้` หรือ `asdf`',
        'ทำงานหลายเครื่อง: `git pull` **ก่อนเริ่ม** · `git push` **ก่อนเลิก**',
        'แก้พังจนเล่นไม่ได้ และยังไม่ได้ commit: `git restore starter.py` กลับเป็นเซฟล่าสุด',
        'ตรวจงาน: `python check_work.py` (ต้องอยู่ในห้อง .venv)',
    ]),

    ('h1', '🆘 ถ้ามีปัญหา'),
    ('table', ['ที่เห็น', 'ทำแบบนี้'], [
        ['command not found: python3.12', 'ยังไม่ได้ติดตั้ง Python 3.12 → ขั้นที่ 2 แล้วเปิด Terminal ใหม่'],
        ['command not found: git', 'ทำขั้นที่ 3 แล้วรอให้ติดตั้งเสร็จ'],
        ['No module named pygame', 'ยังไม่ได้เข้าห้อง → `source .venv/bin/activate` (ต้องเห็น (.venv))'],
        ['ไม่มี (.venv) หน้าบรรทัด', 'พิมพ์ `source .venv/bin/activate` ใหม่ทุกครั้งที่เปิด Terminal ใหม่'],
        ['pip install ไม่ผ่าน / SSL error', 'เช็กเน็ต แล้วดับเบิลคลิก Install Certificates.command (ขั้นที่ 2)'],
        ['fatal: not a git repository', 'ยังไม่ได้อยู่ในโฟลเดอร์เกม → `cd ~/Projects/Ram-jump-obby`'],
        ['Author identity unknown', 'ทำขั้นที่ 8.2'],
        ['ถาม Password', 'อย่าพิมพ์รหัส กด Control + C แล้วทำขั้นที่ 4'],
        ['Repository not found', 'ลิงก์ผิด หรือล็อกอินคนละบัญชี → `git remote -v` เช็กลิงก์'],
        ['remote origin already exists', 'ข้ามบรรทัด rename ไปแล้ว → `git remote set-url origin ลิงก์ของเรา`'],
        ['rejected … fetch first', 'ลืม pull → `git pull` แล้ว `git push` ใหม่'],
        ['ลืม -m แล้วจอแปลก ๆ', 'กด Esc พิมพ์ `:q!` แล้ว Enter แล้วสั่งใหม่พร้อม -m'],
        ['เกมขึ้นกล่องแดงแทนรูป', 'โฟลเดอร์ images หาย → clone ใหม่ หรือ `git restore images`'],
        ['เกมแพ้ทันทีตอนเริ่ม', 'เช็กว่า TIME_LIMIT ไม่ใช่ 0 ใน starter.py'],
        ['RamJumpObby “can’t be opened”', 'ทำทางลัดข้อ 6: Privacy & Security → Open Anyway'],
        ['RamJumpObby “is damaged”', 'ลบแล้วดาวน์โหลดใหม่ ถ้ายังไม่หาย ใช้ขั้นที่ 1–7 แทน'],
    ]),
    ('p', 'ยังไม่หาย: ถ่ายรูปหน้าจอ (**⌘ + Shift + 4** แล้วลากคลุม) **ทั้งข้อความ error** ส่งให้พี่ 📸'),
    ('h2', '🔒 กติกาความปลอดภัย'),
    ('bullets', [
        'repository ของตัวเองตั้งเป็น **Private** อย่าเปลี่ยนเป็น Public (มีไฟล์ของคอร์ส Spark)',
        'ไม่ใส่ชื่อจริง ที่อยู่ โรงเรียน หรือรูปตัวเองในโปรเจกต์',
        'น้องไม่ต้องรู้รหัสผ่าน GitHub ผู้ใหญ่ล็อกอินให้ครั้งเดียว เครื่องจะจำไว้',
        'ห้ามส่ง `.venv` ขึ้น GitHub (`.gitignore` กันไว้ให้แล้ว)',
    ]),
]
