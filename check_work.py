"""Learner feedback for lesson 07 TODOs 1–3; no solution code. Run: python check_work.py"""
import os
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
import starter as work


def move_check():
    beetle = [400, 518, 100, 250, 700]
    work.patrol(beetle, 0.5)
    assert beetle[0] == 450, 'x=400, speed=100, dt=0.5: x should become 450 / x ควรเป็น 450'
    beetle = [400, 518, -100, 250, 700]
    work.patrol(beetle, 0.5)
    assert beetle[0] == 350, 'A negative speed moves left: x should become 350 / ความเร็วติดลบไปทางซ้าย x ควรเป็น 350'


def turn_check():
    beetle = [690, 518, 100, 250, 700]
    work.patrol(beetle, 0.2)
    assert beetle[0] == 700, 'Past the right edge, x should stop exactly on it (700) / เลยขอบขวา x ต้องหยุดที่ 700'
    assert beetle[2] == -100, 'At the right edge the speed should become -100 / ที่ขอบขวาความเร็วต้องเป็น -100'
    beetle = [255, 518, -100, 250, 700]
    work.patrol(beetle, 0.2)
    assert (beetle[0], beetle[2]) == (250, 100), 'At the left edge: x=250 and speed=100 / ที่ขอบซ้าย x=250 และความเร็ว 100'


def stomp_check():
    work.reset()
    first = work.beetles[0]
    work.x, work.y, work.vy, work.on_ground = first[0], 490, 300, False
    work.update(0.05)
    assert first not in work.beetles, 'Falling onto a beetle should remove it / ตกลงบนด้วงต้องลบด้วงออก'
    assert work.score == 20 and work.vy == work.STOMP_BOUNCE, 'A stomp scores 20 and bounces / เหยียบได้ 20 คะแนนและเด้งขึ้น'
    assert work.state == 'play', 'A stomp should not lose / การเหยียบต้องไม่แพ้'
    work.reset()
    first = work.beetles[0]
    work.x = first[0] - 30
    work.update(0.01)
    assert work.state == 'lose', 'Walking into a beetle should lose / เดินชนด้วงต้องแพ้'
    work.reset()
    first = work.beetles[0]
    work.x, work.y, work.vy, work.on_ground = first[0] - 30, 525, 100, False
    work.update(0.01)
    assert work.state == 'lose', 'Falling into its side (feet below its middle) is not a stomp / ตกชนด้านข้าง (เท้าต่ำกว่ากลางตัว) ไม่ใช่การเหยียบ'


if __name__ == '__main__':
    for label, check in [('TODO 1 Move / เดิน', move_check), ('TODO 2 Turn / กลับตัว', turn_check),
                         ('TODO 3 Stomp or lose / เหยียบหรือแพ้', stomp_check)]:
        try:
            check()
        except AssertionError as error:
            print('NEXT / ฝึกต่อ:', label, '-', error)
        except Exception as error:  # a crash in learner code is feedback too
            print('NEXT / ฝึกต่อ:', label, '-', type(error).__name__ + ':', error)
        else:
            print('PASS / ผ่าน:', label)
    print('Then play: collect all 5 gems, stomp beetles from above, and reach the flag.')
    print('จากนั้นลองเล่น: เก็บอัญมณีครบ 5 เม็ด เหยียบด้วงจากด้านบน แล้วไปที่ธง')
