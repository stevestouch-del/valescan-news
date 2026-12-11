from h import *
SOURCE = 'Tracker cases: valescan.app/news. Guided checks have limits.'
def R(n, big, note):
    return dict(d=3.2, count=(n, 3), items=[WD(big, 0.1, 100, hl=None), G(50), L(note, 1.1, 58, 'SemiBold', 'grey')])
SCENES = [
 dict(d=3.2, items=[WD('3 reasons thieves love Christmas car parks', 0.1, 96, hl=['3', 'thieves']), G(40), L('Number 3 follows you home.', 1.5, 62, 'Bold', 'g')]),
 R(1, 'They\'re packed.', 'Nobody notices someone crouching by a bumper.'),
 R(2, 'You\'re gone for hours.', 'A magnetic tracker takes seconds to fit.'),
 R(3, 'Your car is full of gifts.', 'A tracker shows them where you live.'),
 dict(d=4.4, items=[L('Before you drive home, check:', 0, 80), G(60), P(['Bumpers', 'Wheel arches', 'Number plate', 'Spare tyre'], 0.6)]),
 phone("ValeScan's magnetic check", 'Sweep slowly. Watch for a jump.', 'mag'),
 found_tracker(),
 dict(d=2.6, items=[L('Where do you park for Christmas shopping?', 0, 76), G(40), L('Tell us in the comments.', 0.7, 64, 'Bold', 'g')]),
 END]
