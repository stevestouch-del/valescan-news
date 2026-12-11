from h import *
SOURCE = 'Guidance, not a specific case. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Bought a second-hand gift online?', 0.1, 88), G(40), L('Check it before you wrap it.', 1.0, 72, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Pre-loved bags, coats and toys have been everywhere.', 0.1, 74), G(50), L('A forgotten tracker can still be inside, linked to a stranger.', 1.4, 62, 'Bold', 'g')]),
 dict(d=4.6, items=[L('Run your hand along:', 0, 80), G(60), P(['Linings & seams', 'Zipped pockets', 'Toy stuffing', 'Under insoles'], 0.6)]),
 phone("ValeScan's Bluetooth scan", 'It spots unknown tags, like Find My ones', 'bt'),
 dict(d=3.8, items=[L('Found one?', 0, 110, 'Black', 'g'), G(50), L("Don't throw it away yet.", 0.6, 80), G(30),
        L('Photograph it where it is.', 1.2, 70), G(20), L('If it\'s linked to someone you know, call the police.', 1.8, 64)]),
 dict(d=2.6, items=[L('Buying pre-loved this Christmas?', 0, 84), G(40), L('Tell us what you got.', 0.7, 64, 'Bold', 'g')]),
 END]
