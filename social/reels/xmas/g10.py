from h import *
SOURCE = 'Hidden camera cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Cosy cottage for Christmas?', 0.1, 92), G(40), L('Log fire. Fairy lights. And this check.', 1.0, 68, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Hidden cameras have turned up in holiday lets and rented rooms.', 0.1, 72), G(50), L('Disguised as everyday things.', 1.4, 70, 'Bold', 'g')]),
 dict(d=4.6, items=[L('When you arrive, look at:', 0, 80), G(60), P(['Smoke alarms', 'Bedroom clocks', 'Chargers & plugs', 'Bathroom shelves'], 0.6)]),
 phone("ValeScan's Wi-Fi check", 'It flags camera-like networks (Android)', 'wifi'),
 found_camera(),
 dict(d=2.6, items=[L('Where are you spending Christmas?', 0, 82), G(40), L('Tell us in the comments.', 0.7, 64, 'Bold', 'g')]),
 TRIPEND]
