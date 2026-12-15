import json, os
S='/mnt/project-files/app-screens/'
BT=S+'11-bluetooth-scan.jpg'; VC=S+'12-check-my-vehicle.jpg'
BT_L=[0,0,512,1536]; BT_R=[512,0,1024,1536]
CLOSE={"type":"close","line":"Christmas offer: your first month free with code XMAS (until 24 Dec).","link":"valescan.app/r/xmas","small":"Built by a counter-surveillance professional. No ads, no account. iPhone and Android. Guided checks have limits."}
FOUND="Found one? Don't remove it. Photograph it where it is. Get somewhere safe and call the police."
BTSCREEN=lambda body:{"type":"screen","label":"Then scan it","body":body,"screen":BT,"crop":[0,520,512,1536],"ring":[0.04,0.661,0.92,0.1]}
C={
'2026-12-15-xmas-5-gifts':[
 {"type":"hook","kicker":"Christmas gift check","headline":"5 Christmas gifts a tracker fits inside 🎁".replace(' 🎁','')},
 {"type":"steps","label":"Where a coin-sized tag hides","steps":["Soft toys: inside the stuffing.","Handbags and wallets: behind the lining.","Coats: in a seam or an inside pocket.","Phone cases and keyrings.","Car gifts: air fresheners, seat covers."],"note":"Most gifts are just gifts. A two-minute check is for the ones you're not sure about."},
 BTSCREEN("Bring the gift right next to your phone. A new unknown tag shows up in the list."),
 {"type":"steps","label":"Your 2-minute gift check","steps":["Squeeze and feel for a hard, coin-sized lump.","Look for re-stitched seams and loose linings.","Run a Bluetooth scan with the gift close by."],"note":FOUND},
 CLOSE],
'2026-12-17-xmas-second-hand':[
 {"type":"hook","kicker":"Christmas gift check","headline":"Bought presents second-hand on Vinted, eBay or Marketplace?"},
 {"type":"text","label":"Why it's worth a look","body":"Pre-loved bags, coats, prams and toys sometimes arrive with an old tracker still inside.\n\nUsually it's forgotten, not planted. But a live tag keeps reporting where it is. Once it's under your tree, that's your home.","note":"Real cases: valescan.app/news"},
 {"type":"steps","label":"Check it before you wrap it","steps":["Empty every pocket and feel along the lining.","Check zipped sections, bases and removable panels.","Run a Bluetooth scan with the item next to your phone."]},
 BTSCREEN("An unknown tag that shows up next to the item, and nowhere else, is worth a closer look."),
 CLOSE],
'2026-12-18-xmas-phone-myth':[
 {"type":"hook","kicker":"Myth buster","headline":"\"My phone would warn me about a tracker.\" Not always."},
 {"type":"text","label":"What your phone can miss","body":"iPhone and Android both have unknown tracker alerts. They help.\n\nBut alerts can take hours. They may not fire if the owner lives with you.\n\nAnd GPS trackers with a SIM card don't use Bluetooth at all, so no phone will ever warn you about them."},
 {"type":"steps","label":"Do this instead","steps":["Make sure alerts are on. Android: Settings, Safety & emergency, Unknown tracker alerts.","Scan for Bluetooth tags yourself. Don't wait for an alert.","For the car, a physical check is the only way to find a SIM tracker."]},
 {"type":"screen","label":"The physical check","body":"ValeScan walks you round the car, spot by spot, then a magnetic check helps you look closer.","screen":VC,"crop":[512,60,1024,1300]},
 CLOSE],
'2026-12-19-xmas-no-name':[
 {"type":"hook","kicker":"Christmas gift check","headline":"A present with no name on it? Check it before it comes inside."},
 {"type":"text","label":"Why it matters","body":"An unexpected parcel, or a gift \"left for you\" by someone you've cut contact with, is an easy way to get a tracker into your home, your bag or your car.\n\nIn Brighton, a woman's coat beeped on a night out. An AirTag was hidden in the lining.","note":"Real cases: valescan.app/news"},
 {"type":"steps","label":"Your 2-minute check","steps":["Keep it out of your car and bag until you've checked it.","Feel seams, bases and linings for a hard, coin-sized lump.","Run a Bluetooth scan with it right next to your phone."],"note":FOUND+" National Stalking Helpline: 0808 802 0300."},
 BTSCREEN("A tag that appears when the gift is close, and fades when you walk away, is worth a closer look."),
 CLOSE],
'2026-12-21-xmas-alert':[
 {"type":"hook","kicker":"Save this","headline":"Got a tracker alert over Christmas? Here's what to do."},
 {"type":"text","label":"What the alert says","body":"iPhone: \"AirTag Found Moving With You\" or \"Unknown Accessory Detected\".\n\nAndroid: \"Unknown tracker traveling with you\".\n\nIt can be innocent, like a family member's keys in the car. It can also be someone following you."},
 {"type":"steps","label":"Don't ignore it","steps":["Open the alert and play a sound if you can.","Screenshot the alert and the map before you do anything else.","Find it, but don't remove it if you feel unsafe. Get advice first."],"note":"In danger? Call 999. Otherwise 101. National Stalking Helpline: 0808 802 0300."},
 {"type":"screen","label":"Can't hear it? Hunt it","body":"Speaker removed? ValeScan's Active Hunt uses signal strength to walk you closer.","screen":BT,"crop":[512,0,1024,1100],"ring":[0.03,0.3,0.94,0.3]},
 CLOSE],
'2026-12-22-xmas-3-days':[
 {"type":"hook","kicker":"3 days left","headline":"One month of ValeScan free. Code XMAS ends 24 December."},
 {"type":"steps","label":"What you get","steps":["Bluetooth scan for AirTags and other tags.","A guided car check and a magnetic check.","A room check for hidden cameras, plus a Wi-Fi check on Android.","Tracker Watch: flags a tag that keeps following you."]},
 {"type":"screen","label":"Real app screens","body":"Built by a counter-surveillance professional. No ads, no account, no weekly subscription trap.","screen":VC,"crop":[0,60,512,1150]},
 {"type":"steps","label":"How to claim it","steps":["Open valescan.app/r/xmas on your phone.","Get ValeScan with the offer applied.","Cancel any time if it's not for you."]},
 CLOSE],
'2026-12-24-xmas-last-day':[
 {"type":"hook","kicker":"Last day","headline":"Last day for a free month of ValeScan 🎄".replace(' 🎄','')},
 {"type":"text","label":"Before the Christmas trips","body":"New gifts. Packed car parks. Hotels, Airbnbs and the in-laws' spare room.\n\nOne app to check your bags, your car and the room."},
 BTSCREEN("Bluetooth scan for AirTags and other tags. Then a guided car check, a room check and Tracker Watch."),
 {"type":"steps","label":"How to claim it today","steps":["Open valescan.app/r/xmas on your phone.","Get ValeScan with code XMAS applied.","Cancel any time if it's not for you."]},
 dict(CLOSE,line="Today is the last day: your first month free with code XMAS.")],
}
for k,v in C.items():
    os.makedirs(f'/tmp/gc/c/{k}',exist_ok=True)
    json.dump({"photo":"local: drawn bokeh background (no stock photo)","slides":v},open(f'/tmp/gc/c/{k}/slides.json','w'),indent=1,ensure_ascii=False)
print(list(C))
