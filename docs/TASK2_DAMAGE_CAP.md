# Damage cap: boundary test (deterministic)

Formula for the strike (melee) only: `final = min(dmg × mult, max(dmg, 0.4 × maxHP)) × armor`, where `mult = min(1.5, max(1, cycle / 0.62))` and armor = max(0.25, 1 − armor bonuses), which is 1 here.

**The cap applies only to the compensation part.** It never reduces the original hit below `dmg`. So on "impossible", bossC/bossT/bossZ/bossG reach their original value (49.4 / 53.2 before armor), which already exceeded 44.8 before task 2. This is deliberate, so as not to silently change existing damage.

Unchanged paths with no cap or multiplier: charge and dive contact (dmg), projectiles (`b.d`: venom (6 + 1.2 × wave) × 1.4 for the big ones), the explosion (18 × difficulty), heat (4 per tick, outside invulnerability), cactus (7).

Test: tests/cap_boundary.py. It sets block=0, places the enemy at the edge of contact, puts it in the strike state, runs one frame and measures the HP drop.

- scorp difficulty 0: dmg=4.96, mult=1, cap=44.800000000000004, expected=4.7616, measured=4.761600000000001, match
- scorp difficulty 1: dmg=6.944, mult=1, cap=44.800000000000004, expected=6.666239999999999, measured=6.666240000000002, match
- scorp difficulty 2: dmg=9.424, mult=1, cap=44.800000000000004, expected=9.047039999999999, measured=9.047039999999996, match
- zomb difficulty 0: dmg=5.58, mult=1.3709677419354838, cap=44.800000000000004, expected=7.343999999999999, measured=7.343999999999994, match
- zomb difficulty 1: dmg=7.811999999999999, mult=1.3709677419354838, cap=44.800000000000004, expected=10.2816, measured=10.281599999999997, match
- zomb difficulty 2: dmg=10.602, mult=1.3709677419354838, cap=44.800000000000004, expected=13.9536, measured=13.953599999999994, match
- cobra difficulty 0: dmg=3.7199999999999998, mult=1.403225806451613, cap=44.800000000000004, expected=5.0112, measured=5.011200000000002, match
- cobra difficulty 1: dmg=5.207999999999999, mult=1.403225806451613, cap=44.800000000000004, expected=7.01568, measured=7.015680000000003, match
- cobra difficulty 2: dmg=7.068, mult=1.403225806451613, cap=44.800000000000004, expected=9.521279999999999, measured=9.521280000000004, match
- rbB difficulty 0: dmg=4.96, mult=1.129032258064516, cap=44.800000000000004, expected=5.3759999999999994, measured=5.376000000000005, match
- rbB difficulty 1: dmg=6.944, mult=1.129032258064516, cap=44.800000000000004, expected=7.526399999999999, measured=7.526399999999995, match
- rbB difficulty 2: dmg=9.424, mult=1.129032258064516, cap=44.800000000000004, expected=10.214399999999998, measured=10.214399999999998, match
- ghost difficulty 0: dmg=4.96, mult=1.129032258064516, cap=44.800000000000004, expected=5.3759999999999994, measured=5.376000000000005, match
- ghost difficulty 1: dmg=6.944, mult=1.129032258064516, cap=44.800000000000004, expected=7.526399999999999, measured=7.526399999999995, match
- ghost difficulty 2: dmg=9.424, mult=1.129032258064516, cap=44.800000000000004, expected=10.214399999999998, measured=10.214399999999998, match
- shell difficulty 0: dmg=6.2, mult=1.5, cap=44.800000000000004, expected=8.928, measured=8.927999999999997, match
- shell difficulty 1: dmg=8.68, mult=1.5, cap=44.800000000000004, expected=12.499199999999998, measured=12.499200000000002, match
- shell difficulty 2: dmg=11.78, mult=1.5, cap=44.800000000000004, expected=16.963199999999997, measured=16.9632, match
- kcrab difficulty 0: dmg=16, mult=1.5, cap=44.800000000000004, expected=23.04, measured=23.039999999999992, match
- kcrab difficulty 1: dmg=22.4, mult=1.5, cap=44.800000000000004, expected=32.25599999999999, measured=32.256, match
- kcrab difficulty 2: dmg=30.4, mult=1.5, cap=44.800000000000004, expected=43.008, measured=43.00800000000001, match
- tank difficulty 0: dmg=8.68, mult=1.5, cap=44.800000000000004, expected=12.499199999999998, measured=12.499200000000002, match
- tank difficulty 1: dmg=12.152, mult=1.5, cap=44.800000000000004, expected=17.498879999999996, measured=17.49888, match
- tank difficulty 2: dmg=16.491999999999997, mult=1.5, cap=44.800000000000004, expected=23.748479999999994, measured=23.74848, match
- gtank difficulty 0: dmg=18, mult=1.5, cap=44.800000000000004, expected=25.919999999999998, measured=25.92, match
- gtank difficulty 1: dmg=25.2, mult=1.5, cap=44.800000000000004, expected=36.288, measured=36.288, match
- gtank difficulty 2: dmg=34.199999999999996, mult=1.5, cap=44.800000000000004, expected=43.008, measured=43.00800000000001, match
- glizard difficulty 0: dmg=18, mult=1, cap=44.800000000000004, expected=17.28, measured=17.28, match
- glizard difficulty 1: dmg=25.2, mult=1, cap=44.800000000000004, expected=24.192, measured=24.192000000000007, match
- glizard difficulty 2: dmg=34.199999999999996, mult=1, cap=44.800000000000004, expected=32.831999999999994, measured=32.831999999999994, match
- gzomb difficulty 0: dmg=16, mult=1.3709677419354838, cap=44.800000000000004, expected=21.05806451612903, measured=21.058064516129036, match
- gzomb difficulty 1: dmg=22.4, mult=1.3709677419354838, cap=44.800000000000004, expected=29.481290322580637, measured=29.481290322580634, match
- gzomb difficulty 2: dmg=30.4, mult=1.3709677419354838, cap=44.800000000000004, expected=40.01032258064515, measured=40.01032258064515, match
- boss difficulty 0: dmg=24, mult=1, cap=44.800000000000004, expected=23.04, measured=23.039999999999992, match
- boss difficulty 1: dmg=33.599999999999994, mult=1, cap=44.800000000000004, expected=32.25599999999999, measured=32.256, match
- boss difficulty 2: dmg=45.599999999999994, mult=1, cap=44.800000000000004, expected=43.775999999999996, measured=43.775999999999996, match
- bossC difficulty 0: dmg=26, mult=1.5, cap=44.800000000000004, expected=37.44, measured=37.44, match
- bossC difficulty 1: dmg=36.4, mult=1.5, cap=44.800000000000004, expected=43.008, measured=43.00800000000001, match
- bossC difficulty 2: dmg=49.4, mult=1.5, cap=44.800000000000004, expected=47.424, measured=47.42400000000001, match
- bossT difficulty 0: dmg=28, mult=1.5, cap=44.800000000000004, expected=40.32, measured=40.31999999999999, match
- bossT difficulty 1: dmg=39.199999999999996, mult=1.5, cap=44.800000000000004, expected=43.008, measured=43.00800000000001, match
- bossT difficulty 2: dmg=53.199999999999996, mult=1.5, cap=44.800000000000004, expected=51.071999999999996, measured=51.071999999999996, match
- bossZ difficulty 0: dmg=26, mult=1.3709677419354838, cap=44.800000000000004, expected=34.21935483870967, measured=34.21935483870968, match
- bossZ difficulty 1: dmg=36.4, mult=1.3709677419354838, cap=44.800000000000004, expected=43.008, measured=43.00800000000001, match
- bossZ difficulty 2: dmg=49.4, mult=1.3709677419354838, cap=44.800000000000004, expected=47.424, measured=47.42400000000001, match
- bossG difficulty 0: dmg=28, mult=1.129032258064516, cap=44.800000000000004, expected=30.34838709677419, measured=30.34838709677419, match
- bossG difficulty 1: dmg=39.199999999999996, mult=1.129032258064516, cap=44.800000000000004, expected=42.48774193548386, measured=42.487741935483854, match
- bossG difficulty 2: dmg=53.199999999999996, mult=1.129032258064516, cap=44.800000000000004, expected=51.071999999999996, measured=51.071999999999996, match
