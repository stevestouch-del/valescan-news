from h import *
SOURCE = 'Hidden camera cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Staying over after the Christmas party?', 0.1, 88), G(40), L('Give the room 60 seconds first.', 1.0, 72, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Hidden cameras have been found in hotel rooms and holiday lets.', 0.1, 70), G(50), L('In chargers, clocks and smoke alarms.', 1.5, 64, 'Bold', 'g')]),
 dict(d=4.6, items=[L('Before you unpack, look at:', 0, 76), G(60), P(['Anything facing the bed', 'USB chargers', 'Bathroom shelves', 'Alarm clocks'], 0.6)]),
 phone("ValeScan's Wi-Fi check", 'It flags camera-like networks (Android)', 'wifi'),
 found_camera(),
 dict(d=2.6, items=[L('Send this to your party group.', 0, 84, 'Black', 'g'), G(40), L('Who\'s staying over?', 0.7, 64, 'Bold')]),
 TRIPEND]
