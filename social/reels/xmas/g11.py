from h import *
SOURCE = 'Tracker cases: valescan.app/news. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Car parked at the in-laws for days?', 0.1, 88), G(40), L('Out on the street, unwatched.', 1.0, 70, 'Bold', 'g')]),
 dict(d=4.2, items=[L('Thieves fit trackers to cars they like, then follow them home.', 0.1, 70), G(50), L('Police found an AirTag on a stolen Range Rover.', 1.5, 62, 'Bold', 'g')]),
 dict(d=4.6, items=[L('Before you head home, check:', 0, 80), G(60), P(['Rear bumper', 'Wheel arches', 'OBD port', 'Number plate'], 0.6)]),
 phone("ValeScan's magnetic check", 'Sweep slowly. Watch for a jump.', 'mag'),
 found_tracker('Call the police. Don\'t drive it home.'),
 dict(d=2.6, items=[L('Street parking over Christmas?', 0, 84), G(40), L('Tell us where.', 0.7, 64, 'Bold', 'g')]),
 END]
