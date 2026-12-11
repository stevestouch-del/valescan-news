from h import *
SOURCE = 'Tracker cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Driving home for Christmas?', 0.1, 92), G(40), L('Check one thing before the long drive.', 1.0, 68, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Trackers have been found under bumpers, in wheel arches and on spare tyres.', 0.1, 66), G(50), L('Most people never look.', 1.6, 74, 'Black', 'g')]),
 dict(d=4.6, items=[L('Two minutes on the driveway:', 0, 80), G(60), P(['Rear bumper', 'Wheel arches', 'Under the seats', 'Spare tyre well'], 0.6)]),
 phone("ValeScan's magnetic check", 'Sweep slowly. Watch for a jump.', 'mag'),
 found_tracker(),
 dict(d=2.6, items=[L('How far are you driving this Christmas?', 0, 78), G(40), L('Tell us in the comments.', 0.7, 64, 'Bold', 'g')]),
 END]
