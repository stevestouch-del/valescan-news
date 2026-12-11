from h import *
SOURCE = 'Hidden camera cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('New Year\'s Eve Airbnb with friends?', 0.1, 88), G(40), L('One of you should do this first.', 1.0, 70, 'Bold', 'g')]),
 dict(d=4.2, items=[L('In Glasgow, a doctor hid cameras in air fresheners and a smoke alarm in his Airbnb flat.', 0.1, 70), G(50), L('Guests had no idea.', 1.8, 72, 'Black', 'g')]),
 dict(d=4.6, items=[L('Bags down. Then look at:', 0, 80), G(60), P(['Smoke alarms', 'Air fresheners', 'Chargers & plugs', 'Anything facing the bed'], 0.6)]),
 phone("ValeScan's Wi-Fi check", 'It flags camera-like networks (Android)', 'wifi'),
 found_camera(),
 dict(d=2.6, items=[L('Tag the friend who books the Airbnb.', 0, 80, 'Black', 'g'), G(40), L('They need this.', 0.7, 64, 'Bold')]),
 TRIPEND]
