# k01-k28 (12:30/18:30 IG/TT/FB/YT) and m01-m14 (20:30 TT/YT), 18-31 Jan 2027. Rendered with render_d.py
import textwrap
HDR = "from dcommon import *\n"
LISTH = '''
def ITEM(i, n, spot, note, hl):
    return dict(d=3.2, count=(i, n), items=[WD(spot, 0.1, 104, hl=hl), G(50), L(note, 1.2, 56, 'SemiBold', 'grey')])
def SG(n, sign, note, d=3.4, k='SIGN'):
    return dict(d=d, items=[KICK(f'{k} {n}'), G(30), L(sign, 0.2, 84, 'Black'), G(50), L(note, 1.1, 56, 'SemiBold', 'grey')])
'''
def lst(src, title, thl, save, items, mid, ph, found, q, end):
    n = len(items)
    s = HDR + LISTH + f"SOURCE = {src!r}\nSCENES = [\n"
    s += f" dict(d=3.4, items=[WD({title!r}, 0.1, 100, hl={thl!r}), G(50), L({save!r}, 1.6, 62, 'Bold', 'g')]),\n"
    for i, (spot, note, hl) in enumerate(items, 1):
        s += f" ITEM({i}, {n}, {spot!r}, {note!r}, {hl!r}),\n"
    s += f" dict(d=3.0, items=[WD({mid[0]!r}, 0, 96, hl={mid[1]!r}), G(40), L({mid[2]!r}, 0.9, 56, 'SemiBold', 'grey')]),\n"
    s += f" phone{ph!r},\n {found}(),\n"
    s += f" dict(d=2.6, items=[L({q[0]!r}, 0, 84, 'Black', 'g'), G(40), L({q[1]!r}, 0.7, 64, 'Bold')]),\n DL2, {end}]\n"
    return s
def raw(src, body): return HDR + LISTH + f"SOURCE = {src!r}\n" + textwrap.dedent(body)

W = ("ValeScan's Wi-Fi check", 'It flags camera-like devices (Android)', 'wifi')
B = ("ValeScan's Bluetooth scan", 'It spots unknown tags, like AirTags', 'bt')
M = ("ValeScan's magnetic check", 'Sweep slowly. Watch for a jump.', 'mag')
CAM = 'Hiding spots from real cases on valescan.app/news. Guided checks have limits.'
TRK = CAM
APP = 'Real ValeScan app screens, example data. Guided checks have limits.'
S = {}

# ---- real cases (new articles 10-11 Dec)
S['k01'] = raw('Real case. Source: Press and Journal. Guided checks have limits.', '''
SCENES = [
 dict(d=3.4, items=[WD('Every time she got in her car, her ex phoned.', 0.1, 92, hl=['phoned.']), G(50), L('"Where are you going?"', 1.8, 70, 'Bold', 'g')]),
 dict(d=4.4, items=[KICK('ABERDEENSHIRE'), G(30), L('A friend checked under her car at work.', 0.2, 80), G(60), L('A small black box. A tracker.', 1.6, 70, 'Bold', 'g')]),
 dict(d=4.2, items=[L('It had been there about a week.', 0.1, 78), G(40), L('He had also logged into her Facebook.', 0.9, 66, c='g'), G(50), L('He admitted stalking.', 2.0, 58, 'SemiBold', 'grey')]),
 dict(d=4.6, items=[L('Always knows where you are?', 0, 76), G(40), L('Check under the car:', 0.5, 54, 'SemiBold', 'grey'), G(60), P(['Bumpers', 'Wheel arches', 'Sills', 'Number plate'], 1.0)]),
 PH("ValeScan's magnetic check", 'A jump means look closer.', 'mag', 5.0),
 found_tracker(),
 dict(d=2.6, items=[L('Would you have checked?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k02'] = raw('Real case. Sources: The Telegraph via Yahoo News. Guided checks have limits.', '''
SCENES = [
 dict(d=3.4, items=[WD('He was fitting a spotlight to his van.', 0.1, 92, hl=['van.']), G(50), L('Then he saw a strange green wire.', 1.8, 66, 'Bold', 'g')]),
 dict(d=4.4, items=[KICK('HAMPSHIRE'), G(30), L('Wound round the front grille:', 0.2, 80), G(40), L('an AirTag.', 1.2, 100, 'Black', 'g')]),
 dict(d=4.4, items=[L('It had been there almost two months.', 0.1, 76), G(40), L('His estranged wife kept turning up at his jobs.', 0.9, 64, c='g'), G(50), L('She admitted stalking.', 2.1, 58, 'SemiBold', 'grey')]),
 dict(d=3.4, items=[L("It doesn't only happen to women.", 0.1, 84), G(40), L('And shared ownership is no excuse.', 1.0, 64, 'Bold', 'g')]),
 dict(d=4.6, items=[L('Van parked outside jobs all day?', 0, 72), G(40), L('Check:', 0.5, 54, 'SemiBold', 'grey'), G(60), P(['Front grille', 'Bumpers', 'Wheel arches', 'Load area'], 1.0)]),
 PH("ValeScan's Bluetooth scan", 'It spots unknown tags, like AirTags', 'bt', 5.2),
 found_tracker(),
 dict(d=2.6, items=[L('Tag a tradesperson 👇'.replace(' 👇',''), 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k03'] = raw('Real case. Source: The Irish Times. Guided checks have limits.', '''
SCENES = [
 dict(d=3.4, items=[WD('A tracker on her car.', 0.1, 100, hl=['car.']), G(50), L('Then she searched her home.', 1.4, 70, 'Bold', 'g')]),
 dict(d=4.4, items=[KICK('BALLYMENA · CO ANTRIM'), G(30), L('Cable-tied behind a rear wheel.', 0.2, 80), G(50), L('Her ex had put it there.', 1.4, 66, 'Bold', 'g')]),
 dict(d=4.6, items=[L('On top of the kitchen cupboards:', 0.1, 74), G(30), L('a camera, its light taped over.', 0.8, 76, c='g'), G(40), L('Behind the TV: a plug she did not know.', 1.8, 58, 'SemiBold', 'grey')]),
 dict(d=3.4, items=[L('He admitted stalking.', 0.1, 84), G(40), L('Five-year restraining order.', 0.9, 64, 'Bold', 'g')]),
 dict(d=4.6, items=[L('After a break-up, check:', 0, 76), G(60), P(['Tops of cupboards', 'Behind the TV', 'Your Wi-Fi devices', 'Behind the wheels'], 0.7)]),
 PH("ValeScan's Wi-Fi check", 'It flags camera-like devices (Android)', 'wifi', 5.0),
 found_camera(),
 dict(d=2.6, items=[L('Send this to someone who needs it.', 0, 80, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k04'] = lst('From a real case on valescan.app/news. Guided checks have limits.', 'Just split up? Check these 4 at home', ['4','home'], 'Save this. Just in case.',
 [('Tops of cupboards','A camera was found there, light taped over.',['cupboards']),
  ('Behind the TV','A plug she did not recognise.',['TV']),
  ('Your Wi-Fi devices','Only ones you set up yourself.',['Wi-Fi']),
  ('Your passwords','Change them. Turn on 2-step.',['passwords'])],
 ('Then scan.',['scan.'],'Know what is in your home.'), W, 'found_camera', ('Save this. Just in case.','Who needs to see this?'), 'TRIAL')
S['k05'] = raw('From valescan.app/news: Do bug detector apps work? Guided checks have limits.', '''
SCENES = [
 dict(d=3.2, items=[WD("3 things no phone app can find.", 0.1, 100, hl=['no']), G(50), L('Including ours.', 1.6, 70, 'Bold', 'g')]),
 SG(1, 'GPS trackers on mobile data only.', 'No Bluetooth, no Wi-Fi to see.', k="CAN'T FIND"),
 SG(2, 'Cameras that record to a memory card.', 'They never join the Wi-Fi.', k="CAN'T FIND"),
 SG(3, 'Anything switched off.', 'No signal. Nothing to detect.', k="CAN'T FIND"),
 dict(d=3.6, items=[L('So do the hands-on check too.', 0, 80), G(40), L('ValeScan walks you through it, spot by spot.', 0.8, 62, 'Bold', 'g')]),
 PH('Guided checks', 'Plus Bluetooth, Wi-Fi and magnetic scans.', 'veh_search', 5.0),
 dict(d=2.6, items=[L('Did you know this?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k06'] = raw('From valescan.app/news: GPS tracker vs AirTag. Guided checks have limits.', '''
SCENES = [
 dict(d=3.2, items=[WD('AirTag or GPS tracker?', 0.1, 104, hl=['AirTag','GPS']), G(50), L('Your phone can only find one of them.', 1.5, 64, 'Bold', 'g')]),
 dict(d=4.2, items=[KICK('AIRTAG'), G(30), L('Coin-sized. Uses Bluetooth.', 0.2, 84), G(50), L('A Bluetooth scan can pick it up.', 1.1, 62, 'Bold', 'g')]),
 dict(d=4.2, items=[KICK('GPS TRACKER'), G(30), L('A small box, often magnetic.', 0.2, 84), G(50), L('Many use mobile data. No app can see that.', 1.1, 58, 'Bold', 'g')]),
 dict(d=3.6, items=[L('So you need both:', 0, 84), G(50), P(['A Bluetooth scan', 'A physical look'], 0.6)]),
 PH("ValeScan's Bluetooth scan", 'It spots unknown tags, like AirTags', 'bt', 4.8),
 PH('And the guided search', 'Wheel arches. Bumpers. Underneath.', 'veh_search', 4.6),
 found_tracker(),
 dict(d=2.6, items=[L('Did you know the difference?', 0, 80, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k07'] = lst(TRK, 'First date tonight? 30-second bag check', ['30-second','bag'], 'Save this for date night.',
 [('The lining','Tags get slipped inside.',['lining']),
  ('The pocket you never use','Zipped, forgotten.',['pocket']),
  ('Your coat','Brighton: an AirTag in a coat lining.',['coat'])],
 ('Then scan.',['scan.'],'Unknown tags show up.'), B, 'found_tracker', ('Save this for date night.','Would you check?'), 'TRIAL')
S['k08'] = lst(CAM, 'Uni halls or a house share? Check your room', ['room'], 'Save this, students.',
 [('The smoke alarm','Is it facing the bed?',['smoke']),
  ('Plugs and chargers','Ones you did not bring.',['Plugs']),
  ('Shelves and boxes','Anything pointed at you.',['Shelves']),
  ('The shared bathroom','Air fresheners. Hooks.',['bathroom'])],
 ('Then scan.',['scan.'],'Takes two minutes.'), W, 'found_camera', ('Save this, students.','Who needs to see this?'), 'TRIAL')
S['k09'] = lst(CAM, 'Booking half-term? Save this for check-in', ['half-term'], 'Save it now. Use it on arrival.',
 [('Lights off, torch on','Lenses glint back.',['torch']),
  ('What faces the beds','Clocks. Smoke alarms. TVs.',['beds']),
  ('Plugs and USB chargers','Already plugged in?',['USB']),
  ('The bathroom','Air fresheners. Shelves.',['bathroom'])],
 ('Then scan.',['scan.'],'Then let the kids loose.'), W, 'found_camera', ('Save it now.','Where are you going?'), 'TRIP2')
S['k10'] = raw(CAM, '''
SCENES = [
 dict(d=3.2, items=[WD('Which one could hide a camera?', 0.1, 100, hl=['camera?']), G(50), L('Guess before the answer.', 1.6, 62, 'Bold', 'g')]),
 dict(d=3.6, items=[L('A. A USB plug', 0.1, 92), G(30), L('B. A smoke alarm', 0.6, 92), G(30), L('C. An air freshener', 1.1, 92), G(30), L('D. A black cube', 1.6, 92)]),
 dict(d=3.4, items=[WD('All four.', 0, 130, hl=['four.']), G(50), L('Every one is from a real case.', 1.0, 62, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Northampton. Glasgow.', 0, 80), G(30), L('Norfolk. Belfast.', 0.4, 80), G(50), L('They look like nothing.', 1.2, 66, 'Bold', 'g')]),
 PH("ValeScan's Wi-Fi check", 'It flags camera-like devices (Android)', 'wifi', 5.0),
 found_camera(),
 dict(d=2.6, items=[L('What did you guess?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k11'] = raw('Lesson from a real case on valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.4, items=[WD('Someone was seen under his car.', 0.1, 96, hl=['under']), G(50), L('Two days later, his home was burgled.', 1.6, 64, 'Bold', 'g')]),
 dict(d=4.4, items=[KICK('WEST YORKSHIRE'), G(30), L('A tracker on the rear axle.', 0.2, 84), G(50), L('The gang knew when homes were empty.', 1.2, 62, 'Bold', 'g')]),
 dict(d=3.6, items=[L('He had looked. Found nothing.', 0.1, 80), G(40), L('A police officer found it.', 0.9, 72, c='g')]),
 dict(d=4.6, items=[L('Seen someone by your car?', 0, 76), G(40), L('Torch on. Look properly:', 0.5, 54, 'SemiBold', 'grey'), G(60), P(['Rear axle', 'Wheel arches', 'Bumpers', 'Tow bar'], 1.0)]),
 PH("ValeScan's magnetic check", 'A jump means look closer.', 'mag', 5.0),
 found_tracker(),
 dict(d=2.6, items=[L('Would you have looked twice?', 0, 80, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k12'] = lst(TRK, 'Used car? 4 spots most people miss', ['4','miss'], 'Save this before you buy.',
 [('The OBD port','Under the dashboard. Plug-in trackers fit here.',['OBD']),
  ('Behind the number plate','Flat tags slide in.',['number','plate']),
  ('Under the sills','Magnets stick to the steel.',['sills']),
  ('The boot lining','Lift the floor too.',['boot'])],
 ('Then scan.',['scan.'],'Old trackers get left on.'), M, 'found_tracker', ('Save this before you buy.','Bought used recently?'), 'TRIAL')
S['k13'] = raw(APP, '''
SCENES = [
 dict(d=3.2, items=[WD('3 tags that can track you.', 0.1, 100, hl=['track']), G(50), L('Most people only know one.', 1.5, 64, 'Bold', 'g')]),
 dict(d=2.6, count=(1, 3), items=[WD('AirTag', 0.1, 120, hl=['AirTag']), G(50), L("Apple's tag. Coin-sized.", 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=2.6, count=(2, 3), items=[WD('Galaxy SmartTag', 0.1, 110, hl=['SmartTag']), G(50), L("Samsung's version.", 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=2.6, count=(3, 3), items=[WD('Tile', 0.1, 120, hl=['Tile']), G(50), L('Small, flat, fits in a wallet.', 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=3.2, items=[L('All three use Bluetooth.', 0, 84), G(40), L('So a scan can spot them.', 0.8, 70, 'Bold', 'g')]),
 PH("ValeScan's Bluetooth scan", 'It spots unknown tags nearby', 'bt', 5.0),
 found_tracker(),
 dict(d=2.6, items=[L('Which one did you know?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k14'] = raw('From real cases on valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.2, items=[WD('Not every tracker is a device.', 0.1, 100, hl=['device.']), G(50), L('Check these too.', 1.5, 66, 'Bold', 'g')]),
 SG(1, 'Shared location.', 'On your phone, and in old family apps.', k='CHECK'),
 SG(2, 'Your car\\'s app.', 'Who else still has access?', k='CHECK'),
 SG(3, 'Logged-in devices.', 'Email, Facebook, your router.', k='CHECK'),
 dict(d=3.6, items=[L('Aberdeenshire: he had logged into her Facebook.', 0, 70), G(40), L('And put a tracker under her car.', 0.9, 66, 'Bold', 'g')]),
 PH('Then the physical check', 'ValeScan shows you where to look.', 'veh_search', 4.8),
 found_tracker(),
 dict(d=2.6, items=[L('Save this. Share it.', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k15'] = lst(CAM, 'One night at an airport hotel? 60-second check', ['60-second'], 'Save this for the next early flight.',
 [('Torch across the room','Lenses glint.',['Torch']),
  ('Smoke alarm and clock','Facing the bed?',['Smoke','clock']),
  ('Chargers already plugged in','Not yours? Look closer.',['Chargers'])],
 ('Then scan.',['scan.'],'Then sleep.'), W, 'found_camera', ('Save this for the next flight.','Early flight this year?'), 'TRIP2')
S['k16'] = raw('Based on police advice in cases on valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.4, items=[WD('"AirTag found moving with you."', 0.1, 92, hl=['moving']), G(50), L('Do this, in this order.', 1.6, 66, 'Bold', 'g')]),
 dict(d=3.0, count=(1, 4), items=[WD('Play the sound', 0.1, 104, hl=['sound']), G(50), L('If your phone offers it.', 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=3.0, count=(2, 4), items=[WD('Check bag, coat, car', 0.1, 100, hl=['bag,','coat,','car']), G(50), L('Linings, pockets, wheel arches.', 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=3.0, count=(3, 4), items=[WD('Photograph it in place', 0.1, 100, hl=['Photograph']), G(50), L("Don't remove it. It's evidence.", 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=3.0, count=(4, 4), items=[WD('Call the police', 0.1, 104, hl=['police']), G(50), L('101. Or 999 if you are in danger.', 1.0, 56, 'SemiBold', 'grey')]),
 PH("Can't find it? Scan", 'ValeScan spots unknown tags nearby.', 'bt', 5.0),
 dict(d=2.6, items=[L('Save this. You might need it.', 0, 80, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k17'] = raw('Real cases from valescan.app/news. Guided checks have limits.', '''
def Q(spot, case, d=3.0):
    return dict(d=d, items=[L('Where was the tracker?', 0, 54, 'SemiBold', 'grey'), G(40), L(spot, 0.3, 100, 'Black', 'g'), G(40), L(case, 1.0, 56, 'SemiBold')])
SCENES = [
 dict(d=2.8, items=[L('Real trackers. Real hiding spots.', 0.1, 88), G(40), L('Would you have looked here?', 1.0, 66, 'Bold', 'g')]),
 Q('In the front grille', 'A work van. Hampshire.'),
 Q('On the rear axle', 'A takeaway owner. West Yorkshire.'),
 Q('Behind a rear wheel', 'Cable-tied. Co Antrim.'),
 Q('In the spare wheel well', 'Three AirTags. Iowa.'),
 dict(d=3.4, items=[L('Low down, out of sight.', 0, 80), G(40), L('Torch on. Then scan.', 1.0, 76, 'Bold', 'g')]),
 PH("ValeScan's magnetic check", 'A jump means look closer.', 'mag', 5.0),
 found_tracker(),
 dict(d=2.6, items=[L('Which one surprised you?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k18'] = lst(TRK, 'Your 2-minute weekly car check', ['2-minute','weekly'], 'Save this. Do it Sundays.',
 [('Walk round with a torch','Anything new or out of place?',['torch']),
  ('Wheel arches and bumpers','Feel behind them.',['Wheel','bumpers']),
  ('Under the seats','Front and back.',['seats']),
  ('The boot','Lift the floor.',['boot'])],
 ('Then scan.',['scan.'],'Two minutes. Every week.'), B, 'found_tracker', ('Save this. Do it Sundays.','Do you ever check?'), 'TRIAL')
S['k19'] = raw(APP, '''
SCENES = [
 dict(d=3.2, items=[WD('What does a magnetic check actually do?', 0.1, 96, hl=['magnetic']), G(50), L('20 seconds. Explained.', 1.6, 64, 'Bold', 'g')]),
 dict(d=4.0, items=[L('Your phone has a compass sensor.', 0.1, 80), G(40), L('Electronics and magnets disturb it.', 1.0, 68, 'Bold', 'g')]),
 dict(d=4.0, items=[L('Sweep slowly over a spot.', 0.1, 80), G(40), L('A sudden jump means: look closer.', 1.0, 68, 'Bold', 'g')]),
 PH("ValeScan's magnetic check", 'Normal vs elevated, side by side.', 'mag', 5.6),
 dict(d=3.4, items=[L('Metal car parts cause jumps too.', 0, 72), G(40), L('So it tells you where to look. Then you look.', 0.9, 62, 'Bold', 'g')]),
 found_tracker(),
 dict(d=2.6, items=[L('Had you heard of this?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k20'] = raw(APP, '''
SCENES = [
 dict(d=3.2, items=[WD('Can your phone find a hidden camera?', 0.1, 96, hl=['camera?']), G(50), L('On Android, often yes. Here is how.', 1.6, 62, 'Bold', 'g')]),
 dict(d=4.0, items=[L('Many hidden cameras join the Wi-Fi.', 0.1, 80), G(40), L('So the owner can watch live.', 1.0, 68, 'Bold', 'g')]),
 PH("ValeScan's Wi-Fi check", 'It lists what is on the network', 'wifi', 5.4),
 PH('And flags camera-like devices', 'Then you go and look.', 'devices_cam', 4.6),
 dict(d=3.4, items=[L('Memory-card cameras stay hidden.', 0, 72), G(40), L('So do a torch check too.', 0.9, 66, 'Bold', 'g')]),
 found_camera(),
 dict(d=2.6, items=[L('Android or iPhone? 👇'.replace(' 👇',''), 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k21'] = lst(TRK, 'Delivery drivers: check your van this week', ['van'], 'Save this, drivers.',
 [('The front grille','Hampshire: an AirTag wired on.',['grille']),
  ('Wheel arches','Behind the liners.',['Wheel']),
  ('The cab','Under seats. Door pockets.',['cab']),
  ('The load area','Behind the ply lining.',['load'])],
 ('Then scan.',['scan.'],'Parked all day? Check weekly.'), B, 'found_tracker', ('Save this, drivers.','Ever checked your van?'), 'TRIAL')
S['k22'] = raw('Signs drawn from real cases on valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.0, items=[WD('3 signs of a hidden camera at home', 0.1, 96, hl=['home']), G(50), L('Number 1 was in a real case.', 1.6, 62, 'Bold', 'g')]),
 SG(1, 'A light covered with tape.', 'Co Antrim: a camera on a cupboard.'),
 SG(2, 'A plug or adapter you do not recognise.', 'Especially behind the TV.'),
 SG(3, 'Something new facing the bed or sofa.', 'A clock. A frame. A speaker.'),
 PH("ValeScan's Wi-Fi check", 'It flags camera-like devices (Android)', 'wifi', 5.0),
 found_camera(),
 dict(d=2.6, items=[L('Share this with a friend.', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k23'] = lst(CAM, 'Booking summer? Add this to the packing list', ['summer?'], 'Save this for the holiday.',
 [('Torch','Lenses glint in the dark.',['Torch']),
  ('Two minutes at check-in','Before you unpack.',['Two','minutes']),
  ('A scan of the Wi-Fi','What else is connected?',['Wi-Fi']),
  ('A week pass','£2.99 for the trip. No subscription.',['week','pass'])],
 ('Then relax.',['relax.'],'You checked.'), W, 'found_camera', ('Save this for the holiday.','Where are you going?'), 'TRIP2')
S['k24'] = raw('Based on police advice in cases on valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.2, items=[WD('Found a tracker? Leave it there.', 0.1, 100, hl=['Leave']), G(50), L('Here is why.', 1.5, 66, 'Bold', 'g')]),
 SG(1, "It's evidence.", 'Prints, serial numbers, the account it is linked to.', k='REASON'),
 SG(2, 'Removing it tips them off.', 'They see it stop moving.', k='REASON'),
 SG(3, 'Police can trace it.', 'West Yorkshire: one tracker led to a whole gang.', k='REASON'),
 dict(d=3.6, items=[L('Photograph it.', 0, 84), G(30), L('Get somewhere safe.', 0.5, 84), G(30), L('Call 101. Or 999.', 1.0, 84, c='g')]),
 PH("Not sure? Scan first", 'ValeScan spots unknown tags nearby.', 'bt', 5.0),
 dict(d=2.6, items=[L('Did you know this?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k25'] = lst(CAM, 'Valentine\'s getaway? Check the room first', ['room'], 'Save this for the weekend.',
 [('Lights off, torch on','Lenses glint back.',['torch']),
  ('What faces the bed','Clocks. Smoke alarms. Frames.',['bed']),
  ('Plugs already in','Chargers you did not bring.',['Plugs']),
  ('The bathroom','Air fresheners. Shelves.',['bathroom'])],
 ('Then scan.',['scan.'],'Then enjoy it.'), W, 'found_camera', ('Save this for the weekend.','Going anywhere nice?'), 'TRIP2')
S['k26'] = lst(TRK, "Teen's first car? Show them this", ['first','car?'], 'Save this, parents.',
 [('Wheel arches','Torch. Look and feel.',['Wheel']),
  ('Bumpers','Front and rear.',['Bumpers']),
  ('Under the seats','And in the door pockets.',['seats']),
  ('Their bag','Linings and pockets too.',['bag'])],
 ('Then scan.',['scan.'],'Teach it once. They keep it.'), B, 'found_tracker', ('Save this, parents.','Who taught you to check?'), 'TRIAL')
S['k27'] = raw(APP, '''
SCENES = [
 dict(d=3.2, items=[WD("Your phone sees things you can't.", 0.1, 100, hl=["can't."]), G(50), L('Bluetooth. Wi-Fi. Magnetism.', 1.5, 64, 'Bold', 'g')]),
 dict(d=2.6, count=(1, 3), items=[WD('Bluetooth', 0.1, 120, hl=['Bluetooth']), G(50), L('Tags nearby. Even unnamed ones.', 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=2.6, count=(2, 3), items=[WD('Wi-Fi', 0.1, 120, hl=['Wi-Fi']), G(50), L('Camera-like devices. Android.', 1.0, 56, 'SemiBold', 'grey')]),
 dict(d=2.6, count=(3, 3), items=[WD('Magnetism', 0.1, 120, hl=['Magnetism']), G(50), L('Hidden electronics up close.', 1.0, 56, 'SemiBold', 'grey')]),
 PH('One check summary', 'Everything it found, in one place.', 'summary', 5.2),
 dict(d=2.6, items=[L('Which would you use first?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')
S['k28'] = raw('Real cases from valescan.app/news. Guided checks have limits.', '''
SCENES = [
 dict(d=3.2, items=[WD('January, in 3 real cases.', 0.1, 100, hl=['3']), G(50), L('All found by someone who looked.', 1.5, 64, 'Bold', 'g')]),
 SG(1, 'A friend looked under her car.', 'Aberdeenshire. A tracker.', k='CASE'),
 SG(2, 'He was fitting a spotlight.', 'Hampshire. An AirTag in the grille.', k='CASE'),
 SG(3, 'She checked her cupboards.', 'Co Antrim. A camera, light taped over.', k='CASE'),
 dict(d=3.4, items=[L('None of them were looking for it.', 0, 76), G(40), L('Imagine if they had.', 0.9, 72, 'Bold', 'g')]),
 PH('Check my vehicle', 'ValeScan shows you where to look.', 'veh_home', 5.0),
 dict(d=2.6, items=[L('When did you last check?', 0, 84, 'Black', 'g')]),
 DL2, TRIAL]
''')

# ---- m-series: 20:30 TikTok + YouTube app demos
def demo(hook, hl, scenes, q, end='TRIAL', found='found_tracker'):
    s = HDR + f"SOURCE = {APP!r}\nSCENES = [HOOK({hook!r}, {hl!r}, 3.2),\n"
    for sc in scenes: s += f" {sc},\n"
    s += f" {found}(), dict(d=2.6, items=[L({q!r}, 0, 84, 'Black', 'g')]), DL2, {end}]\n"
    return s
S['m01'] = demo('Check your car in 3 steps.', ['3','steps.'],
 ["PH('Check my vehicle', 'Pick the check you need.', 'veh_home', 5.0)",
  "PH('Follow the guided search', 'It shows each spot to look.', 'veh_search', 4.8)",
  "PH('Then the magnetic check', 'A jump means look closer.', 'mag', 5.0)"], 'When did you last check yours?')
S['m02'] = demo('Hotel room? 4 steps before you unpack.', ['4','steps'],
 ["PH('1. Bluetooth scan', 'Unknown tags nearby.', 'room_bt', 4.4)",
  "PH('2. Magnetic sweep', 'Around the bed and desk.', 'room_mag', 4.4)",
  "PH('3. Lens check', 'Look for a glint.', 'room_lens', 4.4, phone_top=470)",
  "PH('4. Physical check', 'Smoke alarms. Sockets. Clocks.', 'room_check', 4.4, phone_top=470)"], 'Do you check hotel rooms?', 'TRIP2', 'found_camera')
S['m03'] = demo('What a ValeScan check tells you.', ['tells'],
 ["PH('The check summary', 'Everything it found.', 'summary', 5.0)",
  "PH('Every device it saw', 'Bluetooth tags flagged.', 'devices_bt', 4.6)",
  "PH('And where you checked', 'Saved for later.', 'locations', 4.6)"], 'Would you use this?')
S['m04'] = demo('Unknown Bluetooth tag nearby? This is what you see.', ['unknown','tag'],
 ["PH(\"ValeScan's Bluetooth scan\", 'Tags nearby, even unnamed ones.', 'bt', 5.4)",
  "PH('Flagged in your devices', 'Then go and look.', 'devices_bt', 4.6)"], 'Ever had a tracker alert?')
S['m05'] = demo('Android? Your Wi-Fi can show hidden cameras.', ['Wi-Fi','cameras.'],
 ["PH(\"ValeScan's Wi-Fi check\", 'What is on the network.', 'wifi', 5.4)",
  "PH('Camera-like devices flagged', 'Then check where it is.', 'devices_cam', 4.6)"], 'Android or iPhone?', 'TRIAL', 'found_camera')
S['m06'] = demo('Found something? ValeScan keeps the record.', ['record.'],
 ["PH('Review what you found', 'Photos and notes.', 'room_review', 4.6, phone_top=470)",
  "PH('And where it was', 'Every location you checked.', 'locations', 4.6)"], 'Would you keep a record?', 'TRIAL', 'found_camera')
S['m07'] = demo('Before you check a car, do this first.', ['first.'],
 ["PH('Safety first', 'Somewhere busy. Engine off.', 'veh_safety', 5.0)",
  "PH('Then pick your check', 'Inside, outside, or both.', 'veh_tiles', 4.6)",
  "PH('And follow the spots', 'One at a time.', 'veh_search', 4.6)"], 'Did you know to do that?')
S['m08'] = demo('iPhone? Use the lens check.', ['iPhone?','lens'],
 ["PH('The lens check', 'Look for a glint through the camera.', 'room_lens', 4.8, phone_top=470)",
  "PH('Then the physical check', 'Smoke alarms, sockets, clocks.', 'room_check', 4.6, phone_top=470)"], 'iPhone users, have you tried it?', 'TRIP2', 'found_camera')
S['m09'] = demo('Normal vs elevated: what the magnetic check shows.', ['elevated:'],
 ["PH('Sweep slowly', 'Watch the reading.', 'mag', 5.6)",
  "PH('In a room too', 'Around the bed and desk.', 'room_mag', 4.6)"], 'Had you heard of this?')
S['m10'] = demo('Going away for a week? £2.99. No subscription.', ['£2.99.'],
 ["PH('Week pass', 'Every check for 7 days.', 'room_bt', 4.4)",
  "PH('Room check on arrival', 'Step by step.', 'room_check', 4.4, phone_top=470)",
  "PH('Hire car too', 'Guided vehicle search.', 'veh_search', 4.4)"], 'Where are you off to?', 'TRIP2')
S['m11'] = demo('One app. Three sensors.', ['Three'],
 ["PH('Bluetooth', 'For AirTags and tags.', 'bt', 4.6)",
  "PH('Wi-Fi (Android)', 'For camera-like devices.', 'wifi', 4.6)",
  "PH('Magnetic', 'For hidden electronics.', 'mag', 4.6)"], 'Which would you use first?')
S['m12'] = demo('Bought a used car? Do the guided search.', ['used','car?'],
 ["PH('Check my vehicle', 'Outside and inside.', 'veh_tiles', 4.6)",
  "PH('Spot by spot', 'Wheel arches. Bumpers. Underneath.', 'veh_search', 4.8)",
  "PH('Then the magnetic check', 'A jump means look closer.', 'mag', 4.8)"], 'Bought used this year?')
S['m13'] = demo('Just split up? Check your car and your home.', ['car','home.'],
 ["PH('Your car first', 'Guided vehicle search.', 'veh_home', 4.8)",
  "PH('Then your home', 'Room check, step by step.', 'room_check', 4.6, phone_top=470)",
  "PH('Scan what is nearby', 'Unknown tags flagged.', 'room_bt', 4.4)"], 'Who needs to see this?')
S['m14'] = demo('Free to download. Here is what you get.', ['Free'],
 ["PH('Room and vehicle checks', 'Step by step.', 'veh_home', 4.6)",
  "PH('Bluetooth scan', 'Unknown tags nearby.', 'bt', 4.4)",
  "PH('A summary of every check', 'Saved for later.', 'summary', 4.6)"], 'What would you check first?')

if __name__ == '__main__':
    for k, v in S.items(): open(f'/tmp/nb/{k}.py', 'w').write(v)
    print(len(S))
