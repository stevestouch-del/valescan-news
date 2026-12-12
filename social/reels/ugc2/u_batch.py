# u5-u9 (16-20 Dec 16:00). Clips from Steve's Downloads (hfu*.mp4), downloaded 11 Dec 19:2x.
import sys; sys.path.insert(0, '/tmp/nb')
import ugc
ugc.D = sys.argv[1] if len(sys.argv) > 1 else ugc.D
BAG = dict(pills_head='Tags get slipped into bags and coats.', pills_sub='Check:', pills=['Bag lining', 'Coat pockets', 'Zip pockets', 'Under the base'], check='bt', kind='tracker')
CAR = dict(pills_head='A tracker can be the size of a coin.', pills_sub='Check:', pills=['Wheel arches', 'Bumpers', 'Under the seats', 'Boot lining'], check='bt', kind='tracker')
CARM = dict(pills_head='Magnetic trackers stick under the car.', pills_sub='Torch on. Check:', pills=['Wheel arches', 'Bumpers', 'Tow bar', 'Sills'], check='mag', kind='tracker')
ROOM = dict(pills_head='Cameras hide in things that look normal.', pills_sub='Before you sleep, check:', pills=['Smoke alarms', 'Clocks', 'Chargers', 'Anything facing the bed'], check='wifi', kind='camera')
V = {
 'u5': ([('hfu5b', 0, 8)], [('Christmas drinks. Then my phone said:', 0.2, 3.4, 'w'), ('"AirTag found moving with you."', 3.6, 8.0, 'w')], dict(BAG, q='Would you know what to do?', end='xmas')),
 'u6': ([('hfu6a2', 0, 5.5), ('hfu6b', 0.5, 7.5)], [('Driving home for Christmas.', 0.2, 2.6, 'w'), ('Same headlights. 40 miles.', 2.8, 5.5, 'w'), ('Pulled into the services.', 5.6, 8.6, 'w'), ('Torch in every wheel arch.', 8.8, 12.5, 'w')], dict(CARM, q='Would you have checked?', end='xmas')),
 'u7': ([('hfu7a', 2.3, 8), ('hfu7b', 2.3, 8)], [('New Year Airbnb. Lights off.', 0.2, 2.8, 'w'), ('Why is the smoke alarm right above the bed?', 3.0, 5.7, 'w'), ('Torch on. Looking for a lens.', 5.8, 11.4, 'w')], dict(ROOM, q='Do you check where you sleep?', end='xmas')),
 'u8': ([('hfu8a', 0, 7.5), ('hfu8b', 0.5, 7.5)], [('Leaving the gym. My ex texts:', 0.2, 3.4, 'w'), ('"Good session?"', 3.5, 7.5, 'w'), ('I never told him I was here.', 7.6, 10.5, 'w'), ('Torch behind every wheel.', 10.6, 14.5, 'w')], dict(CAR, q='What would you do?', end='xmas')),
 'u9': ([('hfu9a', 0, 4.0), ('hfu9a', 5.6, 8), ('hfu9b', 0, 7)], [('Bought a used car for Christmas.', 0.2, 3.0, 'w'), ('Then: "Unknown tag found moving with you."', 3.2, 6.4, 'w'), ('So I checked underneath.', 6.5, 13.4, 'w')], dict(CAR, q='Do you check a used car?', end='xmas')),
}
for k in sys.argv[2:]:
    segs, caps, t = V[k]
    ugc.make(k, segs, caps, **t)
