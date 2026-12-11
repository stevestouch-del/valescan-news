from h import *
SOURCE = 'Tracker cases: valescan.app/news. Guided checks have limits.'
N = 5
def ITEM(i, spot, note, hl):
    return dict(d=3.0, count=(i, N), items=[WD(spot, 0.1, 104, hl=hl), G(50), L(note, 1.1, 56, 'SemiBold', 'grey')])
SCENES = [
 dict(d=3.4, items=[WD('5 Christmas gifts that could hide a tracker', 0.1, 96, hl=['5', 'tracker']), G(50), L('Save this before you unwrap.', 1.6, 62, 'Bold', 'g')]),
 ITEM(1, 'A soft toy', 'An AirTag fits inside the stuffing.', ['soft', 'toy']),
 ITEM(2, 'A handbag', 'Slipped behind the lining.', ['handbag']),
 ITEM(3, 'A wallet or purse', 'A card-sized tag sits in a slot.', ['wallet', 'purse']),
 ITEM(4, 'A phone case', 'Room for a tag behind the phone.', ['phone', 'case']),
 ITEM(5, 'A keyring', 'It goes everywhere your keys go.', ['keyring']),
 dict(d=3.0, items=[WD('Gift from someone you don\'t trust?', 0, 92, hl=['trust?']), G(40), L('Scan it before it comes home.', 0.9, 62, 'Bold', 'g')]),
 phone("ValeScan's Bluetooth scan", 'It spots unknown tags, like Find My ones', 'bt'),
 found_tracker(),
 dict(d=2.6, items=[L('Save this. Share it with a friend.', 0, 84, 'Black', 'g'), G(40), L('Which one surprised you?', 0.7, 64, 'Bold')]),
 END]
