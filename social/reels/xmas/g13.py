from h import *
SOURCE = 'Free month with code XMAS ends 24 Dec. Guided checks have limits.'
N = 3
def ITEM(i, what, note, hl, name):
    return dict(d=5.6, count=(i, N), top=330, phone=name, phone_top=640, items=[WD(what, 0.05, 78, hl=hl), G(14), L(note, 0.5, 44, 'SemiBold', 'g')])
SCENES = [
 dict(d=3.2, items=[WD('Last day for a free month of ValeScan', 0.1, 96, hl=['last', 'day', 'free']), G(40), L('Here\'s what you get.', 1.5, 66, 'Bold', 'g')]),
 ITEM(1, 'Bluetooth scan', 'Unknown tags, like Find My ones', ['bluetooth'], 'bt'),
 ITEM(2, 'Magnetic check', 'Hidden metal on your car', ['magnetic'], 'mag'),
 ITEM(3, 'Wi-Fi check', 'Camera-like networks (Android)', ['wi-fi'], 'wifi'),
 dict(d=3.4, items=[L('Christmas trips. Gifts. Car parks.', 0, 80), G(40), L('One app for all of it.', 0.9, 76, 'Black', 'g'), G(30), L('Cancel any time.', 1.6, 60, 'Bold', 'grey')]),
 END]
