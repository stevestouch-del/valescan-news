from h import *
SOURCE = 'Guidance, not a specific case. Guided checks have limits.'
SCENES = [
 dict(d=3.2, items=[L('Quick quiz.', 0.1, 70, 'Bold', 'g'), G(30), L('Which of these gifts could hide a tracker?', 0.4, 88)]),
 dict(d=4.0, items=[L('A, B or C?', 0, 70, 'Bold', 'grey'), G(40), P(['A  Teddy bear', 'B  Leather wallet', 'C  Car air freshener'], 0.4)]),
 dict(d=2.0, items=[L('Answer in 3...', 0, 96, 'Black'), G(20), L('2...  1...', 0.8, 96, 'Black', 'g')]),
 dict(d=3.6, items=[L('All three.', 0, 120, 'Black', 'g'), G(50), L('A tracker can be the size of a coin. It fits almost anywhere.', 0.7, 64)]),
 dict(d=3.6, items=[L('You can\'t see inside every gift.', 0, 80), G(40), L('But your phone can listen for one.', 0.9, 70, 'Bold', 'g')]),
 phone("ValeScan's Bluetooth scan", 'It spots unknown tags, like Find My ones', 'bt'),
 found_tracker(),
 dict(d=2.6, items=[L('Did you get it right?', 0, 88), G(40), L('Tell us A, B or C in the comments.', 0.7, 62, 'Bold', 'g')]),
 END]
