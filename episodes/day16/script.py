# Day 16 — THREE DOSES. Dopamine loops:
# LOOP 1 (safe room): stakes — zombie scientists denting the vault door, emergency battery 20 min, Brooks has Tommy / question — chase Tommy or make the cure? / twist — the drive opens with the dog's name (BISCUIT) and shows a tracker on Brooks's helicopter: it landed at Weather Station 7, sixty miles north / hook — battery dies, someone outside turns the vault wheel.
# LOOP 2 (generator): stakes — no power = no centrifuge; Daniels is alive but dizzy / question — why won't the power come on? / twist — the generator runs in a closed basement: Daniels's headache is carbon monoxide; Niko must open the exhaust vent holding his breath / hook — lights on… and the fire alarm wakes every zombie.
# LOOP 3 (cure lab): stakes — horde coming, centrifuge needs 40 min, dog gives blood / question — will the cure work? / twist — it works on a zombie scientist (Dr. Greene wakes up asking for coffee), but there is only enough for THREE doses, and Greene says Brooks will drain Tommy at the station / hook — the fog: the helicopter will fly as soon as the ice is off.
# LOOP 4 (hovercraft): stakes — 60 miles, fog lifts in an hour / question — can we cross ice and open water? / twist — open water ahead: we expect to sink like the snowcat, but a hovercraft flies over water on air / hook — Weather Station 7, the helicopter covered in ice, rotor starting to turn.
# LOOP 5 (station): stakes — the pilot is knocking the ice off / question — where is Tommy and can we get him? / twist — Tommy is free; Brooks was bitten in the lab and is turning — the hunter begs for one dose / hook — question for comments.
from engine import FLOOR, W, H

def S(text, base=None, **sp):
    d = dict(base or {}); d.update(sp)
    return (text, d)
def T(s, x, y, size=100, dl=0.1, col="#ffe066"):
    return ("t", s, x, y, size, dl, col)
def mk(bg, vig=0.25, post=None):
    def f(**kw):
        d = dict(bg=bg, vig=vig)
        if post: d["post"] = list(post)
        if "post" in kw and post:
            kw = dict(kw); kw["post"] = list(post) + list(kw["post"])
        d.update(kw); return d
    return f
VA = mk("vault", 0.3)
LC = mk("lab_corr", 0.35)
GR = mk("genroom", 0.35)
CL = mk("centlab", 0.3)
CO = mk("coldlab", 0.3)
HD = mk("hoverdock", 0.3, [("snow", 0.4)])
FI = mk("fogice", 0.3, [("fogwash",)])
WX = mk("wxstation", 0.3, [("fogwash",)])
WR = mk("wxroom", 0.35)

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, DN, CK, HY = "guard", "soldier", "cook", "doctor"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [ZD, ZD, ZW, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]
C1 = ("clock16", "BATTERY: 20 MIN")
C2 = ("clock16", "FOG LIFTS: 1 HOUR")

MUSIC = [(None, "Night Attack"), ("The door swings open.", "Dark Hallway"), ("The alarm screams", "Night Attack"),
         ("Hayes holds the tube", "Hidden Truth"), ("The dock.", "Horror Suspense"), ("I kick open", "Night Attack")]

LINES = [
 # ================= LOOP 1 — the safe room
 S("Bang. Bang. Bang. Twenty zombie scientists are hitting the steel door of the safe room. And the door is starting to bend.", VA(cam=(1.4, 1.5, 960, 480)), shake=6, fx=[C1, T("BANG BANG", 1450, 300, 120, 0.1, "#ffffff")]),
 S("The emergency light flickers. A little screen says: battery, twenty minutes. Then total darkness.", VA(cam=(1.6, 1.8, 960, 560)), a=[(N, 960, "stand", "shock", 1)], fx=[C1, T("20 MIN", 1450, 300, 140, 0.3, "#ff6b6b")]),
 S("And somewhere in the sky, Brooks is flying away with Tommy.", VA(cam=(1.2, 1.3)), post=[("heli", 1400, 300, 0.5)], fx=[C1, T("TOMMY", 600, 300, 140, 0.3, "#e03131")]),
 S("Day sixteen.", card="title16"),
 S("Jackson punches the wall. He says: we go after him. Now. Mira says: with what? We have no helicopter, no snowcat, no radio.", VA(cam=(1.4, 1.5, 700, 640)), a=[(J, 600, "point", "angry", 1), (M, 850, "stand", "worried", -1)], fx=[C1, T("WITH WHAT?", 1400, 300, 120, 0.3)]),
 S("Hayes says: but we have the dog, the drive, and the machine. If we make the cure first, we have something Brooks wants.", VA(cam=(1.4, 1.5, 1100, 640)), post=[DOG(1350, "happy", s=0.6)], a=[(HY, 1100, "point", "determined", -1)], fx=[C1, T("THE CURE", 600, 300, 140, 0.3, "#c6ff3d")]),
 S("Chase Tommy, or make the cure? Every second we argue, the helicopter gets farther away.", VA(cam=(1.6, 1.8, 960, 560)), a=[(N, 960, "think", "worried", 1)], fx=[C1, T("?", 1400, 300, 200, 0.2)]),
 S("Then Vetrova opens a dusty laptop in the corner. She plugs in the hard drive. Password, one try. She smiles at the dog.", VA(cam=(1.4, 1.5, 1300, 640)), post=[DOG(1050, "happy", s=0.6)], a=[(V, 1300, "sit", "happy", -1)], fx=[C1, T("ONE TRY", 600, 300, 130, 0.3, "#e03131")]),
 S("She types. B. I. S. C. U. I. T. Biscuit.", VA(cam=(1.8, 2.0, 1300, 560)), a=[(V, 1300, "sit", "happy", -1)], fx=[C1, T("B-I-S-C-U-I-T", 600, 300, 100, 0.2, "#ffe066")]),
 S("The dog hears her name and her tail goes crazy. The screen turns green. Access granted.", VA(cam=(1.4, 1.5, 1100, 700)), post=[DOG(1050, "bark", s=0.6)], fx=[C1, T("ACCESS GRANTED", 600, 300, 100, 0.2, "#51cf66")]),
 S("The whole formula is there. And one more file. GenVita put a tracker on every company helicopter. Including Brooks's.", VA(cam=(1.2, 1.3, 1100, 560)), post=[("tracker", 760, 220, 520, 340, "TRACKING...")], fx=[C1, T("TRACKER!", 1500, 300, 120, 0.3, "#ff6b6b")]),
 S("A red dot is blinking sixty miles north. Weather Station Seven. It's not moving. Brooks has landed.", VA(cam=(1.6, 1.8, 1020, 400)), post=[("tracker", 760, 220, 520, 340, "WEATHER STN 7")], fx=[C1, T("60 MILES", 1500, 300, 130, 0.3, "#ff6b6b")]),
 S("Why would he stop? Mira looks out the tiny window. Thick white fog. Freezing fog. The helicopter can't fly in this.", VA(cam=(1.4, 1.5, 700, 640)), a=[(M, 700, "point", "worried", 1)], post=[("fogwash",)], fx=[C1, T("FREEZING FOG", 1400, 300, 110, 0.3, "#a5d8ff")]),
 S("So it's a deal. We make the cure while the fog holds Brooks. Then we go get Tommy. Everyone nods.", VA(cam=(1.0, 1.08)), a=[(N, 960, "stand", "determined", 1), (M, 700, "stand", "determined", 1), (J, 1200, "stand", "determined", -1)], fx=[C1, T("DEAL", 1450, 300, 140, 0.3, "#c6ff3d")]),
 S("And that's when the battery dies. Darkness. The banging stops. Then the big steel wheel on the door starts to turn. By itself.", VA(cam=(1.6, 1.8, 960, 480)), post=[("black", 0.6)], shake=4, fx=[T("SCREEECH", 1450, 300, 120, 0.2, "#ffffff")]),
 # ================= LOOP 2 — the generator
 S("The door swings open. A flashlight hits my face. And a voice says: you guys left me on the ice!", LC(cam=(1.4, 1.5, 900, 600)), post=[("flashlight", 900, 500)], a=[(DN, 900, "stand", "angry", 1)], fx=[T("WHO?!", 1400, 300, 150, 0.2)]),
 S("It's Daniels! Our driver! We counted seven in the safe room and forgot the guy who drove us across the lake.", LC(cam=(1.2, 1.3, 900, 640)), a=[(DN, 900, "wave", "happy", 1), (N, 1150, "arms_up", "happy", -1)], fx=[T("DANIELS!", 1450, 300, 130, 0.3, "#c6ff3d")]),
 S("He says the scientists ran after a noise in the basement. He made the noise. He's been trying to start the generator.", LC(cam=(1.4, 1.5, 900, 640)), a=[(DN, 900, "point", "worried", 1)], fx=[T("GENERATOR", 1450, 300, 120, 0.3, "#fab005")]),
 S("But he's pale. He rubs his head. He says: weird, I have a huge headache and I keep wanting to throw up.", LC(cam=(1.8, 2.0, 900, 560)), a=[(DN, 900, "think", "sad", 1)], fx=[T("HEADACHE", 1450, 300, 120, 0.3)]),
 S("We run down to the basement. The generator is roaring. But the lights are still off. And the room is closed. No window. No air.", GR(cam=(1.0, 1.08)), a=[(N, 400, "run", "worried", 1), (DN, 250, "walk", "sad", 1)], shake=3, fx=[T("VRRRRR", 1450, 650, 120, 0.1, "#ffffff")]),
 S("A little white box on the wall is screaming. Beep beep beep. Carbon monoxide.", GR(cam=(1.6, 1.8, 400, 400)), post=[("co", 400, 360)], fx=[T("BEEP BEEP", 1100, 300, 120, 0.1, "#e03131")]),
 S("Here's why that's scary. Carbon monoxide has no smell and no color. Generators make a lot of it. That's why you only run them outside, at least twenty feet from doors, windows and vents.", card="cofact"),
 S("Headache and sick stomach are the first signs. Daniels has both. Mira drags him upstairs into the fresh air.", GR(cam=(1.2, 1.3, 400, 640)), a=[(M, 450, "carry", "worried", -1), (DN, 300, "lie", "sad", 1, 1.0, None, F)], fx=[T("FRESH AIR!", 1400, 300, 120, 0.3)]),
 S("Someone has to open the exhaust vent up on the wall. I take one huge breath. And I hold it.", GR(cam=(1.4, 1.5, 1400, 400)), a=[(N, 1300, "breathe", "determined", -1)], fx=[T("HOLD IT", 600, 300, 130, 0.3, "#74c0fc")]),
 S("I climb the pipe. It's hot. My lungs burn. Ten seconds. Fifteen. The handle is stuck.", GR(cam=(1.6, 1.8, 1600, 300)), a=[(N, 1550, "reach", "scared", -1, 1.0, None, 520)], shake=3, fx=[T("15...", 900, 300, 150, 0.2, "#e03131")]),
 S("I kick it. Clang. The vent flips open. Cold wind rushes in. I fall off the pipe onto a pile of cardboard. Ow. But alive.", GR(cam=(1.0, 1.08)), a=[(N, 1500, "lie", "shock", -1, 1.0, None, F)], shake=8, fx=[T("CLANG!", 900, 300, 150, 0.1)]),
 S("Daniels's mistake: he forgot to flip the main switch. I flip it. Click. Every light in the lab turns on at once.", GR(cam=(1.4, 1.5, 300, 400)), a=[(N, 350, "reach", "happy", 1)], fx=[T("CLICK", 1300, 300, 140, 0.2, "#ffe066")]),
 S("And so does the fire alarm.", GR(cam=(1.8, 2.0, 960, 400)), post=[("alarm",)], a=[(N, 960, "freeze", "shock", 1)], shake=4, fx=[T("WEE-OOO", 1450, 300, 130, 0.1, "#e03131")]),
 # ================= LOOP 3 — the cure
 S("The alarm screams through every hallway. And every zombie scientist in the building turns toward the sound. Toward us.", LC(cam=(1.0, 1.08)), post=[("alarm",)], a=HORDE([1100, 1300, 1500, 1700]), shake=3, fx=[T("WEE-OOO", 500, 300, 130, 0.1, "#e03131")]),
 S("Hayes yells: centrifuge room, go! He needs forty minutes. Jackson and Ortiz push lab carts against the door.", CL(cam=(1.0, 1.08)), post=[("alarm",)], a=[(J, 300, "reach", "determined", -1), (CK, 500, "reach", "determined", -1), (HY, 1000, "point", "worried", -1)], fx=[("clock16", "CURE: 40 MIN"), T("40 MIN", 1500, 650, 120, 0.3, "#ff6b6b")]),
 S("Then the hard part. Hayes needs blood from Biscuit. A lot of it. She looks at me with big brown eyes.", CL(cam=(1.4, 1.5, 800, 700)), post=[DOG(800, "scared", s=0.7)], a=[(HY, 1050, "crouch", "sad", -1)], fx=[("clock16", "CURE: 40 MIN"), T("BRAVE GIRL", 1450, 300, 110, 0.3)]),
 S("I hold her head and whisper: good girl. She doesn't even whimper. Ortiz gives her a pancake. Best trade ever.", CL(cam=(1.6, 1.8, 800, 700)), post=[DOG(800, "happy", s=0.7)], a=[(N, 650, "hug", "sad", 1), (CK, 950, "reach", "happy", -1)], fx=[("clock16", "CURE: 40 MIN"), T("PANCAKE", 1450, 300, 120, 0.3, "#ffe066")]),
 S("The tubes go in the machine. The lid closes. It starts spinning so fast it hums like a jet.", CL(cam=(1.6, 1.8, 970, 470)), post=[("spin", 970, 430)], fx=[("clock16", "CURE: 40 MIN"), T("WHIRRRR", 1450, 300, 120, 0.1, "#ffffff")]),
 S("Why spin blood? Because blood is not one thing. When you spin it, the heavy red cells sink to the bottom. On top you get yellow plasma, about fifty-five percent of your blood.", card="plasmafact"),
 S("And the plasma is where the antibodies swim. That's the part that fights the virus. That's our cure.", card="plasmafact"),
 S("Thud. Thud. The zombies hit the lab door. The carts slide back an inch. Then another inch.", CL(cam=(1.2, 1.3, 400, 640)), a=[(J, 350, "reach", "scared", -1), (CK, 520, "reach", "scared", -1)], shake=6, fx=[("clock16", "CURE: 22 MIN"), T("THUD!", 1400, 300, 150, 0.1)]),
 S("We won't last twenty minutes. Unless they go somewhere else. Ortiz grabs her metal pancake tray. She hands me a spoon.", CL(cam=(1.4, 1.5, 600, 640)), a=[(CK, 600, "reach", "determined", 1), (N, 800, "stand", "worried", -1)], fx=[("clock16", "CURE: 22 MIN"), T("A SPOON?", 1400, 300, 120, 0.3)]),
 S("I go out the back door into the cold room. Minus twenty. And I bang the tray like a drum. Dang dang dang!", CO(cam=(1.0, 1.08)), a=[(N, 960, "arms_up", "determined", 1)], shake=3, fx=[T("DANG DANG!", 1450, 650, 120, 0.1, "#ffe066")]),
 S("Here they come. Lab coats. Green faces. I run around the shelves, and they follow me in, one after another.", CO(cam=(1.0, 1.08)), a=[(N, (1500, 300), "run", "scared", -1)] + HORDE([1300, 1500, 1700], f=-1), fx=[T("RUN!", 600, 300, 150, 0.2)]),
 S("I jump out the door. Jackson slams it. Click. Twenty zombies, locked in a freezer. They get slower and slower.", LC(cam=(1.2, 1.3, 900, 640)), a=[(J, 900, "reach", "happy", 1), (N, 1150, "lie", "happy", -1, 1.0, None, F)], fx=[T("LOCKED!", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Hayes holds the tube up to the light. Golden. Shining. He says: we have to test it. On one of them.", CL(cam=(1.6, 1.8, 1000, 500)), post=[("vials", 1000, 560, 1)], a=[(HY, 1200, "point", "determined", -1)], fx=[T("TEST IT", 600, 300, 130, 0.3)]),
 S("We tied one scientist to a chair with tape. His badge says Doctor Greene. He snaps at Hayes's fingers. Hayes injects the cure.", CL(cam=(1.4, 1.5, 800, 640)), a=[(ZD, 800, "sit", "angry", 1), (HY, 1050, "reach", "scared", -1)], shake=3, fx=[T("SNAP!", 1450, 300, 130, 0.1)]),
 S("Nothing. Ten seconds. Nothing. Thirty seconds. Mira looks away. It didn't work.", CL(cam=(1.6, 1.8, 800, 600)), a=[(ZD, 800, "sit", "neutral", 1)], fx=[T("...", 1450, 300, 160, 0.4)]),
 S("Then Doctor Greene blinks. His eyes go from red to brown. He coughs and says: is there any coffee?", CL(cam=(1.8, 2.0, 800, 560)), a=[(ZD, 800, "sit", "happy", 1)], fx=[T("COFFEE?", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("We scream. Ortiz hugs Hayes. Jackson hugs the dog. The cure works. It actually works!", CL(cam=(1.0, 1.08)), post=[DOG(400, "bark", s=0.6)], a=[(CK, 900, "hug", "happy", 1), (HY, 1050, "hug", "happy", -1), (J, 500, "arms_up", "happy", 1)], fx=[T("IT WORKS!", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("But Hayes counts the tubes. Three. Only three doses. Biscuit can't give more blood for weeks.", CL(cam=(1.6, 1.8, 1000, 520)), post=[("vials", 1000, 560, 3)], fx=[T("3 DOSES", 1450, 300, 140, 0.3, "#ffe066")]),
 S("Greene grabs my sleeve. He says: Brooks has a lab at Station Seven. He'll take the boy's blood again and again. The boy won't survive the week.", CL(cam=(1.6, 1.8, 800, 560)), a=[(ZD, 800, "sit", "worried", 1)], fx=[T("THE WEEK", 1450, 300, 130, 0.3, "#e03131")]),
 S("And the fog report on the screen says: clearing in one hour. One hour, and Brooks takes off forever.", CL(cam=(1.4, 1.5, 1560, 340)), post=[("tracker", 1360, 210, 400, 260, "FOG: 1 HOUR")], fx=[C2, T("1 HOUR", 700, 300, 140, 0.3, "#ff6b6b")]),
 # ================= LOOP 4 — the hovercraft
 S("The dock. Greene told us about it. GenVita's yellow hovercraft. A boat that floats on a cushion of air.", HD(cam=(1.0, 1.08)), post=[("hover", 1300, F, 0.8, -1)], fx=[C2, T("HOVERCRAFT", 700, 300, 120, 0.3, "#ffd43b")]),
 S("Me, Mira, Jackson, Daniels, still a little green, and Biscuit. Three doses in Mira's pocket. Hayes and Ortiz stay to protect the lab.", HD(cam=(1.2, 1.3, 1100, 700)), post=[("hover", 1300, F, 0.8, -1), DOG(700, "happy", s=0.6)], a=[(M, 500, "stand", "determined", 1), (DN, 900, "stand", "sad", 1)], fx=[C2, T("3 DOSES", 600, 300, 120, 0.3, "#ffe066")]),
 S("Daniels starts the big fan. Vrooom. The hovercraft rises off the ice like a giant angry vacuum cleaner.", HD(cam=(1.0, 1.08)), post=[("hover", (1300, 1700), F, 0.8, -1)], shake=4, fx=[C2, T("VROOOM", 700, 300, 140, 0.1, "#ffffff")]),
 S("We fly across the frozen lake. Forty miles an hour. Snow blasting behind us. Fifty miles to go.", FI(cam=(1.0, 1.08)), post=[("hover", (300, 1500), 900, 0.6, 1)], fx=[C2, T("50 MILES", 1500, 300, 120, 0.3)]),
 S("Then Jackson points ahead. Black water. A long open crack in the lake, wide as a highway. No ice at all.", FI(cam=(1.2, 1.3, 900, 900)), post=[("hover", 400, 900, 0.6, 1)], a=[(J, 1500, "point", "scared", -1)], fx=[C2, T("OPEN WATER", 1300, 300, 110, 0.3, "#364fc7")]),
 S("I remember the snowcat sinking. Black water swallowing it. I grab Biscuit and close my eyes.", FI(cam=(1.6, 1.8, 900, 800)), post=[DOG(950, "scared", s=0.6)], a=[(N, 800, "hug", "scared", 1)], fx=[C2, T("NOOO", 1400, 300, 140, 0.2, "#e03131")]),
 S("Splash? No splash. Daniels laughs. The hovercraft just slides over the water like it's a parking lot. It rides on air. It doesn't care.", FI(cam=(1.0, 1.08)), post=[("hover", (500, 1400), 940, 0.6, 1)], fx=[C2, T("NO SPLASH!", 1450, 300, 120, 0.3, "#c6ff3d")]),
 S("Twenty miles. Ten. The fog gets thinner. I can see the sun now. A pale white circle. That's bad.", FI(cam=(1.0, 1.08)), post=[("hover", (300, 1300), 900, 0.6, 1)], fx=[("clock16", "FOG LIFTS: 10 MIN"), T("10 MILES", 1500, 300, 120, 0.3)]),
 S("Weather Station Seven. A white radar dome. And next to it, the white helicopter, covered in ice like a frozen cake.", WX(cam=(1.0, 1.08)), post=[("iceheli", 650, 720, 1.5, 1.0, 0)], fx=[("clock16", "FOG LIFTS: 10 MIN"), T("STATION 7", 1450, 200, 110, 0.3)]),
 S("Why is it still here? Because ice on the blades kills lift. Freezing fog coats them, they get heavy and lose their shape. Most helicopters aren't allowed to fly into icing at all.", card="icingfact"),
 S("The pilot is on the roof of the helicopter, smashing the ice off the blades with a hammer. Crack. Crack. Almost done.", WX(cam=(1.4, 1.5, 700, 600)), post=[("iceheli", 650, 720, 1.5, 0.4, 0)], a=[(B, 650, "reach", "angry", 1, 0.8, None, 560)], fx=[("clock16", "FOG LIFTS: 5 MIN"), T("CRACK CRACK", 1450, 300, 110, 0.1, "#ffffff")]),
 S("He jumps in. The engine whines. The rotor starts to turn. Slowly. Then faster.", WX(cam=(1.2, 1.3, 700, 600)), post=[("iceheli", 650, 720, 1.5, 0.0, 6)], shake=3, fx=[("clock16", "FOG LIFTS: 2 MIN"), T("WHUP WHUP", 1450, 300, 120, 0.1)]),
 # ================= LOOP 5 — the station
 S("I kick open the station door. Mira runs for the helicopter. Daniels goes after the pilot. Jackson and I search for Tommy.", WR(cam=(1.0, 1.08)), a=[(N, 500, "run", "determined", 1), (J, 300, "run", "determined", 1)], shake=4, fx=[T("BAM!", 1450, 300, 150, 0.1)]),
 S("Radio room. Empty. A chair with cut ropes. A blood bag on the desk, half full. My stomach turns.", WR(cam=(1.4, 1.5, 500, 600)), a=[(N, 900, "stand", "shock", 1)], fx=[T("EMPTY", 1450, 300, 130, 0.3, "#e03131")]),
 S("Then a voice from the ceiling. Psst. Niko. Up here. It's Tommy. Inside an air vent. Grinning.", WR(cam=(1.3, 1.4, 960, 450)), a=[(TM, 960, "wave", "happy", 1, 0.8, None, 520)], fx=[T("TOMMY!", 1450, 300, 150, 0.2, "#c6ff3d")]),
 S("He says: I watched you do the vent thing. I learned. He drops down and hugs me so hard my back cracks.", WR(cam=(1.2, 1.3, 960, 640)), a=[(TM, 900, "hug", "happy", 1), (N, 1050, "hug", "happy", -1)], fx=[T("HUG!", 1450, 300, 140, 0.3, "#ffe066")]),
 S("Outside, the rotor stops. Daniels has the pilot face down in the snow. Mira has the keys. We won.", WX(cam=(1.0, 1.08)), post=[("iceheli", 650, 720, 1.5, 0.0, 0)], a=[(DN, 1200, "crouch", "angry", 1), (M, 1450, "arms_up", "happy", -1)], fx=[T("WE WON", 1450, 200, 130, 0.3, "#c6ff3d")]),
 S("Then why is Tommy shaking? He points at the corner. He whispers: it's not me Brooks wanted to hide from.", WR(cam=(1.4, 1.5, 900, 640)), a=[(TM, 900, "point", "scared", -1)], fx=[T("WHAT?", 1450, 300, 140, 0.2)]),
 S("Brooks is sitting on the floor in the dark. His sleeve is torn. A bite on his arm. From the lab. From one of his own scientists.", WR(cam=(1.4, 1.5, 600, 640)), a=[(B, 600, "sit", "sad", 1)], fx=[T("BITTEN", 1300, 300, 140, 0.3, "#e03131")]),
 S("His skin is going gray. His eyes are going red. The man who hunted us for five days is turning into the thing he created.", WR(cam=(1.8, 2.0, 600, 600)), a=[(B, 600, "sit", "sad", 1)], fx=[T("TURNING", 1300, 300, 140, 0.3, "#8ce99a")]),
 S("He looks at Mira's pocket. He knows. He says: please. One dose. I'll tell you everything. Who else knows about the cure. Where the other labs are.", WR(cam=(1.4, 1.5, 700, 600)), a=[(B, 500, "reach", "sad", 1), (M, 900, "stand", "worried", -1)], post=[("vials", 800, 560, 3)], fx=[T("PLEASE", 1350, 300, 140, 0.3)]),
 S("Three doses. Daniels still feels sick. There's a whole world out there. And the man who took Tommy is begging for one.", WR(cam=(1.0, 1.08)), post=[("vials", 960, 400, 3)], a=[(N, 960, "think", "worried", 1)], fx=[T("3 DOSES", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Do we give Brooks a dose? Leave him here? Or lock him up and decide later? What would you do? Write it in the comments.", card="question16"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
