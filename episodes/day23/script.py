# Day 23 — GOING DOWN. Owner rule 16.12: zombies in EVERY scene, chases through hordes, biggest zombie moment first.
# LOOP 1 (the skid): stakes — I hang from Kane's helicopter over the zombie town, Kane has a needle for Tommy / question — do I let go?
#   / twist — I trust Caleb: he dives low over the rooftops, Kane loses her balance, I climb in; Tommy bites Kane, the needle drops into the horde
#   / hook — Kane rips the fuel line: the gauge falls to E — we are going down into the zombie town.
# LOOP 2 (crash): stakes — no engine, 500 zombies below / question — where do we land? / twist — Caleb glides onto the top deck of a parking garage,
#   brace position, hard landing; Kane jumps out and sets off every car alarm — the whole town comes up the ramps
#   / hook — six levels of zombies between us and the street, Tommy too weak to run.
# LOOP 3 (the van): stakes — zombies on all ramps / question — how do we get down? / twist — a delivery van with the keys inside,
#   the zombie driver is still in it — extinguisher P.A.S.S. clears it; the van slides on the icy spiral ramp, steer where you want to go,
#   smash the barrier / hook — the street is full, and the radio crackles: Daniels on the dam roof — the door just broke.
# LOOP 4 (the secret): stakes — Jackson, Daniels and Biscuit trapped / question — what's the plan? / twist — Vetrova: Tommy's secret —
#   she swapped the dose canisters; Kane ran with 120 vials of salt water, the REAL 120 doses are still in the machine room at the dam
#   / hook — Kane's voice on the radio: she knows too. Race back. Question for the comments.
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
SK = mk("skyview", 0.35)
TT = mk("towntop", 0.3)
HC = mk("helicab", 0.35, post=[("horde", 7, 1000, 0.38, 88, 1, 1180, 1760, 12, 1)])
GA = mk("garage23", 0.3, post=[("horde", 9, 900, 0.55, 77, -1, 1550, 2500, 22, 2)])
RA = mk("ramp23", 0.35, post=[("horde", 7, 900, 0.65, 66, -1, 1500, 2400, 25, 2)])
STR = mk("street23", 0.3)
RF = mk("roofpad", 0.3)

N, TM, J, DN = "niko", "tema", "palych", "soldier"
KN, CB, VT, Z, ZW, ZG = "kane", "caleb", "vetrova", "zombie", "zwoman", "zguard"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def H_(n, y=F, s=0.8, seed=1, f=-1, x0=-200, x1=2100, sp=40, rows=2):
    return ("horde", n, y, s, seed, f, x0, x1, sp, rows)
def FUEL(a, b):
    return ("gauge", 1650, 330, a, b)

MUSIC = [(None, "Night Attack"), ("Three minutes earlier", "Horror Suspense"), ("Then the engine coughs", "Dark Hallway"),
         ("Caleb yells over", "Night Attack"), ("We hit the deck", "Horror Suspense"), ("Then Vetrova grabs my arm", "Horror Mytery")]

LINES = [
 # ================= FLASH-FORWARD
 S("In three minutes, this helicopter is going to crash. Into a town of five hundred zombies. And I'm going to be inside it.", TT(cam=(1.2, 1.4, 960, 600)), pre=[("bigheli", 960, 430, 0.8)], post=[H_(20, 900, 0.55, 3, 1, -300, 2200, 30, 3), ("eyesdark", 40, 5, 700, 1000)], shake=4, fx=[T("500 ZOMBIES", 1450, 160, 110, 0.15, "#e03131")]),
 S("The engine is dead. The town is spinning. And every single one of them is looking up.", TT(cam=(1.5, 1.8, 960, 820)), post=[H_(24, 920, 0.6, 4, 1, -300, 2200, 20, 3), ("eyesdark", 50, 7, 760, 1040)], shake=5, fx=[T("GOING DOWN", 1450, 300, 120, 0.15, "#e03131")]),
 S("Day twenty-three.", card="title23"),
 S("Three minutes earlier. I'm hanging from Kane's helicopter by my fingers. Kane stole Tommy, the boy whose blood can cure the zombies, and I'm not letting go.", SK(cam=(1.3, 1.45, 960, 520)), pre=[("eyesdark", 60, 3, 650, 1250)], post=[("skid", 960, 280, 900)], a=[(N, 960, "arms_up", "scared", 1, 0.95, None, 560)], shake=3, fx=[T("HOLD ON", 1450, 300, 120, 0.15)]),
 S("Kane leans out of the door with the needle. Let go, Niko, or the boy gets this.", SK(cam=(1.25, 1.4, 1000, 380)), pre=[("bigheli", 960, 330, 1.3)], post=[("syringe", 1150, 250)], a=[(KN, 1070, "point", "angry", -1, 0.55, None, 395)], fx=[T("LET GO?", 1450, 300, 130, 0.2, "#e03131")]),
 S("But the pilot is Caleb. And right before we took off, he looked at me and mouthed two words. Hold on.", SK(cam=(1.6, 1.8, 900, 360)), pre=[("bigheli", 960, 330, 1.3)], post=[("window", 820, 280, "tommy")], a=[(N, 960, "arms_up", "determined", 1, 0.8, None, 700)], fx=[T("TRUST CALEB", 1450, 300, 110, 0.2, "#c6ff3d")]),
 S("So I hold on. And Caleb does something crazy. He drops the helicopter straight down toward the rooftops.", TT(cam=(1.0, 1.15, 960, 500)), pre=[("bigheli", 960, 200, 0.8, 380)], post=[H_(10, 520, 0.4, 5, 1, -300, 2200, 20, 2)], shake=4, fx=[T("DIVE!", 1450, 200, 150, 0.1, "#e03131")]),
 S("The roofs are full of zombies. People who climbed up there weeks ago to hide, and turned. Now they're reaching for my dangling feet.", TT(cam=(1.4, 1.6, 960, 700)), post=[H_(14, 760, 0.7, 6, 1, -200, 2100, 10, 2), ("skid", 960, 300, 700)], a=[(N, 960, "arms_up", "scared", 1, 0.8, None, 560)], shake=3, fx=[T("GRAB!", 1450, 200, 140, 0.1, "#e03131")]),
 S("A cold hand closes around my ankle. The one with no sneaker. Just a wet sock. I kick, and the sock comes off instead of me.", TT(cam=(1.3, 1.45, 960, 620)), post=[H_(6, 860, 0.7, 7, 1, 500, 1400, 5, 1), ("skid", 960, 330, 700)], a=[(N, 960, "arms_up", "shock", 1, 0.8, None, 600)], shake=5, fx=[T("RIIIP", 1450, 300, 130, 0.1)]),
 S("Then Caleb tilts hard to the right, so hard I almost lose my grip. Inside, Kane stumbles. Her hand slips off the door frame. And that one second is all I need.", SK(cam=(1.3, 1.45, 1000, 380)), pre=[("bigheli", 960, 330, 1.3)], a=[(KN, 1070, "scared", "shock", -1, 0.55, None, 395)], shake=4, fx=[T("NOW!", 1450, 300, 150, 0.1, "#c6ff3d")]),
 S("I swing my legs up, hook the door frame, and pull myself inside. I land on the floor right between Kane and Tommy.", HC(cam=(1.0, 1.1)), a=[(N, 900, "crouch", "determined", 1), (KN, 1300, "scared", "angry", -1), (TM, 450, "sit", "scared", 1, 0.85, None, 760)], shake=3, fx=[T("I'M IN", 1450, 300, 130, 0.1, "#c6ff3d")]),
 S("Tommy is tied to a seat. He's pale from all the blood Kane took. Next to him, Professor Vetrova, tied up too, with tape over her mouth.", HC(cam=(1.4, 1.5, 500, 600)), a=[(TM, 300, "sit", "sleepy", 1, 0.85, None, 760), (VT, 640, "sit", "worried", 1, 0.85, None, 760)], post=[H_(6, 1000, 0.4, 8, 1, 1180, 1760, 15, 1)], fx=[T("TOMMY!", 1450, 300, 130, 0.2)]),
 S("Kane lifts the needle. It's full of green zombie virus from her test cage. She aims it at Tommy's arm.", HC(cam=(1.6, 1.8, 1100, 500)), post=[("syringe", 1180, 440)], a=[(KN, 1250, "point", "angry", -1)], fx=[T("NO!", 1450, 300, 150, 0.1, "#e03131")]),
 S("And Tommy, tired, tied up, half asleep, opens his mouth and bites her wrist. Hard.", HC(cam=(1.7, 1.9, 700, 600)), a=[(TM, 620, "sit", "angry", 1, 0.9, None, 760), (KN, 800, "scared", "shock", -1)], shake=5, fx=[T("CHOMP", 1450, 300, 150, 0.1, "#ffe066")]),
 S("Kane screams. The needle flies out of the open door, spinning, down into the crowd of zombies below.", TT(cam=(1.3, 1.5, 960, 600)), post=[("fallneedle", 960, 200), H_(16, 900, 0.6, 9, 1, -200, 2100, 20, 3)], fx=[T("GONE", 1450, 300, 140, 0.15, "#c6ff3d")]),
 S("For one second I think we've won. Then Kane smiles at me, reaches under Caleb's seat, and pulls a red handle.", HC(cam=(1.5, 1.7, 1000, 600)), a=[(KN, 1000, "reach", "happy", -1), (CB, 700, "sit", "scared", 1, 0.9, None, 760)], fx=[T("CLICK", 1450, 300, 130, 0.2)]),
 S("Fuel sprays out of a cut line. The gauge in front of Caleb falls like a stone. Full. Half. Empty.", HC(cam=(1.2, 1.3, 1300, 500)), post=[("fuelspray", 1000, 700), FUEL(0.9, 0.02)], a=[(CB, 700, "sit", "shock", 1, 0.9, None, 760)], shake=3, fx=[T("EMPTY", 1450, 600, 130, 0.2, "#e03131")]),
 S("Then the engine coughs. Once. Twice. And goes quiet. The only sound left is the wind, and the groaning from below.", TT(cam=(1.0, 1.2, 960, 500)), pre=[("bigheli", 960, 260, 0.8, 460)], post=[H_(20, 920, 0.55, 10, 1, -300, 2200, 20, 3), ("eyesdark", 40, 11, 760, 1040)], shake=3, fx=[T("SILENCE", 1450, 160, 120, 0.2)]),
 # ================= LOOP 2 — the crash
 S("Caleb yells over his shoulder: I can't hold her, I need somewhere flat. Find me something flat!", HC(cam=(1.5, 1.7, 800, 560)), a=[(CB, 700, "point", "scared", 1, 0.9, None, 760)], shake=4, fx=[T("FLAT!", 1450, 300, 140, 0.1, "#e03131")]),
 S("I look out the door. Roofs. Wires. A church. Then a big gray square, six floors high. A parking garage. The top deck is empty. Almost.", GA(cam=(1.0, 1.1)), post=[H_(6, 900, 0.5, 12, -1, 1200, 2100, 20, 1)], fx=[T("THERE!", 1450, 300, 140, 0.1, "#c6ff3d")]),
 S("I point. Caleb turns. And I shout the one thing I remember from every airplane video ever. Brace! Heads down!", HC(cam=(1.3, 1.5, 700, 600)), a=[(N, 900, "point", "determined", 1), (TM, 300, "sit", "scared", 1, 0.85, None, 760), (VT, 520, "sit", "scared", 1, 0.85, None, 760)], shake=4, fx=[T("BRACE!", 1450, 300, 150, 0.1, "#e03131")]),
 S("Brace for impact is real. You bend forward, head down, close to your legs. In a crash it stops your body from flying around and hitting things.", card="bracefact"),
 S("And the rules are the same for helicopters as for airplanes. Tommy can't bend much, he's tied up. So I lean over him and cover his head with my arms.", card="bracefact"),
 S("We hit the deck. Snow explodes everywhere. The skids snap. We slide, sideways, straight toward the edge of the roof.", GA(cam=(1.2, 1.35, 1000, 700)), pre=[("bigheli", 1400, 760, 0.7)], post=[("snowblast",), H_(5, 900, 0.5, 13, -1, 1500, 2100, 20, 1)], shake=8, fx=[T("CRASH", 1450, 300, 160, 0.1, "#ffe066")]),
 S("We stop. Six inches from the edge. The tail is hanging over the street, creaking. Below us, the zombies are already gathering, staring up, arms raised, like they're waiting for us to fall.", GA(cam=(1.6, 1.8, 1500, 700)), pre=[("bigheli", 1400, 760, 0.7)], post=[H_(8, 1000, 0.5, 14, -1, 1500, 2300, 20, 2)], shake=2, fx=[T("6 INCHES", 1450, 300, 120, 0.2, "#e03131")]),
 S("Everyone's alive. Caleb has a cut on his forehead. I cut Tommy's ropes with Kane's scalpel. Vetrova rips the tape off her own mouth.", HC(cam=(1.0, 1.1)), a=[(CB, 300, "sit", "worried", 1, 0.9, None, 760), (N, 700, "crouch", "determined", 1), (TM, 1000, "sit", "sleepy", -1, 0.85, None, 760)], fx=[T("ALIVE", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("But Kane is gone. She jumped out the other door. I see her running across the deck, in her white coat, pressing a car key.", GA(cam=(1.0, 1.1)), a=[(KN, 900, "run", "angry", 1)], post=[H_(5, 900, 0.5, 15, -1, 1500, 2100, 20, 1)], fx=[T("KANE!", 1450, 300, 130, 0.15)]),
 S("Every car on the deck starts to scream at once. Beep beep beep. Lights flashing. She's ringing the dinner bell for the whole town.", GA(cam=(1.2, 1.3, 960, 700)), post=[("gvtruck", 400, 860, 0.8, True), ("gvtruck", 1500, 860, 0.8, True)], a=[(N, 960, "scared", "shock", 1)], shake=3, fx=[T("BEEP BEEP", 1450, 300, 130, 0.1, "#e03131")]),
 S("And the town answers. From every street, every alley, every door, they come. Toward the garage. Up the ramps.", STR(cam=(1.0, 1.12)), post=[H_(24, 900, 0.6, 16, 1, -300, 2200, 50, 3), ("eyesdark", 30, 17, 760, 1000)], shake=2, fx=[T("THEY'RE COMING", 1400, 200, 110, 0.2, "#e03131")]),
 S("Kane jumps onto the stairs and slams the door behind her. Locked. So the stairs are hers. The ramps are theirs. And we're in the middle.", GA(cam=(1.5, 1.7, 1500, 600)), a=[(N, 900, "point", "angry", 1)], post=[H_(6, 900, 0.6, 18, -1, 1600, 2300, 30, 1)], fx=[T("TRAPPED", 1450, 300, 130, 0.15, "#e03131")]),
 S("Six levels of zombies between us and the street. Tommy can barely stand. Vetrova is limping. And I'm wearing one sneaker and zero socks.", GA(cam=(1.3, 1.45, 800, 640)), a=[(TM, 600, "stand", "sleepy", 1, 0.85), (VT, 800, "stand", "worried", 1), (N, 1000, "stand", "worried", -1)], post=[H_(8, 900, 0.55, 19, -1, 1500, 2300, 40, 2)], fx=[T("1 SNEAKER", 1450, 200, 110, 0.2)]),
 # ================= LOOP 3 — the van
 S("Then Caleb points at the corner. A white delivery van. Shoe Express. The driver's door is open. And the keys are blinking in the ignition.", GA(cam=(1.3, 1.45, 1300, 700)), post=[("van", 1400, 870, 0.9)], a=[(CB, 900, "point", "determined", 1)], fx=[T("KEYS!", 1450, 300, 140, 0.1, "#c6ff3d")]),
 S("We run. But the driver is still there. In the seat. Green skin. Seatbelt on. He turns his head toward us, slowly, and groans.", GA(cam=(1.7, 1.9, 1450, 700)), post=[("van", 1400, 870, 0.9)], a=[(ZG, 1760, "reach", "angry", -1, 0.75, None, 880)], shake=3, fx=[T("GROOAN", 1450, 300, 130, 0.1, "#e03131")]),
 S("There's a red fire extinguisher on the pillar next to me. I grab it. I've never used one. But I know the word. PASS.", GA(cam=(1.6, 1.8, 900, 600)), a=[(N, 900, "reach", "determined", 1)], post=[("van", 1400, 870, 0.9), H_(6, 900, 0.6, 20, -1, 1700, 2300, 40, 1)], fx=[T("PASS", 1450, 300, 150, 0.2, "#ffe066")]),
 S("Pull the pin. Aim low, at the base, not the top. Squeeze the handle. Sweep side to side. That's how firefighters and safety officers teach it.", card="passfact"),
 S("It's made for fires. But a face full of white powder works on a zombie too. And then you back away, fast.", card="passfact"),
 S("Whoosh. The driver disappears in a white cloud. Caleb unbuckles him and drags him out. Vetrova and Tommy pile into the back.", GA(cam=(1.4, 1.6, 1400, 700)), post=[("van", 1400, 870, 0.9), ("snowblast",)], a=[(CB, 1200, "carry", "determined", 1)], shake=3, fx=[T("WHOOSH", 1450, 300, 140, 0.1)]),
 S("The back is full of shoe boxes. Hundreds. I rip one open. Pink rain boots. Size nine. I don't even care. I put one on.", HC(cam=(1.6, 1.8, 900, 700)), post=[("boot", 900, 860)], a=[(N, 700, "crouch", "happy", 1)], fx=[T("PINK!", 1450, 300, 140, 0.15, "#f783ac")]),
 S("Caleb turns the key. The engine roars. And the first zombies come around the ramp, right in front of our headlights.", RA(cam=(1.0, 1.1)), post=[("van", 400, 1000, 0.8, None, True), H_(10, 900, 0.7, 21, -1, 900, 2300, 40, 2)], shake=3, fx=[T("VROOM", 1450, 300, 140, 0.1)]),
 S("He floors it. Level five. Zombies bounce off the bumper like rag dolls. Level four. One lands on the hood, presses its face to the windshield and stares at me through the glass. Caleb turns on the wipers. It actually helps.", RA(cam=(1.2, 1.35, 900, 700)), post=[("van", 200, 1000, 0.8, 1300, True), H_(12, 900, 0.7, 22, -1, 600, 2300, 30, 2)], a=[(Z, 1000, "reach", "angry", -1, 0.8, None, 760)], shake=6, fx=[T("BUMP", 1450, 300, 140, 0.1, "#e03131")]),
 S("And then the ramp turns to ice. Melted snow from the cars, frozen solid. The back of the van starts to swing out.", RA(cam=(1.4, 1.6, 1000, 800)), post=[("van", 900, 1000, 0.8, None, True, 0.3), H_(8, 900, 0.7, 23, -1, 1300, 2300, 20, 2)], shake=6, fx=[T("ICE!", 1450, 300, 150, 0.1, "#a5d8ff")]),
 S("Caleb slams the brakes. Wrong. The wheels lock and we slide faster. Vetrova shouts from the back: don't brake! Look where you want to go!", RA(cam=(1.7, 1.9, 900, 700)), post=[("van", 900, 1000, 0.8, None, True, 0.5)], a=[(VT, 400, "point", "angry", 1, 0.8, None, 820)], shake=7, fx=[T("DON'T BRAKE", 1450, 300, 110, 0.1, "#e03131")]),
 S("In a skid on ice, slamming the brakes can lock the wheels and make it worse. Driving experts say: ease off, look where you want to go, and steer there, gently.", card="skidfact"),
 S("Your hands follow your eyes. If you stare at the wall, you hit the wall. So you look at the gap. And the car follows.", card="skidfact"),
 S("Caleb lets go of the brake. He looks at the exit. Steers. And the van straightens out, one inch from a concrete pillar.", RA(cam=(1.3, 1.5, 1000, 700)), post=[("van", 1000, 1000, 0.8, None, True, 0.05), H_(8, 900, 0.7, 24, -1, 1500, 2300, 30, 2)], shake=3, fx=[T("PHEW", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Level three. Two. One. The exit gate is down, and a crowd of zombies is pressed against it from the street side.", STR(cam=(1.2, 1.35, 900, 700)), post=[("barrier", 800, 900, False), H_(16, 900, 0.7, 25, -1, 900, 2300, 20, 3)], fx=[T("GATE", 1450, 300, 140, 0.15)]),
 S("Caleb doesn't slow down. He just says: hold on to something. We smash through the gate and the zombies behind it like bowling pins.", STR(cam=(1.0, 1.12)), post=[("barrier", 800, 900, True), ("van", 300, 940, 0.85, 1400, True), H_(10, 900, 0.7, 26, -1, 1300, 2300, 40, 2)], shake=8, fx=[T("STRIKE!", 1450, 300, 150, 0.1, "#ffe066")]),
 S("We're out. Main street. Snow, burning cars, broken shop windows, and zombies everywhere. Hundreds of them. All turning toward the noise of our engine at the same time.", STR(cam=(1.0, 1.1)), post=[("van", 400, 960, 0.85, 1600, True), H_(22, 900, 0.65, 27, 1, -300, 2200, 40, 3)], shake=2, fx=[T("MAIN STREET", 1450, 200, 110, 0.2)]),
 # ================= LOOP 4 — the secret
 S("Then something crackles on Kane's seat. A radio. And a voice I know. Niko? It's Daniels. If anyone can hear this, we need help.", HC(cam=(1.6, 1.8, 900, 600)), post=[("radio23", 960, 700)], a=[(N, 700, "phone", "shock", 1)], fx=[T("DANIELS?!", 1450, 300, 120, 0.15, "#c6ff3d")]),
 S("We're still on the dam roof. Me, Jackson and the dog. The door just broke. They're coming out on the helipad.", RF(cam=(1.0, 1.1)), post=[DOG(1750, "scared", False, 0.6), H_(10, F, 0.75, 28, 1, -400, 500, 12, 2)], a=[(J, 1350, "point", "angry", -1), (DN, 1550, "phone", "scared", -1)], shake=3, fx=[T("HELP", 1450, 300, 140, 0.1, "#e03131")]),
 S("Biscuit barks in the background. Jackson yells something about the last flare. Then the radio cuts out.", RF(cam=(1.3, 1.45, 1300, 650)), post=[DOG(1750, "scared", False, 0.6), ("flare", 1100, 600), H_(12, F, 0.75, 29, 1, -300, 750, 15, 2)], a=[(J, 1400, "point", "angry", -1), (DN, 1580, "phone", "scared", -1)], shake=4, fx=[T("KSSHHH", 1450, 300, 130, 0.2)]),
 S("I want to turn the van around right now. But Tommy can barely keep his eyes open. And Kane is somewhere out there with a hundred and twenty doses of the cure.", HC(cam=(1.3, 1.45, 700, 600)), a=[(TM, 500, "sit", "sleepy", 1, 0.85, None, 760), (N, 900, "think", "worried", -1)], fx=[T("120 DOSES", 1450, 300, 120, 0.2, "#e03131")]),
 S("Then Vetrova grabs my arm. She doesn't have them, Niko. She leans in and says it quietly, so only I can hear.", HC(cam=(1.7, 1.9, 800, 600)), a=[(VT, 700, "reach", "determined", 1), (N, 900, "stand", "shock", -1)], fx=[T("WHAT?", 1450, 300, 140, 0.15)]),
 S("Remember in the machine room, I whispered to Tommy, and he nodded? That was the secret. When the lights went out, I swapped the canisters.", HC(cam=(1.4, 1.6, 700, 600)), post=[("tanks23", 1400, 760)], a=[(VT, 700, "point", "happy", 1)], fx=[T("SWAPPED", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("Kane ran away with a hundred and twenty bottles of salt water. The real doses, all of them, are still in the machine room. At the dam.", STR(cam=(1.2, 1.35, 900, 600)), post=[("tanks23", 960, 700), H_(14, 900, 0.6, 30, 1, -300, 2200, 30, 3)], fx=[T("SALT WATER", 1450, 200, 120, 0.2, "#ffe066")]),
 S("Tommy opens one eye and grins. That was my job, he says. To not tell anyone. Not even you. Kane drained my blood for nothing. And for the first time in days, Tommy laughs.", HC(cam=(1.7, 1.9, 600, 600)), a=[(TM, 600, "sit", "happy", 1, 0.9, None, 760)], fx=[T("SMART KID", 1450, 300, 120, 0.2, "#c6ff3d")]),
 S("So the cure is at the dam. Jackson, Daniels and Biscuit are at the dam. And the dam is full of zombies.", STR(cam=(1.0, 1.1)), post=[("van", 600, 960, 0.85, 1500, True), H_(20, 900, 0.65, 31, 1, -300, 2200, 50, 3)], fx=[T("THE DAM", 1450, 200, 130, 0.2)]),
 S("And then the radio crackles one more time. Not Daniels. Kane. Clever little professor. I just tested a bottle. It's water. I'm coming back for the real ones.", HC(cam=(1.6, 1.8, 900, 600)), post=[("radio23", 960, 700)], a=[(N, 700, "phone", "angry", 1)], shake=3, fx=[T("SHE KNOWS", 1450, 300, 130, 0.2, "#e03131")]),
 S("Somewhere behind the town, a helicopter starts its engine. Kane always has another helicopter.", TT(cam=(1.0, 1.15, 960, 500)), pre=[("bigheli", 1500, 300, 0.5)], post=[H_(16, 900, 0.55, 32, 1, -300, 2200, 30, 3)], fx=[T("ANOTHER ONE", 1450, 600, 110, 0.2, "#e03131")]),
 S("Caleb looks at me. Tommy looks at me. Vetrova looks at me. Three hundred zombies are closing in on the van. And somebody has to decide. Now.", STR(cam=(1.3, 1.45, 900, 700)), post=[("van", 900, 960, 0.85), H_(26, 900, 0.7, 33, -1, -300, 2300, 30, 3), ("eyesdark", 40, 34, 700, 1000)], shake=3, fx=[T("DECIDE", 1450, 200, 140, 0.15, "#e03131")]),
 S("So what do we do? Race back to the dam for Jackson, Daniels, Biscuit and the real cure? Get Tommy to safety first? Or chase Kane before she gets there? Tell me in the comments.", card="question23"),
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
