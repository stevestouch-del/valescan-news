from h import *
SOURCE = 'Guidance from real cases on valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Opening a gift from someone you cut off?', 0.1, 86), G(40), L('Do this before it goes in your bag.', 1.0, 68, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Trackers have been hidden in gifts, coats and cars by exes.', 0.1, 72), G(50), L('Some of those cases went to court.', 1.4, 66, 'Bold', 'g')]),
 dict(d=4.6, items=[L('Three quick checks:', 0, 82), G(60), P(['Feel the seams', 'Shake the box', 'Scan with your phone'], 0.6)]),
 phone("ValeScan's Bluetooth scan", 'It spots unknown tags, like Find My ones', 'bt'),
 found_tracker(),
 dict(d=2.6, items=[L('Share this with someone who needs it.', 0, 80, 'Black', 'g'), G(40), L('Quietly is fine.', 0.7, 64, 'Bold')]),
 END]
