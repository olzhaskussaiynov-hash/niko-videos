# FILM 1 — "I Survived 100 Days in a Zombie City With Only My Dog"
# Standalone. Retention plan:
#  0-30s  cold open on Day 87 (door breaking) + the big mystery: why did the dog never turn?
#  Loop 1 Day 1-7   outbreak at home        -> goal set on Day 3: survive 100 days, stadium helicopter
#  Loop 2 Day 12-25 city, supermarket, Max  -> Biscuit is bitten... and doesn't turn (mystery planted)
#  Loop 3 Day 31-48 rooftop, the herd, cable escape
#  Loop 4 Day 60-87 forest, Max steals the dog, cabin -> catch up with the cold open
#  Loop 5 Day 92-100 frozen river, "no animals", stadium roof, the dog is the cure, Max's sacrifice
# A DAY counter + progress bar is always on screen; new day = big stamp.
from engine import W, H

def S(text, base=None, **sp):
    d = dict(base or {}); d.update(sp)
    return (text, d)
def T(s, x, y, size=100, dl=0.1, col="#ffe066"):
    return ("t", s, x, y, size, dl, col)
def mk(bg, tone, post=None, amt=None):
    def f(**kw):
        d = dict(bg=bg, tone=tone)
        if amt: d["amt"] = amt
        if post: d["post"] = list(post)
        if "post" in kw and post:
            kw = dict(kw); kw["post"] = list(post) + list(kw["post"])
        d.update(kw); return d
    return f
def ST(n):
    return dict(day=n, over=[("fstamp", n)])

SUB = mk("f_suburb", "day")
SUBN = mk("f_suburb", "night", amt=0.55)
KIT = mk("f_kitchen", "warm")
KITN = mk("f_kitchen", "night", amt=0.6)
CITY = mk("f_citydusk", "dusk")
CITYN = mk("f_citydusk", "night", amt=0.45)
MKT = mk("f_market", "night")
ROOF = mk("f_roofnight", "night")
AUT = mk("f_autumn", "warm", post=[("leaves", 40)])
AUTR = mk("f_autumn", "night", amt=0.35)
GAS = mk("f_gasnight", "night")
CAB = mk("f_cabinsnow", "snow", post=[("snow", 120)])
CABN = mk("f_cabinsnow", "night", post=[("snow", 140)], amt=0.45)
CIN = mk("f_cabinin", "warm")
RIV = mk("f_river", "snow", post=[("snow", 60)])
STAD = mk("f_stadium", "dusk")

N, MX, DOC, SOL = "niko", "guy", "doctor", "guard"
Z, ZW, ZG, ZO = "zombie", "zwoman", "zguard", "zgranny"
Y = 955
def NK(x, pose="stand", face="neutral", f=1, s=1.15, y=Y, hold=None):
    return (N, x, pose, face, f, s, hold, y)
def P_(kind, x, pose="stand", face="neutral", f=1, s=1.1, y=Y, hold=None):
    return (kind, x, pose, face, f, s, hold, y)
def DG(x, mood="happy", run=False, f=1, s=0.75, y=965):
    return ("dog", x, y, s, f, mood, run)
def HD(n, y=930, s=0.85, seed=1, f=-1, x0=-200, x1=2100, sp=40, rows=2):
    return ("horde", n, y, s, seed, f, x0, x1, sp, rows)

MUSIC = [(None, "Night Attack"), ("To understand how", "Hidden Truth"), ("And then she ran", "Night Attack"),
         ("Day three.", "Investigations"), ("Day seven.", "Night Attack"), ("Day twelve.", "Dark Hallway"),
         ("Then she stopped.", "Night Attack"), ("Day twenty-three.", "Heartbreaking"), ("Day thirty-one.", "Hidden Truth"),
         ("Day forty-five.", "Night Attack"), ("Day sixty.", "Investigations"), ("That night, I woke up.", "Horror Suspense"),
         ("Day seventy-five.", "Hidden Truth"), ("And that's where we are.", "Night Attack"), ("Day ninety-two.", "Dark Hallway"),
         ("Day ninety-nine.", "Heartbreaking"), ("Day one hundred.", "Night Attack"), ("I'm not on the list", "Heartbreaking"),
         ("Would you have left", "Horror Mytery")]

LINES = [
 # ================= COLD OPEN — DAY 87
 S("Day eighty-seven. Something is scratching at the cabin door. And my dog Biscuit hasn't stopped growling for an hour.", CIN(cam=(1.15, 1.3, 800, 650)), day=87, a=[NK(700, "crouch", "worried", 1)], post=[DG(980, "bark", False, -1)], fx=[T("SCRATCH", 1350, 250, 120, 0.15)]),
 S("Thirteen days. That's all we have left. Thirteen more days, and a helicopter lands on the stadium roof.", CABN(cam=(1.0, 1.1)), post=[HD(10, 930, 0.8, 2, 1, -300, 500, 20, 2), HD(8, 930, 0.8, 3, -1, 1300, 2200, 20, 2)], fx=[T("13 DAYS LEFT", 1350, 230, 100, 0.15)]),
 S("But the door is bending. The wood is cracking. And there are way more than one of them out there.", CIN(cam=(1.4, 1.6, 700, 650)), shake=5, a=[NK(700, "scared", "shock", 1)], post=[DG(950, "bark", False, -1)], fx=[T("CRACK", 1350, 250, 140, 0.1, "#e03131")]),
 S("Biscuit looks at me like she knows something I don't. She always does. That dog has kept me alive for eighty-seven days.", CIN(cam=(1.6, 1.8, 860, 760)), a=[NK(720, "crouch", "worried", 1)], post=[DG(960, "worried", False, -1)]),
 S("And she has a secret. A secret that could save the whole world. I just didn't know it yet.", CIN(cam=(1.9, 2.1, 960, 820)), post=[DG(960, "happy", False, -1)], fx=[T("THE SECRET", 1350, 250, 110, 0.3)]),
 S("To understand how we got here, you need to see Day One.", card="title100"),
 # ================= LOOP 1 — DAY 1-7
 S("Day one. A normal Tuesday. I'm making cereal, Biscuit is barking at the window, and the TV says: stay inside.", KIT(cam=(1.0, 1.08)), **ST(1), a=[NK(820, "stand", "neutral", 1)], post=[DG(480, "bark", False, -1)]),
 S("I thought it was a joke. Then Biscuit started barking at our neighbor, Mrs. Kerry. She was standing in her yard. Not moving.", SUB(cam=(1.1, 1.2, 1100, 600)), a=[NK(450, "stand", "neutral", 1), P_(ZW, 1350, "zstand", "angry", -1, 1.05, 930)], post=[DG(650, "bark", False, 1)]),
 S("Mrs. Kerry, are you okay? She turned her head. Slowly. Her eyes were red. Her skin was gray and green.", SUB(cam=(1.7, 1.9, 1350, 620)), a=[P_(ZW, 1350, "zstand", "angry", -1, 1.05, 930)], fx=[T("RED EYES", 900, 260, 110, 0.5, "#e03131")]),
 S("And then she ran. Not walked. Ran. Straight at me.", SUB(cam=(1.0, 1.1)), shake=3, a=[P_(ZW, (1400, 700), "run", "angry", -1, 1.05, 930), NK((500, 150), "run", "shock", -1)], post=[DG((650, 250), "scared", True, -1)], fx=[T("RUN!", 1350, 250, 140, 0.1, "#e03131")]),
 S("I grabbed Biscuit, slammed the door and locked it. Bang. Bang. Bang. She was hitting the door with her whole body.", KIT(cam=(1.2, 1.35, 900, 650)), shake=6, a=[NK(850, "scared", "shock", -1)], post=[DG(1100, "bark", False, -1)], fx=[T("BANG", 1350, 230, 140, 0.15), T("BANG", 1500, 420, 120, 0.45)]),
 S("Through the window I saw it everywhere. The mailman. The kid from across the street. The whole neighborhood was changing.", SUB(cam=(1.0, 1.06)), post=[HD(14, 930, 0.85, 5, -1, -200, 2100, 30, 2)], fx=[T("EVERYWHERE", 960, 250, 110, 0.3, "#e03131")]),
 S("My phone had no signal. The power died at noon. By night, the whole street was dark and full of moaning.", SUBN(cam=(1.0, 1.08)), post=[HD(10, 930, 0.8, 6, 1, -200, 2100, 20, 2), ("eyesdark", 10, 7, 600, 760)], a=[]),
 S("Biscuit didn't sleep. Every time a zombie walked past the house, she growled. Two seconds before I heard anything.", KITN(cam=(1.3, 1.5, 700, 700)), a=[NK(620, "hug", "worried", 1, 1.1, 960)], post=[DG(900, "bark", False, -1)], fx=[T("GRRR", 1350, 250, 110, 0.2)]),
 S("Later I learned why. A dog's nose is ten thousand to a hundred thousand times more sensitive than ours. She could smell them coming.", KITN(cam=(1.8, 2.0, 900, 800)), post=[DG(900, "happy", False, -1)], fx=[T("x100,000", 1350, 300, 120, 0.3, "#c6ff3d")]),
 S("Day three. The battery radio finally caught a voice. A soldier. Evacuation in one hundred days. Stadium roof. One helicopter.", KIT(cam=(1.3, 1.45, 800, 650)), **ST(3), a=[NK(700, "phone", "shock", 1)], post=[("radio23", 1000, 700), DG(1250, "happy", False, -1)]),
 S("One hundred days. That was the deal. Survive a hundred days, get to the stadium, and get out.", STAD(cam=(1.0, 1.1)), post=[("bigheli", 1200, 420, 0.45)], fx=[T("100 DAYS", 960, 260, 150, 0.2)]),
 S("I looked at my kitchen. Six cans of beans, half a bag of dog food, and three bottles of water. That wouldn't last a week.", KIT(cam=(1.5, 1.7, 900, 700)), a=[NK(850, "think", "worried", 1, hold="can")], post=[DG(1100, "sad", False, -1)], fx=[T("1 WEEK?", 1350, 250, 110, 0.4, "#e03131")]),
 S("Day seven. Biscuit woke me up at three in the morning, barking like crazy at the back door.", KITN(cam=(1.2, 1.35, 900, 650)), **ST(7), a=[NK(600, "scared", "shock", 1)], post=[DG(1000, "bark", False, 1)]),
 S("Then I heard it. Glass breaking. The back window. They were inside the house.", KITN(cam=(1.0, 1.15, 540, 400)), shake=6, post=[("glassburst", 540, 340)], fx=[T("SMASH", 1300, 250, 140, 0.1, "#e03131")]),
 S("Three zombies in the kitchen. One of them was Mrs. Kerry. I had my backpack, my dog, and maybe five seconds.", KITN(cam=(1.0, 1.08)), a=[P_(ZW, (1500, 1200), "zwalk", "angry", -1, 1.05, 930), P_(Z, (1700, 1400), "zwalk", "angry", -1, 1.0, 920), NK(500, "scared", "shock", -1)], post=[DG(300, "bark", False, 1)], fx=[T("5 SEC", 960, 250, 120, 0.3, "#e03131")]),
 S("We ran out the front door and down the street. And every dark house we passed woke up behind us.", SUBN(cam=(1.0, 1.06)), shake=2, a=[NK((900, 200), "run", "shock", -1)], post=[DG((700, 0), "scared", True, -1), HD(12, 930, 0.85, 8, -1, 1100, 2300, 70, 2)], fx=[T("RUN", 1400, 250, 140, 0.1)]),
 S("I counted twenty. Then forty. Biscuit was faster than me, but she kept stopping, looking back, waiting for me.", SUBN(cam=(1.2, 1.3, 700, 650)), a=[NK((1100, 500), "run", "shock", -1)], post=[DG(250, "worried", False, 1), HD(24, 930, 0.8, 9, -1, 1300, 2500, 60, 3)], fx=[T("40", 1500, 250, 150, 0.4, "#e03131")]),
 S("We hid under a car until sunrise. When the street went quiet, I made a decision. We go to the city. Toward the stadium.", CITY(cam=(1.0, 1.1)), a=[NK(820, "point", "determined", 1)], post=[DG(560, "happy", False, 1)], fx=[T("THE CITY", 1350, 250, 110, 0.4)]),
 # ================= LOOP 2 — DAY 12-25
 S("Day twelve. The city was worse than I imagined. Empty cars. Open doors. And a smell I will never forget.", CITY(cam=(1.0, 1.12, 960, 560)), **ST(12), a=[NK((300, 700), "walk", "worried", 1)], post=[DG((150, 520), "worried", True, 1)]),
 S("We were out of food. Biscuit was skinny. I was dizzy. We needed the supermarket on Fifth Street.", CITY(cam=(1.4, 1.6, 800, 650)), a=[NK(750, "think", "worried", 1)], post=[DG(1000, "sad", False, -1)], fx=[T("HUNGRY", 1350, 250, 110, 0.3)]),
 S("The doors were already smashed. Inside, it was dark and silent. Too silent.", MKT(cam=(1.0, 1.1)), a=[NK((200, 650), "tiptoe", "worried", 1)], post=[DG((50, 450), "worried", False, 1)]),
 S("Shelf after shelf, empty. Then, at the very back, I found it. A whole pallet of canned food. Nobody had touched it.", MKT(cam=(1.3, 1.5, 900, 650)), a=[NK(800, "stand", "happy", 1, hold="can")], fx=[T("JACKPOT", 1350, 250, 120, 0.4, "#c6ff3d")]),
 S("I filled my bag. Biscuit found a box of dog treats and started eating like it was Christmas.", MKT(cam=(1.5, 1.7, 900, 750)), a=[NK(700, "crouch", "happy", 1)], post=[DG(1000, "happy", False, -1)], fx=[T("YUM", 1350, 300, 110, 0.3)]),
 S("Then she stopped. Ears up. Growling. At the freezer aisle.", MKT(cam=(1.8, 2.0, 1000, 800)), post=[DG(1000, "bark", False, 1)], fx=[T("GRRR", 1350, 300, 120, 0.2, "#e03131")]),
 S("Something was moving in the dark between the freezers. Not one. A lot.", MKT(cam=(1.2, 1.4, 1400, 500), amt=0.45), post=[("eyesdark", 14, 11, 380, 640)], fx=[T("...", 960, 250, 140, 0.3)]),
 S("Twelve zombies came out of the shadows. Workers in red aprons. Still wearing their name tags.", MKT(cam=(1.0, 1.08)), shake=2, post=[HD(12, 930, 0.9, 12, -1, 1000, 2100, 45, 2)], a=[NK(500, "scared", "shock", 1)], fx=[T("12", 1350, 250, 150, 0.2, "#e03131")]),
 S("We ran for the door. And the door was blocked. A man was standing there with a baseball bat.", MKT(cam=(1.3, 1.5, 600, 650)), a=[P_(MX, 450, "stand", "angry", 1, 1.15), NK((1100, 750), "run", "shock", -1)], post=[DG((1300, 900), "scared", True, -1)], fx=[T("BLOCKED", 1350, 250, 110, 0.3, "#e03131")]),
 S("Name's Max, he said. Give me the bag and I'll let you out. Then he looked at Biscuit. And the dog too.", MKT(cam=(1.6, 1.8, 600, 650)), a=[P_(MX, 450, "point", "angry", 1, 1.15)], post=[DG(800, "bark", False, -1)], fx=[T("MAX", 1350, 250, 120, 0.2)]),
 S("The dog? Why the dog? Max just smiled. Dogs are worth a lot right now, kid. You'll see.", MKT(cam=(1.9, 2.1, 450, 560)), a=[P_(MX, 450, "stand", "happy", 1, 1.15)], fx=[T("WHY?", 1350, 250, 130, 0.5)]),
 S("I didn't have time to think. The zombies were ten steps behind us. Biscuit bit Max on the leg, and he dropped the bat.", MKT(cam=(1.0, 1.1)), shake=4, a=[P_(MX, 450, "scared", "shock", 1, 1.15), NK(800, "scared", "shock", -1)], post=[DG(560, "bark", False, -1), HD(10, 930, 0.9, 13, -1, 1300, 2200, 50, 2)], fx=[T("CHOMP", 500, 600, 120, 0.4)]),
 S("We ran past him into the street. Behind us, I heard Max scream. Then I heard nothing.", CITYN(cam=(1.0, 1.1)), a=[NK((900, 200), "run", "shock", -1)], post=[DG((700, 0), "scared", True, -1)], fx=[T("AAAH!", 1450, 260, 120, 0.3)]),
 S("Day twenty-three. We were living in a parking garage. And for the first time, I felt almost safe.", CITY(cam=(1.2, 1.3, 800, 650)), **ST(23), a=[NK(760, "sit", "happy", 1, 1.1, 960)], post=[DG(1000, "happy", False, -1)]),
 S("That night, Biscuit chased a sound into the dark. I ran after her with my flashlight.", CITYN(cam=(1.0, 1.1)), a=[NK((400, 1000), "run", "worried", 1)], post=[DG((900, 1600), "bark", True, 1), ("flashlight", 1100, 700)]),
 S("A zombie had her by the leg. I hit it with a pipe until it stopped moving. But it was too late.", CITYN(cam=(1.4, 1.6, 1100, 700)), shake=5, a=[P_(Z, 1250, "zstand", "angry", -1, 1.05), NK(900, "point", "angry", 1)], post=[DG(1100, "scared", False, 1), ("bite", 0.4)], fx=[T("NO!", 1450, 250, 140, 0.2, "#e03131")]),
 S("There was blood on her paw. A bite. Deep. I sat on the ground and held her, and I cried.", CITYN(cam=(1.7, 1.9, 900, 800)), a=[NK(800, "sit", "sad", 1, 1.1, 960)], post=[DG(1000, "sad", False, -1)]),
 S("Everybody knows what happens after a bite. A few hours. Then fever. Then red eyes. Then you're one of them.", CITYN(cam=(1.2, 1.35, 900, 700)), post=[DG(960, "sad", False, -1), ("veins", 960, 930, 1.0)], fx=[T("HOURS", 1350, 250, 120, 0.3, "#e03131")]),
 S("I didn't sleep. I just sat there watching her eyes. Waiting for them to turn red.", CITYN(cam=(1.9, 2.2, 960, 850)), post=[DG(960, "worried", False, -1)], fx=[T("...", 1350, 300, 130, 0.3)]),
 S("Morning came. Biscuit licked my face. Her eyes were still brown. She wanted breakfast.", CITY(cam=(1.4, 1.6, 900, 750)), a=[NK(800, "sit", "shock", 1, 1.1, 960)], post=[DG(1000, "happy", False, -1)], fx=[T("?!", 1350, 250, 150, 0.3, "#c6ff3d")]),
 S("Day twenty-five. Nothing. The bite healed. She was totally fine.", CITY(cam=(1.2, 1.3, 900, 650)), **ST(25), a=[NK(750, "stand", "happy", 1)], post=[DG((1300, 1000), "happy", True, -1)]),
 S("Every person I saw bitten turned in hours. But my dog didn't. Why? I had no idea. And I wouldn't find out until Day One Hundred.", CITYN(cam=(1.6, 1.8, 960, 800)), post=[DG(960, "happy", False, -1)], fx=[T("WHY?", 1350, 250, 150, 0.4, "#ffe066")]),
 # ================= LOOP 3 — DAY 31-48
 S("Day thirty-one. We found a rooftop. Twelve floors up, one locked stairway, and a water tank full of rain.", ROOF(cam=(1.0, 1.1)), **ST(31), a=[NK(1000, "stand", "happy", -1)], post=[DG(760, "happy", False, 1)]),
 S("I planted tomatoes in old boxes. Biscuit learned to sleep next to the lamp. For a while, life was almost normal.", ROOF(cam=(1.3, 1.45, 800, 700)), a=[NK(700, "crouch", "happy", 1)], post=[DG(1300, "happy", False, -1)]),
 S("At night, the whole city was dark. Except for fires. Every night, a new fire somewhere.", ROOF(cam=(1.0, 1.1, 960, 500)), post=[("fire2", 600, 690, 300), ("fire2", 1500, 700, 220)]),
 S("And every night, I scratched one more line on the wall. Thirty-five. Forty. Forty-four.", ROOF(cam=(1.5, 1.7, 1000, 650)), a=[NK(900, "think", "neutral", 1)], fx=[T("35", 1250, 250, 110, 0.1), T("40", 1450, 350, 110, 0.4), T("44", 1650, 250, 110, 0.7)]),
 S("Day forty-five. Biscuit woke me before sunrise. She wasn't growling. She was shaking.", ROOF(cam=(1.6, 1.8, 900, 800)), **ST(45), a=[NK(750, "sit", "worried", 1, 1.1, 960)], post=[DG(1000, "scared", False, -1)]),
 S("I looked down. The street was moving. Thousands of them. A whole river of zombies, walking in one direction.", CITYN(cam=(1.0, 1.1)), post=[HD(30, 900, 0.55, 21, 1, -300, 2300, 50, 4), HD(24, 1010, 0.75, 22, 1, -300, 2300, 50, 3)], fx=[T("THE HERD", 960, 250, 140, 0.3, "#e03131")]),
 S("A herd. They walk together, and they don't stop for anything. Not walls. Not doors. Not stairs.", CITYN(cam=(1.3, 1.4, 960, 800)), post=[HD(26, 980, 0.8, 23, 1, -300, 2300, 60, 3)]),
 S("And something was pulling them our way. A car alarm, three blocks away. Wee-woo. Wee-woo.", CITYN(cam=(1.0, 1.1, 1700, 700), alarm=True), fx=[T("wee-woo", 1350, 250, 110, 0.2, "#e03131")]),
 S("The herd turned. Toward our building. Ten thousand feet hitting the street at once.", CITYN(cam=(1.0, 1.15)), shake=4, post=[HD(36, 980, 0.75, 24, 1, -300, 2300, 70, 4)], fx=[T("THUD THUD", 960, 250, 120, 0.3)]),
 S("I heard the stairway door downstairs go. Crash. Then feet on the stairs. A lot of feet.", ROOF(cam=(1.3, 1.5, 1000, 650)), shake=5, a=[NK(900, "scared", "shock", 1)], post=[DG(1150, "bark", False, -1)], fx=[T("CRASH", 1400, 250, 140, 0.15, "#e03131")]),
 S("Floor six. Floor eight. Floor ten. I could hear them getting closer.", ROOF(cam=(1.6, 1.8, 900, 600)), a=[NK(900, "scared", "shock", 1)], fx=[T("6", 1300, 260, 120, 0.1), T("8", 1450, 260, 120, 0.4), T("10", 1600, 260, 120, 0.7, "#e03131")]),
 S("There was only one way out. A metal cable from our roof to the roof next door. Thirty meters. Twelve floors up.", ROOF(cam=(1.0, 1.08)), post=[("cable", -100, 520, 2100, 600, 120)], a=[NK(400, "point", "determined", 1)], fx=[T("30 M", 1350, 250, 120, 0.4)]),
 S("I tied Biscuit to my chest with my belt. And I grabbed the cable.", ROOF(cam=(1.4, 1.6, 500, 600)), post=[("cable", -100, 520, 2100, 600, 120)], a=[NK(450, "stand", "determined", 1)], fx=[T("GO", 1350, 250, 130, 0.4)]),
 S("Halfway across, the cable dropped a meter. My hands were burning. Biscuit was crying. And I didn't look down.", CITYN(cam=(1.2, 1.3, 960, 500)), shake=3, pre=[("cable", -100, 300, 2100, 380, 160)], a=[NK((700, 1000), "scared", "shock", 1, 1.1, 640)], post=[DG((800, 1100), "scared", False, 1, 0.5, 560)], fx=[T("DON'T LOOK DOWN", 960, 900, 90, 0.3)]),
 S("Behind us, zombies poured onto our roof. One of them grabbed the cable and started pulling.", ROOF(cam=(1.0, 1.1)), post=[("cable", -100, 520, 2100, 600, 120), HD(12, 930, 0.85, 25, 1, -200, 900, 40, 2)], shake=3, fx=[T("PULL", 1350, 250, 120, 0.4, "#e03131")]),
 S("My feet touched the other roof. Then the cable snapped. And six zombies fell twelve floors into the herd.", ROOF(cam=(1.2, 1.35, 1300, 650)), shake=6, a=[NK(1400, "crouch", "shock", -1)], post=[DG(1600, "scared", False, -1)], fx=[T("SNAP", 900, 260, 150, 0.4, "#e03131")]),
 S("We spent two days on that roof. Not moving. Not making a sound. While the herd walked by below.", ROOF(cam=(1.6, 1.8, 900, 820), amt=0.3), a=[NK(850, "hug", "worried", 1, 1.1, 960)], post=[DG(1080, "worried", False, -1)], fx=[T("shhh", 1350, 300, 110, 0.3)]),
 S("Day forty-eight. They were gone. And so was everything. My garden. My water. Our home.", ROOF(cam=(1.0, 1.1), amt=0.25), **ST(48), a=[NK(900, "stand", "sad", 1)], post=[("smoke",), DG(1150, "sad", False, -1)]),
 S("I looked at the map. The stadium was across the river. And every bridge into the city was blocked.", CITY(cam=(1.5, 1.7, 900, 700)), a=[NK(850, "think", "worried", 1)], fx=[T("BLOCKED", 1350, 250, 120, 0.4, "#e03131")]),
 S("There was only one way. Go around. Through the forest. Two hundred kilometers on foot.", AUT(cam=(1.0, 1.1)), a=[NK((600, 900), "walk", "determined", 1)], post=[DG((400, 700), "happy", True, 1)], fx=[T("200 KM", 1350, 250, 130, 0.4)]),
 # ================= LOOP 4 — DAY 60-87
 S("Day sixty. The leaves were turning orange. The road was empty. And we were walking.", AUT(cam=(1.0, 1.12, 960, 640)), **ST(60), a=[NK((200, 800), "walk", "neutral", 1)], post=[DG((0, 600), "happy", True, 1)]),
 S("Biscuit found things I never could. A rabbit. A hidden stream. Once, a whole backpack full of chocolate bars.", AUT(cam=(1.4, 1.6, 900, 750)), a=[NK(750, "stand", "happy", 1)], post=[DG(1050, "happy", False, -1)], fx=[T("CHOCOLATE!", 1350, 250, 110, 0.6, "#c6ff3d")]),
 S("And she always knew when they were coming. Five seconds before. Ten seconds. Just enough to hide.", AUT(cam=(1.3, 1.5, 1000, 700)), post=[DG(1000, "bark", False, 1), HD(6, 900, 0.7, 31, -1, 1700, 2300, 25, 1)], fx=[T("10 SEC", 1350, 250, 120, 0.3)]),
 S("We hid in ditches. In trees. Once, inside an old bus, while forty of them walked right past the windows.", AUTR(cam=(1.0, 1.08)), post=[("van", 1300, 980, 1.1, -1), HD(16, 930, 0.85, 32, -1, -200, 2200, 40, 2)], fx=[T("40", 1350, 250, 140, 0.4, "#e03131")]),
 S("Day sixty-six. It started to rain. Then it got cold. Really cold.", AUTR(cam=(1.2, 1.35, 900, 650)), **ST(66), a=[NK(900, "hug", "sad", 1, 1.1, 960)], post=[("rain", 1.0), DG(1150, "sad", False, -1)]),
 S("At night we saw lights. A gas station. The lights were on. Somebody was alive in there.", GAS(cam=(1.0, 1.1)), a=[NK((200, 500), "walk", "shock", 1)], post=[DG((50, 350), "worried", True, 1)], fx=[T("LIGHTS", 1350, 230, 110, 0.4, "#c6ff3d")]),
 S("I walked in with my hands up. And there he was, sitting behind the counter. Max.", GAS(cam=(1.5, 1.7, 1500, 650)), a=[P_(MX, 1700, "sit", "neutral", -1, 1.1, 960), NK(1300, "stand", "shock", 1)], fx=[T("MAX?!", 960, 250, 140, 0.4, "#e03131")]),
 S("His leg was bandaged, right where Biscuit bit him. He looked at the dog. She didn't attack. She just stared.", GAS(cam=(1.6, 1.8, 1400, 750)), a=[P_(MX, 1650, "sit", "worried", -1, 1.1, 960)], post=[DG(1300, "worried", False, 1)]),
 S("He said the army radio is looking for animals that don't turn. Immune animals. They pay in food. A lot of food.", GAS(cam=(1.3, 1.5, 1500, 650)), a=[P_(MX, 1650, "point", "happy", -1, 1.1), NK(1250, "stand", "worried", 1)], post=[("radio23", 1450, 760)], fx=[T("IMMUNE?", 960, 250, 120, 0.5)]),
 S("I held Biscuit's leash a little tighter. Max raised his hands. Easy, kid. I'm not taking her. Not anymore.", GAS(cam=(1.6, 1.8, 1350, 700)), a=[P_(MX, 1650, "stand", "neutral", -1, 1.1), NK(1200, "stand", "angry", 1)], post=[DG(1000, "worried", False, 1)]),
 S("That night, I woke up. The leash was cut. Biscuit was gone. And so was Max.", GAS(cam=(1.6, 1.9, 900, 750), amt=0.3), **ST(67), a=[NK(900, "sit", "shock", 1, 1.1, 960)], fx=[T("GONE", 1350, 250, 150, 0.4, "#e03131")]),
 S("Outside, I found his footprints in the mud. And next to them, little paw prints.", AUTR(cam=(1.8, 2.0, 960, 900)), post=[("prints", 400, 980, 1500, 980)], fx=[T("PAWS", 1350, 300, 110, 0.4)]),
 S("I followed them into the forest. And then I heard Biscuit barking. Not angry. A warning.", AUTR(cam=(1.0, 1.1), amt=0.5), a=[NK((300, 900), "run", "worried", 1)], fx=[T("WOOF!", 1350, 250, 130, 0.3)]),
 S("Max was surrounded. Eight zombies in a circle. And Biscuit was tied to a tree right behind him.", AUTR(cam=(1.0, 1.1), amt=0.4), a=[P_(MX, 960, "scared", "shock", 1, 1.1)], post=[DG(1250, "bark", False, -1), HD(4, 930, 0.9, 41, 1, -100, 600, 20, 1), HD(4, 930, 0.9, 42, -1, 1400, 2000, 20, 1)], fx=[T("8", 960, 250, 150, 0.3, "#e03131")]),
 S("I could run. Take Biscuit and leave him. He stole my dog. Maybe he deserved it.", AUTR(cam=(1.7, 1.9, 600, 700), amt=0.4), a=[NK(600, "think", "angry", 1)], fx=[T("LEAVE HIM?", 1350, 250, 110, 0.4)]),
 S("But I didn't. I threw a rock at an old road sign. Clang. Every zombie turned to the sound.", AUTR(cam=(1.0, 1.1), amt=0.4), shake=3, a=[NK(400, "point", "determined", 1)], post=[HD(8, 930, 0.9, 43, 1, 1300, 2100, 20, 2)], fx=[T("CLANG", 1500, 250, 140, 0.4)]),
 S("I cut Biscuit loose. Max ran with us. And for one night, the three of us were a team.", AUTR(cam=(1.0, 1.08), amt=0.35), a=[NK((800, 100), "run", "determined", -1), P_(MX, (1050, 350), "run", "shock", -1)], post=[DG((600, -100), "happy", True, -1)], fx=[T("TEAM", 1450, 250, 120, 0.5, "#c6ff3d")]),
 S("In the morning, Max was gone again. But he left a map, with a cabin marked on it. And one word. Sorry.", AUT(cam=(1.6, 1.8, 900, 700)), a=[NK(850, "stand", "shock", 1, hold="diary")], fx=[T("SORRY", 1350, 250, 130, 0.5)]),
 S("Day seventy-five. The first snow. We found the cabin, exactly where the map said.", CAB(cam=(1.0, 1.1)), **ST(75), a=[NK((300, 700), "walk", "happy", 1)], post=[DG((150, 520), "happy", True, 1)]),
 S("Firewood. Canned soup. A real bed. Biscuit slept by the fire for twelve hours straight.", CIN(cam=(1.2, 1.35, 1100, 750)), a=[NK(800, "sit", "happy", 1, 1.1, 960)], post=[DG(1200, "happy", False, -1)], fx=[T("12 HOURS", 1350, 250, 110, 0.5)]),
 S("For ten days, it was perfect. And then, on Day eighty-seven, the scratching started.", CIN(cam=(1.7, 1.9, 900, 700), amt=0.35), a=[NK(800, "sit", "shock", 1, 1.1, 960)], fx=[T("SCRATCH", 1350, 250, 120, 0.5, "#e03131")]),
 S("And that's where we are. Day eighty-seven. The door is cracking. And outside, there are at least thirty of them.", CABN(cam=(1.0, 1.1)), **ST(87), shake=3, post=[HD(16, 930, 0.85, 51, 1, -200, 700, 20, 3), HD(16, 930, 0.85, 52, -1, 1200, 2200, 20, 3)], fx=[T("30", 960, 230, 150, 0.4, "#e03131")]),
 S("Biscuit runs to the back of the cabin and scratches at the floor. There's a hatch. A root cellar. With a tunnel.", CIN(cam=(1.6, 1.8, 900, 850)), post=[DG(900, "bark", False, 1)], fx=[T("A HATCH!", 1350, 250, 120, 0.5, "#c6ff3d")]),
 S("Crash. The front door breaks. We drop into the dark, and I pull the hatch shut over our heads.", CIN(cam=(1.0, 1.15)), shake=7, post=[HD(5, 930, 1.0, 53, -1, 1300, 2100, 30, 1), ("black", 0.7)], fx=[T("CRASH", 960, 250, 150, 0.05, "#e03131")]),
 S("We crawl through the tunnel on our bellies. It comes out at the woodshed, fifty meters away.", CABN(cam=(1.3, 1.5, 400, 800), amt=0.6), a=[NK(400, "crouch", "worried", 1)], post=[DG(250, "worried", False, 1)], fx=[T("50 M", 1350, 250, 110, 0.4)]),
 S("Behind us, the zombies are tearing the cabin apart. I find an old sled in the shed, put Biscuit on it, and push.", CABN(cam=(1.0, 1.1)), shake=3, post=[HD(14, 900, 0.7, 54, 1, 500, 1300, 15, 3)], a=[NK((200, 500), "run", "determined", 1)], fx=[T("PUSH", 1450, 250, 120, 0.5)]),
 S("Down the hill. Faster and faster. The cabin lights get smaller. We made it. Again.", RIV(cam=(1.0, 1.1)), post=[("speed",)], a=[NK((-100, 1300), "crouch", "happy", 1, 1.0, 900)], fx=[T("WHOOOSH", 1350, 250, 120, 0.3)]),
 # ================= LOOP 5 — DAY 92-100
 S("Day ninety-two. The frozen river. On the other side, I can finally see the city. And the stadium.", RIV(cam=(1.0, 1.12, 1200, 600)), **ST(92), a=[NK(700, "point", "happy", 1)], post=[DG(480, "happy", False, 1)], fx=[T("THE STADIUM", 1350, 250, 110, 0.5, "#c6ff3d")]),
 S("We walk on the ice for hours. It creaks under every step.", RIV(cam=(1.2, 1.35, 900, 750)), a=[NK((400, 1000), "tiptoe", "worried", 1, 1.1, 860)], post=[DG((250, 850), "worried", False, 1, 0.7, 870)], fx=[T("creak", 1350, 250, 100, 0.4)]),
 S("Biscuit stops in the middle of the river. Ears up. And she won't move.", RIV(cam=(1.6, 1.8, 1000, 780)), post=[DG(1000, "bark", False, 1, 0.75, 870)], fx=[T("?!", 1350, 250, 130, 0.3)]),
 S("Then I see it. Shapes under the ice. Faces. Hands. Zombies, frozen in the river. Hundreds of them.", RIV(cam=(1.3, 1.5, 960, 800)), post=[("underice", 600, 800), ("underice", 1000, 860), ("underice", 1400, 780), ("eyesdark", 10, 61, 700, 920)], fx=[T("UNDER THE ICE", 960, 250, 110, 0.4, "#e03131")]),
 S("And the ice is starting to crack. Right above the frozen ones.", RIV(cam=(1.4, 1.6, 960, 800)), shake=3, post=[("crack25", 960, 820, 1.0)], fx=[T("CRACK", 1350, 250, 140, 0.4, "#e03131")]),
 S("We run. Behind us, the ice breaks open, and green hands come up out of the black water.", RIV(cam=(1.0, 1.1)), shake=5, post=[("splash25", 1500, 820), HD(4, 880, 0.8, 62, -1, 1300, 1800, 30, 1)], a=[NK((900, 250), "run", "shock", -1, 1.1, 880)], fx=[T("RUN!", 960, 250, 140, 0.3)]),
 S("We reach the other bank and I fall into the snow. Biscuit lies on top of me, keeping me warm.", RIV(cam=(1.6, 1.8, 600, 850)), a=[NK(600, "lie", "sad", 1, 1.1, 960)], post=[DG(650, "happy", False, 1, 0.75, 930)]),
 S("Day ninety-nine. One day left. The radio crackles. The soldier again.", CITY(cam=(1.3, 1.5, 900, 650)), **ST(99), a=[NK(750, "phone", "shock", 1)], post=[("radio23", 1050, 700), DG(1300, "happy", False, -1)]),
 S("Evacuation tomorrow at sunrise. Stadium roof. Humans only. No animals. I repeat. No animals.", CITY(cam=(1.7, 1.9, 1050, 650)), post=[("radio23", 1050, 700)], fx=[T("NO ANIMALS", 960, 250, 140, 0.5, "#e03131")]),
 S("I sat in the snow and looked at Biscuit. She saved my life a hundred times. And they want me to leave her?", CITY(cam=(1.5, 1.7, 900, 800)), a=[NK(800, "sit", "sad", 1, 1.1, 960)], post=[DG(1050, "sad", False, -1)]),
 S("So I made a decision. If she can't go, I don't go.", CITY(cam=(1.8, 2.0, 900, 700)), a=[NK(800, "stand", "determined", 1)], post=[DG(1050, "happy", False, -1)], fx=[T("TOGETHER", 1350, 250, 120, 0.5, "#c6ff3d")]),
 S("Day one hundred. Sunrise. We climb the stadium stairs. Rows and rows of seats. And zombies everywhere around us.", STAD(cam=(1.0, 1.1)), **ST(100), a=[NK((300, 700), "run", "determined", 1)], post=[DG((150, 520), "happy", True, 1), HD(10, 900, 0.6, 71, 1, -200, 2200, 20, 2)]),
 S("The whole city heard the helicopter coming. And every zombie in the city came with it.", STAD(cam=(1.0, 1.15)), shake=3, post=[("bigheli", 1200, 330, 0.5), HD(30, 960, 0.75, 72, 1, -300, 2300, 60, 4)], fx=[T("THUP THUP", 960, 250, 110, 0.2)]),
 S("We run up the last stairs. On the roof, two soldiers and a doctor are waiting. And the helicopter is landing.", STAD(cam=(1.0, 1.1)), post=[("bigheli", 1250, 420, 0.55, 640)], a=[P_(SOL, 1500, "stand", "determined", -1), P_(DOC, 1700, "stand", "worried", -1), NK((300, 800), "run", "happy", 1)]),
 S("A soldier steps in front of me. Humans only. The dog stays.", STAD(cam=(1.5, 1.7, 1100, 650)), a=[P_(SOL, 1250, "point", "angry", -1), NK(950, "stand", "shock", 1)], post=[DG(750, "worried", False, 1)], fx=[T("NO DOGS", 1500, 250, 120, 0.4, "#e03131")]),
 S("Then I hear a voice behind me. Wait. Let them through. It's Max.", STAD(cam=(1.3, 1.5, 700, 650)), a=[P_(MX, (100, 450), "run", "determined", 1), NK(900, "stand", "shock", -1)], fx=[T("MAX!", 1350, 250, 140, 0.5, "#c6ff3d")]),
 S("He tells the doctor: that dog was bitten on Day twenty-three. And she never turned.", STAD(cam=(1.4, 1.6, 1100, 650)), a=[P_(MX, 800, "point", "determined", 1), P_(DOC, 1350, "stand", "shock", -1)], post=[DG(1080, "happy", False, -1)], fx=[T("DAY 23", 1550, 250, 110, 0.5)]),
 S("The doctor kneels down. She looks at the scar on Biscuit's paw. Then she looks at me.", STAD(cam=(1.8, 2.0, 1100, 800)), a=[P_(DOC, 1300, "crouch", "shock", -1)], post=[DG(1080, "happy", False, 1)]),
 S("How long ago? Seventy-seven days, I say. And the doctor goes completely white.", STAD(cam=(1.6, 1.8, 1100, 650)), a=[P_(DOC, 1300, "stand", "shock", -1), NK(900, "stand", "worried", 1)], fx=[T("77 DAYS", 1550, 250, 120, 0.3)]),
 S("That's what they were really searching for. Not survivors. An animal that's immune.", STAD(cam=(1.3, 1.45, 1000, 650)), a=[P_(DOC, 1300, "point", "happy", -1)], post=[DG(1050, "happy", False, 1)], fx=[T("IMMUNE", 960, 250, 140, 0.4, "#c6ff3d")]),
 S("If Biscuit's blood can fight the virus, they can make a cure. For everyone.", STAD(cam=(1.9, 2.1, 1050, 850)), post=[DG(1050, "happy", False, 1)], fx=[T("THE CURE", 1400, 250, 140, 0.4, "#c6ff3d")]),
 S("Behind us, zombies pour onto the roof. The soldiers hold the door. Bang. Bang. Bang.", STAD(cam=(1.0, 1.1)), shake=5, post=[("bigheli", 1250, 640, 0.55), HD(16, 950, 0.85, 73, 1, -200, 700, 40, 3)], a=[P_(SOL, 900, "point", "angry", -1)], fx=[T("BANG", 960, 250, 140, 0.2), T("BANG", 1300, 400, 120, 0.5)]),
 S("The doctor grabs Biscuit. I grab the doctor. Max pushes us both into the helicopter.", STAD(cam=(1.3, 1.45, 1200, 650)), post=[("bigheli", 1250, 640, 0.55)], a=[P_(MX, 900, "point", "determined", 1), NK((700, 1050), "run", "shock", 1)], fx=[T("IN!", 1550, 250, 140, 0.3)]),
 S("And then Max turns around. And closes the door. From the outside.", STAD(cam=(1.6, 1.8, 1100, 650)), post=[("bigheli", 1250, 640, 0.55)], a=[P_(MX, 900, "stand", "sad", -1)], fx=[T("MAX?!", 1500, 250, 130, 0.4, "#e03131")]),
 S("I'm not on the list, kid, he says. Take care of your dog. And the helicopter lifts off.", STAD(cam=(1.0, 1.15, 1200, 500)), post=[("bigheli", 1250, 640, 0.55, 220), HD(12, 960, 0.85, 74, 1, -200, 600, 30, 3)], a=[P_(MX, 900, "stand", "happy", -1)]),
 S("The last thing I see is Max running for the stairs. With thirty of them right behind him.", STAD(cam=(1.0, 1.1)), a=[P_(MX, (900, 1800), "run", "determined", 1)], post=[HD(20, 960, 0.85, 75, 1, -400, 600, 120, 3)], fx=[T("MAX...", 960, 250, 120, 0.5)]),
 S("Below us, the whole city is gray. And somewhere down there, millions of people are waiting for a cure.", STAD(cam=(1.0, 1.12, 960, 700)), post=[("bigheli", 960, 300, 0.45)]),
 S("Biscuit puts her head on my knee. One hundred days. One boy. One dog.", dict(bg="helicab", tone="dusk", cam=(1.3, 1.45, 960, 700)), a=[NK(820, "sit", "happy", 1, 1.1, 960)], post=[DG(1060, "happy", False, -1)], fx=[T("100 DAYS", 1350, 250, 120, 0.5, "#ffe066")]),
 S("And she might just save the world.", STAD(cam=(1.0, 1.2, 960, 500)), post=[("bigheli", 960, 300, 0.4)], fx=[T("THE END?", 960, 820, 120, 0.5, "#ffffff")]),
 S("Would you have left the dog behind to save yourself? And do you think Max made it? Tell me in the comments.", card="question100"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
