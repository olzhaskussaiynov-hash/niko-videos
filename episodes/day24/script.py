# Day 24 — THE RACE BACK. Owner rule 16.12: zombies in EVERY scene, chases through hordes, biggest zombie moment first.
# LOOP 1 (the showroom): stakes — Kane's helicopter is flying to the dam for the real 120 doses, 15 minutes, Jackson/Daniels/Biscuit on the roof;
#   we're in a shoe van in a town of zombies / question — can a shoe van beat a helicopter? / twist — main street blocked by a school bus,
#   Caleb drives THROUGH a car dealership's glass front and out the back lot (tempered glass fact)
#   / hook — something moves in the back of the van among the shoe boxes: a zombie grabs Vetrova's ankle.
# LOOP 2 (the tunnel): stakes — highway tunnel jammed with cars and zombies, the van can't pass / question — go in on foot in the dark?
#   / twist — Tommy sees the green EXIT doors: a safe emergency gallery beside the tunnel (≤500 m between exits); but exit 2 is chained shut,
#   zombies behind us / hook — a truck horn outside: beep-beep-beeeep — Caleb freezes: "That's my mom."
# LOOP 3 (Ruth's truck): stakes — Ruth smashes the chained door, reunion; Kane already landed, friends out of flares
#   / question — how do we get onto a dam road packed with zombies? / twist — Niko's idea: drop Ruth's logs on the slope, they roll
#   down the crest road like a bowling ball; radio — Biscuit recognizes Tommy's voice and barks (dog voice study) — they're alive
#   / hook — Jackson on the radio: "Kane's men are carrying two crates out of the machine room."
# LOOP 4 (two crates): stakes — the real doses / question — who gets them? / twist — Jackson, Daniels and Biscuit come down the stairs
#   with the roof zombies behind them; fight; Kane escapes on the roof with ONE crate (60), we keep the other (60);
#   Jackson saved Biscuit and is bitten / hook — Kane on the radio: trade the dog for her 60; Jackson's veins turn green. Question.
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
STR = mk("street23", 0.3)
DL = mk("dealer24", 0.25, post=[("horde", 6, 900, 0.6, 41, -1, 1500, 2400, 30, 1)])
CG = mk("cargo24", 0.35)
TN = mk("tunnel24", 0.35, post=[("eyesdark", 30, 24, 380, 760)])
SV = mk("service24", 0.35)
RR = mk("riverroad24", 0.3)
DC = mk("damcrest", 0.3)
MR = mk("machroom", 0.35)
RF = mk("roofpad", 0.3)
GL = mk("gallery", 0.35)

N, TM, J, DN = "niko", "tema", "palych", "soldier"
KN, CB, VT, RU, GV, Z, ZW, ZG = "kane", "caleb", "vetrova", "ruth", "gv", "zombie", "zwoman", "zguard"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def H_(n, y=F, s=0.8, seed=1, f=-1, x0=-200, x1=2100, sp=40, rows=2):
    return ("horde", n, y, s, seed, f, x0, x1, sp, rows)
def VAN(x, x_to=None, s=0.85, y=960, lights=True, tilt=0):
    return ("van", x, y, s, x_to, lights, tilt)
def HELI(x, y, s=0.6, rise=None):
    return ("bigheli", x, y, s, rise) if rise is not None else ("bigheli", x, y, s)

MUSIC = [(None, "Night Attack"), ("Then I hear it", "Hidden Truth"), ("The tunnel swallows", "Dark Hallway"),
         ("Beep-beep-beeeep", "Night Attack"), ("The machine room smells", "Horror Suspense"), ("Then the radio on my belt", "Horror Mytery")]

LINES = [
 # ================= FLASH-FORWARD
 S("Kane's helicopter is landing on the dam. In fifteen minutes she'll have the real cure. And I'm six miles away, in a van full of shoes.", STR(cam=(1.0, 1.15, 960, 520)), pre=[HELI(1500, 260, 0.45)], post=[VAN(300, 900), H_(26, 900, 0.65, 3, 1, -300, 2200, 40, 3)], shake=3, fx=[T("15 MIN", 1450, 600, 120, 0.15, "#e03131")]),
 S("Between me and the dam there are five hundred zombies. And every single one just heard our engine.", STR(cam=(1.3, 1.5, 960, 760)), post=[H_(30, 920, 0.75, 4, -1, -300, 2300, 30, 3), ("eyesdark", 40, 5, 640, 1000)], shake=4, fx=[T("500", 1450, 300, 150, 0.1, "#e03131")]),
 S("Day twenty-four.", card="title24"),
 S("Caleb floors it down main street. Snow, broken windows, and zombies stepping off the sidewalks right into our lights.", STR(cam=(1.1, 1.25, 900, 700)), post=[VAN(100, 1300), H_(16, 900, 0.7, 6, -1, 700, 2300, 30, 2)], shake=4, fx=[T("GO GO GO", 1450, 250, 110, 0.15)]),
 S("Tommy, the kid with the cure in his blood, is pale in the passenger seat. Professor Vetrova holds the radio in the back.", CG(cam=(1.2, 1.35, 800, 600)), a=[(TM, 820, "sit", "sleepy", 1, 0.85, None, 760), (VT, 1100, "sit", "worried", -1, 0.85, None, 760)], post=[("radio23", 1300, 700)], fx=[T("THE CURE", 1450, 250, 100, 0.2, "#c6ff3d")]),
 S("Somewhere on that dam roof are Jackson, Daniels and Biscuit, our dog. No flares left. And Kane is flying right over their heads.", RF(cam=(1.0, 1.12)), pre=[HELI(1600, 160, 0.4)], post=[DOG(1600, "scared", False, 0.6), H_(12, F, 0.75, 7, 1, -400, 700, 20, 2)], a=[(J, 1250, "point", "angry", -1), (DN, 1420, "stand", "scared", -1)], shake=2, fx=[T("NO FLARES", 1450, 600, 100, 0.2, "#e03131")]),
 S("Can a shoe van beat a helicopter? I'm about to find out.", STR(cam=(1.4, 1.6, 900, 700)), post=[VAN(300, 1000), H_(14, 900, 0.7, 8, -1, 900, 2300, 40, 2)], fx=[T("VS", 1450, 300, 150, 0.1, "#ffe066")]),
 S("Then I hear it. Brakes. Caleb stands on them. In front of us, a yellow school bus lies on its side, blocking the whole street.", STR(cam=(1.2, 1.35, 1100, 760)), post=[("barrier", 1300, 900, False), VAN(600, None, 0.85, 960, True, 0.05), H_(10, 900, 0.7, 9, -1, 1300, 2300, 30, 2)], shake=6, fx=[T("BLOCKED", 1450, 250, 120, 0.1, "#e03131")]),
 S("And the bus is full. Faces pressed against every window. Hands slapping the glass. Then the emergency door bangs open.", STR(cam=(1.6, 1.8, 1300, 700)), post=[H_(14, 900, 0.8, 10, -1, 1100, 2300, 20, 2), ("eyesdark", 30, 11, 600, 900)], shake=5, fx=[T("BANG", 1450, 250, 140, 0.1)]),
 S("Behind us, the street is filling up too. Front blocked. Back blocked. Caleb looks left, at a car dealership with a giant glass window.", STR(cam=(1.1, 1.25, 700, 700)), post=[VAN(700), H_(24, 900, 0.7, 12, 1, -300, 600, 30, 2), H_(10, 900, 0.7, 13, -1, 1300, 2300, 30, 2)], fx=[T("TRAPPED", 1450, 250, 120, 0.15, "#e03131")]),
 S("He says: everybody hold on to something. And he turns the wheel straight at the glass.", DL(cam=(1.0, 1.1)), post=[VAN(-300, 400)], shake=5, fx=[T("HOLD ON", 1450, 300, 120, 0.1, "#ffe066")]),
 S("Crash! The whole window explodes into a cloud of tiny glittering cubes. We bounce over the carpet between the shiny new cars.", DL(cam=(1.2, 1.35, 900, 600)), post=[("glassburst", 700, 500), VAN(300, 1200)], shake=8, fx=[T("CRASH", 1450, 250, 150, 0.1, "#ffe066")]),
 S("Nobody gets cut. Because car side windows and store fronts like this are often tempered glass. It breaks into small blunt cubes, not long sharp knives.", card="glassfact"),
 S("Windshields are different. Two sheets glued to a plastic layer, so they crack but stay in one piece. That's why our windshield is still in front of my face.", card="glassfact"),
 S("We smash out through the back door of the showroom, into the parking lot, and onto the road out of town. Behind us, the bus zombies are tripping over the glass.", DL(cam=(1.0, 1.12)), post=[VAN(400, 1900), H_(18, 900, 0.7, 14, 1, -400, 900, 50, 2)], shake=4, fx=[T("WE'RE OUT", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("I let out a breath. And then, behind me, in the back of the van, something moves between the shoe boxes.", CG(cam=(1.4, 1.6, 960, 600)), post=[("eyesdark", 6, 15, 450, 800)], fx=[T("...", 1450, 300, 150, 0.4)]),
 S("A cold gray hand comes out from under a pile of boxes and grabs Vetrova by the ankle. A zombie. It has been riding with us since the garage.", CG(cam=(1.3, 1.5, 960, 700)), a=[(VT, 800, "scared", "shock", 1), (Z, 1150, "reach", "angry", -1, 0.85, None, 820)], shake=6, fx=[T("GRAB", 1450, 250, 140, 0.1, "#e03131")]),
 S("I throw the only thing I have. Shoe boxes. One, two, ten of them. Sneakers fly everywhere. The zombie doesn't even blink.", CG(cam=(1.2, 1.35, 960, 600)), post=[("boxes", 900, 600)], a=[(N, 600, "point", "angry", 1), (Z, 1150, "reach", "angry", -1, 0.85, None, 820)], shake=4, fx=[T("BOXES", 1450, 250, 120, 0.15)]),
 S("Tommy kicks the back doors open. Cold wind roars in. I put my pink rain boot on the zombie's chest and push. It rolls out onto the highway.", CG(cam=(1.1, 1.25, 960, 600)), a=[(N, 700, "reach", "determined", 1), (TM, 450, "point", "determined", 1)], post=[("boot", 1000, 720)], shake=6, fx=[T("BYE", 1450, 250, 140, 0.1, "#c6ff3d")]),
 # ================= LOOP 2 — the tunnel
 S("Vetrova is shaking, but she's okay. Caleb points ahead. The highway goes into a mountain. A long tunnel. And the lights inside are flickering.", RR(cam=(1.0, 1.12)), post=[VAN(200, 700), H_(8, 900, 0.6, 16, -1, 1300, 2300, 20, 1)], fx=[T("TUNNEL", 1450, 600, 110, 0.2)]),
 S("The tunnel swallows our headlights. Two hundred yards in, we stop. Cars. Bumper to bumper, doors open, abandoned. The road is full.", TN(cam=(1.0, 1.12)), post=[VAN(300), H_(10, 900, 0.6, 17, -1, 1000, 2300, 20, 2)], fx=[T("JAMMED", 1450, 250, 120, 0.2, "#e03131")]),
 S("Then the dark between the cars starts to move. Red eyes. Dozens. They were sitting in their cars, and now they're getting out.", TN(cam=(1.3, 1.5, 1200, 600)), post=[H_(20, 900, 0.7, 18, -1, 600, 2300, 20, 3)], shake=3, fx=[T("RED EYES", 1450, 250, 110, 0.2, "#e03131")]),
 S("We can't drive forward. We can't turn around in here. And Kane's clock is still ticking. Twelve minutes.", TN(cam=(1.5, 1.7, 700, 700)), post=[VAN(500), H_(16, 900, 0.75, 19, -1, 900, 2300, 30, 2)], fx=[T("12 MIN", 1450, 250, 130, 0.15, "#e03131")]),
 S("Tommy grabs my arm and points at the wall. A green glowing door. A sign that says EXIT, with an arrow.", TN(cam=(1.4, 1.6, 400, 500)), post=[("exitsign", 410, 760)], a=[(TM, 700, "point", "determined", -1)], fx=[T("EXIT", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("Long road tunnels have emergency exits. Green doors into a safe passage next to the road, so people can escape on foot from a fire or a crash.", card="tunnelfact"),
 S("In Europe the rule is no more than five hundred meters between two exits. Tommy says: so if this one's bad, the next one is close.", card="tunnelfact"),
 S("We grab everything we need, which is Tommy and Vetrova, and run for the green door. Caleb holds it open. The zombies are ten steps behind.", TN(cam=(1.1, 1.25, 600, 700)), post=[("exitsign", 410, 760), H_(14, 900, 0.75, 20, -1, 900, 2300, 70, 2)], a=[(N, 700, "run", "scared", -1), (TM, 900, "run", "scared", -1), (CB, 450, "reach", "determined", 1)], shake=4, fx=[T("RUN", 1450, 250, 150, 0.1)]),
 S("Slam. The door shuts behind us. We're in a narrow concrete hallway with green lights. Quiet. Clean. Safe. For about three seconds.", SV(cam=(1.0, 1.1)), a=[(N, 800, "breathe", "worried", 1), (TM, 1000, "breathe", "sleepy", -1), (CB, 1200, "stand", "determined", -1), (VT, 650, "breathe", "worried", 1)], fx=[T("SLAM", 1450, 250, 140, 0.1)]),
 S("Then the door starts shaking. Bang. Bang. Bang. They don't have to find the handle. There are enough of them to just push.", SV(cam=(1.4, 1.6, 960, 600)), post=[("eyesdark", 10, 21, 500, 700)], shake=6, fx=[T("BANG BANG", 1450, 250, 120, 0.1, "#e03131")]),
 S("We run. Five hundred meters to exit two. My pink boot squeaks on the concrete with every step. Tommy is slowing down.", SV(cam=(1.0, 1.15)), a=[(N, (300, 900), "run", "scared", 1), (TM, (100, 700), "run", "sleepy", 1), (CB, (500, 1100), "run", "determined", 1)], shake=2, fx=[T("500 m", 1450, 250, 130, 0.15)]),
 S("Behind us, a crash. The first door gives up. Footsteps fill the hallway, fast and wet and getting closer.", SV(cam=(1.3, 1.5, 960, 600)), post=[H_(12, 900, 0.7, 22, 1, -600, 400, 60, 2)], shake=5, fx=[T("THEY'RE IN", 1450, 250, 110, 0.15, "#e03131")]),
 S("Caleb picks Tommy up and carries him. We reach exit two. I hit the push bar. It doesn't move. Through the little window I see why. A chain. A padlock.", SV(cam=(1.6, 1.8, 960, 520)), post=[("chain24", 960, 560)], a=[(CB, 700, "carry", "determined", 1), (N, 1000, "reach", "shock", 1)], shake=4, fx=[T("LOCKED", 1450, 250, 130, 0.1, "#e03131")]),
 S("Somebody chained the outside. Maybe to keep the zombies in. Now it keeps us in. With them.", SV(cam=(1.2, 1.35, 700, 700)), post=[H_(16, 900, 0.75, 23, 1, -500, 500, 60, 2)], a=[(N, 1000, "scared", "shock", -1), (VT, 1200, "scared", "scared", -1)], shake=3, fx=[T("TRAPPED", 1450, 250, 120, 0.15, "#e03131")]),
 S("Beep-beep-beeeep. A truck horn. Right outside the door. Caleb freezes. His face goes white. He whispers: that's my mom's horn.", SV(cam=(1.7, 1.9, 1100, 600)), a=[(CB, 1100, "freeze", "shock", -1)], fx=[T("BEEP BEEP", 1450, 250, 120, 0.15, "#ffe066")]),
 # ================= LOOP 3 — Ruth
 S("Something huge hits the door from outside. Once. Twice. The chain snaps, the door flies open, and there's a red logging truck backing up in the snow.", RR(cam=(1.1, 1.25, 900, 700)), post=[("logtruck24", 400, 600, 900, 0.9, True)], shake=8, fx=[T("CRASH", 1450, 250, 140, 0.1)]),
 S("Ruth leans out of the window. Gray bun, big coat, shotgun on the seat. She looks at Caleb, and for one second nobody says anything.", RR(cam=(1.5, 1.7, 700, 600)), post=[("logtruck24", 600, 600, 900, 0.9, True)], a=[(RU, 1150, "stand", "shock", 1), (CB, 1500, "stand", "shock", -1)], fx=[T("MOM?", 1450, 250, 140, 0.2, "#ffe066")]),
 S("Then Caleb runs and hugs her so hard her hat falls off. She's crying and yelling at him at the same time. Get in the truck. Everybody, in the truck!", RR(cam=(1.3, 1.45, 900, 650)), post=[("logtruck24", 600, 600, 900, 0.9, True), H_(10, 900, 0.7, 25, 1, -500, 300, 60, 2)], a=[(RU, 900, "hug", "happy", 1), (CB, 1020, "hug", "happy", -1)], fx=[T("GET IN", 1450, 250, 120, 0.15)]),
 S("We pile in as the tunnel zombies spill out of the door behind us. Ruth pulls away. A hand slaps the tailgate and slides off.", RR(cam=(1.0, 1.12)), post=[("logtruck24", 600, 1500, 900, 0.9, True), H_(16, 900, 0.75, 26, 1, -500, 500, 70, 2)], shake=4, fx=[T("GO", 1450, 250, 150, 0.1)]),
 S("Ruth says she waited by the dam all night. And then she says the bad part. Kane landed five minutes ago. Two men with her. They went straight inside.", RR(cam=(1.2, 1.35, 1400, 400)), pre=[HELI(1450, 200, 0.3)], post=[("logtruck24", 700, 900, 900, 0.85, True)], fx=[T("SHE LANDED", 1450, 600, 110, 0.15, "#e03131")]),
 S("And the road onto the dam? Ruth shakes her head. It's packed. Wall to wall. The whole spillway town came up to watch the helicopter.", DC(cam=(1.0, 1.12)), post=[H_(34, 900, 0.7, 27, -1, -300, 2300, 30, 3), ("eyesdark", 40, 28, 600, 1000)], fx=[T("WALL TO WALL", 1450, 250, 100, 0.15, "#e03131")]),
 S("A truck can't push through that many. They'd climb right over the hood. I look back at the logs on the trailer. Ten huge round logs. And the road slopes down.", RR(cam=(1.4, 1.6, 600, 700)), post=[("logtruck24", 700, 700, 900, 0.95, True)], a=[(N, 1200, "think", "determined", -1)], fx=[T("IDEA", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("Ruth gets it before I finish. She stops at the top of the slope, pulls a lever, and the chains holding the logs fall away.", RR(cam=(1.3, 1.5, 700, 700)), post=[("logtruck24", 700, 700, 900, 0.95, True)], a=[(RU, 1150, "reach", "determined", -1)], shake=3, fx=[T("CLANK", 1450, 250, 140, 0.1)]),
 S("The logs roll. Slowly at first. Then faster. Then like a giant bowling ball made of trees, straight down the dam road.", DC(cam=(1.0, 1.12)), post=[("rolllogs", -400, 1500, 880), H_(24, 900, 0.7, 29, -1, 600, 2300, 30, 3)], shake=7, fx=[T("STRIKE", 1450, 250, 150, 0.1, "#ffe066")]),
 S("Zombies go down like pins. Twenty. Fifty. The logs keep going until the road is a clean path between two piles of twitching arms.", DC(cam=(1.2, 1.35, 900, 700)), post=[("rolllogs", 400, 2400, 880), H_(14, 980, 0.7, 30, -1, -300, 2300, 0, 1)], shake=5, fx=[T("PATH", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("Then the radio in Vetrova's hand crackles. Static. Wind. And then a sound that makes Tommy sit up. A bark. Biscuit.", CG(cam=(1.5, 1.7, 960, 600)), post=[("radio23", 960, 700)], a=[(TM, 700, "sit", "shock", 1, 0.85, None, 760)], fx=[T("WOOF", 1450, 250, 140, 0.15, "#ffe066")]),
 S("Tommy grabs the radio and says: Biscuit, it's me. And on the other end, the barking goes crazy. Happy, high, nonstop.", RF(cam=(1.3, 1.5, 1500, 700)), post=[DOG(1500, "happy", False, 0.75), ("radio23", 1250, 760), H_(10, F, 0.75, 31, 1, -400, 600, 20, 2)], fx=[T("IT'S ME", 1450, 250, 120, 0.15)]),
 S("That's real. Scientists tested it. Dogs had to find their owner, hidden behind a screen, using only the voice. They picked right in eighty-two percent of tries.", card="voicefact"),
 S("No smell, no face. Just the voice. Biscuit knows Tommy through a crackly radio. Which means she's alive. Which means they're alive.", card="voicefact"),
 S("Then Jackson's voice cuts in, out of breath. Niko, listen. Kane's men just came out of the machine room. They're carrying two crates.", RF(cam=(1.4, 1.6, 1300, 650)), post=[DOG(1600, "scared", False, 0.65), H_(14, F, 0.8, 32, 1, -400, 800, 40, 2)], a=[(J, 1300, "phone", "angry", -1)], shake=3, fx=[T("2 CRATES", 1450, 250, 120, 0.15, "#e03131")]),
 # ================= LOOP 4 — two crates
 S("We don't wait. Ruth drives down the clean path. Caleb, Tommy and I jump out at the spillway door and run inside the dam.", GL(cam=(1.0, 1.12)), a=[(N, (200, 900), "run", "determined", 1), (TM, (0, 700), "run", "sleepy", 1), (CB, (400, 1100), "run", "determined", 1)], post=[H_(8, 900, 0.65, 33, 1, -600, 100, 60, 1)], shake=2, fx=[T("INSIDE", 1450, 250, 120, 0.15)]),
 S("Up the stairs. Two at a time. Tommy is gasping. I'm wearing one sneaker and one pink rain boot, and both of them are soaked.", GL(cam=(1.3, 1.5, 900, 600)), a=[(N, 900, "run", "scared", 1), (TM, 700, "run", "sleepy", 1)], fx=[T("UP", 1450, 250, 150, 0.1)]),
 S("The machine room smells like burnt wires. The big glass tanks are dark. And in the middle stands Kane, with a bandage on the wrist Tommy bit.", MR(cam=(1.1, 1.25, 960, 600)), a=[(KN, 1000, "stand", "angry", -1)], post=[("redlight",)], fx=[T("KANE", 1450, 250, 140, 0.15, "#e03131")]),
 S("Two GenVita men are lifting two white crates onto a cart. Sixty doses each. Every real dose in the world.", MR(cam=(1.4, 1.6, 900, 700)), post=[("crates24", 800, 900, 2), ("redlight",)], a=[(GV, 650, "carry", "angry", 1), (GV, 1250, "carry", "angry", -1)], fx=[T("60 + 60", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("Kane smiles at Tommy. You came back, she says. Good. I'll take the doses and the boy. Her men turn toward us.", MR(cam=(1.6, 1.8, 1000, 550)), a=[(KN, 1000, "point", "happy", -1), (TM, 500, "scared", "scared", 1)], post=[("redlight",)], fx=[T("THE BOY", 1450, 250, 120, 0.15, "#e03131")]),
 S("And then the stairwell door behind her explodes open. Jackson. Daniels. Biscuit. And behind them, the whole roof crowd of zombies, pouring down the stairs.", MR(cam=(1.0, 1.12)), a=[(J, 1500, "run", "angry", -1), (DN, 1700, "run", "scared", -1), (KN, 1000, "scared", "shock", 1)], post=[DOG(1350, "angry", True, 0.7, -1), H_(18, 900, 0.75, 34, -1, 1600, 2500, 50, 2)], shake=8, fx=[T("BOOM", 1450, 250, 150, 0.1)]),
 S("Everything happens at once. Biscuit bites a GenVita man on the leg. The cart tips. One crate slides across the floor, right to my feet.", MR(cam=(1.3, 1.5, 800, 700)), post=[("crates24", 600, 900, 1), DOG(1000, "angry", True, 0.7, -1), H_(12, 900, 0.75, 35, -1, 1400, 2400, 40, 2)], a=[(N, 400, "crouch", "determined", 1)], shake=5, fx=[T("MINE", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("Kane grabs the other crate and runs for the roof stairs. The zombies are between us and her. She doesn't look back once.", MR(cam=(1.1, 1.25, 1200, 600)), post=[("crates24", 1500, 880, 1), H_(16, 900, 0.75, 36, -1, 600, 2300, 30, 2)], a=[(KN, (1200, 1800), "run", "angry", 1)], shake=3, fx=[T("SHE RUNS", 1450, 250, 120, 0.15, "#e03131")]),
 S("A zombie in a torn security vest lunges at Biscuit. Jackson throws himself in the way. I hear him shout. Then I see his arm.", MR(cam=(1.6, 1.8, 1100, 600)), a=[(J, 1100, "scared", "shock", -1), (ZG, 1300, "reach", "angry", -1)], post=[DOG(900, "scared", False, 0.65)], shake=6, fx=[T("NO!", 1450, 250, 150, 0.1, "#e03131")]),
 S("Daniels sprays the zombies with the fire extinguisher. White cloud. We drag Jackson, the crate and Biscuit into the gallery and slam the steel door.", GL(cam=(1.0, 1.12)), a=[(DN, 1300, "point", "determined", -1), (N, 800, "carry", "scared", 1), (J, 600, "breathe", "worried", 1)], post=[("crates24", 950, 900, 1), DOG(400, "scared", False, 0.6)], shake=4, fx=[T("SLAM", 1450, 250, 140, 0.1)]),
 S("Above us, rotors. Kane's helicopter lifts off the roof and turns north. With one crate. Sixty doses. Gone.", RF(cam=(1.0, 1.15, 960, 400)), pre=[HELI(960, 360, 0.6, 80)], post=[H_(20, F, 0.75, 37, 1, -300, 2200, 30, 3)], shake=3, fx=[T("60 GONE", 1450, 600, 110, 0.15, "#e03131")]),
 S("But we have the other sixty. Sixty doses for three hundred people. Tommy hugs Biscuit so hard she squeaks.", GL(cam=(1.3, 1.45, 900, 650)), post=[("crates24", 1200, 900, 1), DOG(800, "happy", False, 0.7)], a=[(TM, 650, "hug", "happy", 1)], fx=[T("60 LEFT", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("Then Jackson pulls up his sleeve. Two red marks on his forearm. And thin green lines already crawling up toward his elbow.", GL(cam=(1.7, 1.9, 700, 600)), post=[("veins", 790, 760, 1.0)], a=[(J, 700, "sit", "worried", 1, 0.9, None, 760)], shake=2, fx=[T("BITTEN", 1450, 250, 130, 0.15, "#e03131")]),
 S("Then the radio on my belt crackles. Kane. Calm as ice. I have sixty doses, Niko. You have the dog. Trade me the dog, and I'll give you mine.", GL(cam=(1.4, 1.6, 900, 600)), post=[("radio23", 960, 700)], a=[(N, 700, "phone", "angry", 1)], fx=[T("TRADE", 1450, 250, 130, 0.15, "#e03131")]),
 S("Jackson looks at the crate. Then at me. He says: don't you dare waste one on me. Those are for the three hundred.", GL(cam=(1.6, 1.8, 700, 600)), post=[("veins", 790, 760, 1.0)], a=[(J, 700, "sit", "angry", 1, 0.9, None, 760)], fx=[T("DON'T", 1450, 250, 140, 0.15)]),
 S("Sixty doses. Three hundred people. One friend turning green in front of me. And Kane flying away with the rest. Somebody has to decide.", GL(cam=(1.2, 1.35, 900, 650)), post=[("crates24", 1200, 900, 1), ("veins", 790, 760, 1.0), H_(10, 900, 0.6, 38, 1, -600, 200, 40, 1)], a=[(N, 1000, "think", "worried", -1), (J, 700, "sit", "worried", 1, 0.9, None, 760)], fx=[T("DECIDE", 1450, 250, 140, 0.15, "#e03131")]),
 S("So what do we do? Give Jackson a dose right now? Save all sixty for the three hundred? Or chase Kane and take back the other crate? Tell me in the comments.", card="question24"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
# split long lines into two shots (new camera framing every ~4-5 s)
import re as _re
def _split(lines, limit=22):
    out = []
    for text, sp in lines:
        sents = _re.split(r'(?<=[.!?])\s+', text)
        if "card" in sp or len(text.split()) <= limit or len(sents) < 2:
            out.append((text, sp)); continue
        best, acc = 1, 0
        half = len(text.split()) / 2
        for i, s_ in enumerate(sents[:-1]):
            acc += len(s_.split())
            if abs(acc - half) < abs(sum(len(x.split()) for x in sents[:best]) - half): best = i + 1
        a_, b_ = " ".join(sents[:best]), " ".join(sents[best:])
        sp2 = dict(sp)
        z = sp.get("cam", (1.0, 1.08))
        if len(z) >= 4: sp2["cam"] = (z[1], z[1] * 1.12, z[2], z[3])
        else: sp2["cam"] = (1.15, 1.25, 960, 560)
        sp2["fx"] = [f for f in sp.get("fx", []) if f[0] != "t"]
        out.append((a_, sp)); out.append((b_, sp2))
    return out
LINES = _split(LINES)
