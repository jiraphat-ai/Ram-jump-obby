"""Learner feedback for lesson 06 TODOs 1–3; no solution code. Run: python check_work.py"""
import os
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
import starter as work


def platforms_check():
    work.reset()
    assert len(work.platforms) == 6, 'Keep all 6 platforms in the list / เก็บแท่นทั้ง 6 ไว้ในลิสต์'
    for left, top, width in work.platforms:
        work.reset()
        work.x, work.y, work.vy, work.on_ground = left + width / 2, top - 30, 0, False
        for _ in range(10):
            work.update(0.05)
        assert work.y == top, f'The fox should stand on the platform with top {top} / จิ้งจอกควรยืนบนแท่นที่ขอบบน {top}'


def gems_check():
    work.reset()
    total = len(work.gems)
    work.x, work.y = 340, 170                 # between the two gems on the top-left platform
    work.update(0.01)
    assert len(work.gems) == total - 2, 'Touching two gems at once should collect both / แตะสองเม็ดพร้อมกันต้องเก็บทั้งสอง'
    assert work.score == 20, 'Each gem adds 10 to score / แต่ละเม็ดเพิ่มคะแนน 10'


def countdown_check():
    work.reset()
    work.update(0.5)
    assert abs(work.time_left - (work.TIME_LIMIT - 0.5)) < 0.001, 'Each update should subtract dt from time_left / ทุกอัปเดตต้องลบ dt ออกจาก time_left'
    work.time_left = 0.02
    work.update(0.05)
    assert work.time_left == 0, 'time_left should stop at 0, not go negative / time_left ต้องหยุดที่ 0 ไม่ติดลบ'
    assert work.state == 'lose', 'At 0 the state should be lose / เมื่อถึง 0 state ต้องเป็น lose'


if __name__ == '__main__':
    for label, check in [('TODO 1 Platforms / แท่น', platforms_check), ('TODO 2 Gems / อัญมณี', gems_check),
                         ('TODO 3 Countdown / นับถอยหลัง', countdown_check)]:
        try:
            check()
        except AssertionError as error:
            print('NEXT / ฝึกต่อ:', label, '-', error)
        except Exception as error:  # a crash in learner code is feedback too
            print('NEXT / ฝึกต่อ:', label, '-', type(error).__name__ + ':', error)
        else:
            print('PASS / ผ่าน:', label)
    print('Then play: collect all 8 gems (the bounce pad is the quick way to the sky gem) and reach the flag before time runs out.')
    print('จากนั้นลองเล่น: เก็บอัญมณีครบ 8 เม็ด (แท่นเด้งเป็นทางลัดไปอัญมณีบนฟ้า) แล้วไปที่ธงก่อนหมดเวลา')
