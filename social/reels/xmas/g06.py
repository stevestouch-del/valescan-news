from h import *
SOURCE = 'Tracker cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Christmas market. Packed. Bag open.', 0.1, 86), G(40), L('It takes a second to drop something in.', 1.0, 66, 'Bold', 'g')]),
 dict(d=4.2, items=[L('In Brighton, a woman\'s coat beeped on a night out.', 0.1, 72), G(50), L('An AirTag was inside the lining.', 1.4, 72, 'Black', 'g')]),
 dict(d=4.6, items=[L('After a busy day out, check:', 0, 80), G(60), P(['Coat pockets & lining', 'Handbag & backpack', 'Shopping bags', 'Pushchair'], 0.6)]),
 phone("ValeScan's Bluetooth scan", 'It spots unknown tags, like Find My ones', 'bt'),
 found_tracker(),
 dict(d=2.6, items=[L('Would you have noticed the beep?', 0, 84), G(40), L('Tell us in the comments.', 0.7, 64, 'Bold', 'g')]),
 END]
