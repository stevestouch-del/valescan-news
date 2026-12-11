from h import *
SOURCE = 'Guidance from real cases on valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.0, items=[KICK('MYTH'), G(30), L('"My phone would warn me about a tracker."', 0.2, 88)]),
 dict(d=4.2, items=[KICK('FACT'), G(30), L('Alerts can take hours to show up.', 0.2, 84, 'Black', 'g'), G(40), L('Some trackers aren\'t AirTags at all.', 1.2, 64)]),
 dict(d=4.2, items=[KICK('FACT'), G(30), L('Some trackers have the speaker taken out.', 0.2, 84, 'Black', 'g'), G(40), L('No beep. No warning sound.', 1.2, 64)]),
 dict(d=3.6, items=[L('Over Christmas you\'re in more cars, coats and bags than ever.', 0, 74), G(40), L("Don't wait for an alert.", 1.2, 76, 'Black', 'g')]),
 phone("ValeScan's Bluetooth scan", 'Scan on demand. Unknown tags stand out.', 'bt'),
 found_tracker(),
 dict(d=2.6, items=[L('Did you believe the myth?', 0, 88), G(40), L('Be honest in the comments.', 0.7, 64, 'Bold', 'g')]),
 END]
