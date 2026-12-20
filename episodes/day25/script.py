# Day 25 — THE TRADE. Owner rule 16.12: zombies in EVERY scene, chases, hooks.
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
GL = mk("gallery", 0.35)
PR = mk("pineroad25", 0.25)
IC = mk("icecamp25", 0.3, post=[("horde", 6, 700, 0.4, 63, 1, -300, 400, 30, 1)])
LM = mk("lakemid25", 0.3, post=[("horde", 10, 760, 0.42, 61, 1, -300, 500, 25, 2), ("horde", 8, 760, 0.42, 62, -1, 1700, 2300, 25, 2)])
IH = mk("icehole25", 0.35)
TC = mk("truckcab25", 0.3, post=[("horde", 10, 600, 0.38, 64, -1, 250, 1700, 25, 1)])
RR = mk("riverroad24", 0.3)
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

def HELI(x, y, s=0.6, rise=None):
    return ("bigheli", x, y, s, rise) if rise is not None else ("bigheli", x, y, s)

MUSIC = [(None, "Night Attack"), ("Twenty minutes earlier", "Horror Suspense"), ("Ruth's truck roars", "Night Attack"),
         ("The middle of the lake", "Dark Hallway"), ("The ice under my boot", "Night Attack"), ("Then Ruth's radio", "Horror Mytery")]

LINES = [
 # ================= FLASH-FORWARD
 S("I'm standing in the middle of a frozen lake, holding a leash. On the other end is Biscuit, our dog. And I'm about to hand her to Kane.", LM(cam=(1.2, 1.35, 960, 640)), pre=[HELI(1500, 380, 0.35)], post=[DOG(1120, "worried", False, 0.75), ("leash25", 900, 760, 1090, 820), H_(16, 760, 0.45, 3, 1, -300, 2200, 30, 2)], a=[(N, 880, "stand", "worried", 1)], fx=[T("THE TRADE", 1450, 250, 110, 0.15, "#e03131")]),
 S("Behind Kane, a hundred zombies are walking across the ice. And under my feet, the ice just made a sound. Crack.", LM(cam=(1.5, 1.7, 960, 820)), post=[("crack25", 900, 900, 900), H_(30, 760, 0.5, 4, -1, -300, 2300, 20, 3)], a=[(N, 880, "scared", "shock", 1)], shake=4, fx=[T("CRACK", 1450, 250, 150, 0.1)]),
 S("Day twenty-five.", card="title25"),
 S("Twenty minutes earlier. We're locked in the dam gallery. Jackson is sitting against the wall. Green lines are crawling up his arm.", GL(cam=(1.2, 1.35, 700, 650)), post=[("veins", 790, 760, 1.0), H_(8, 900, 0.6, 5, 1, -600, 150, 40, 1)], a=[(J, 700, "sit", "worried", 1, 0.9, None, 760)], fx=[T("BITTEN", 1450, 250, 130, 0.15, "#e03131")]),
 S("Professor Vetrova checks his arm. The dose works if he gets it in the first hour, she says. We have about forty minutes.", GL(cam=(1.4, 1.6, 800, 600)), post=[("veins", 790, 760, 1.0)], a=[(J, 700, "sit", "worried", 1, 0.9, None, 760), (VT, 1000, "crouch", "worried", -1)], fx=[T("40 MIN", 1450, 600, 120, 0.15, "#e03131")]),
 S("Outside the steel door, the roof zombies are still pounding. Bang. Bang. Daniels leans on it with his whole back, holding the fire extinguisher like a bat.", GL(cam=(1.2, 1.35, 1300, 600)), post=[("eyesdark", 8, 18, 500, 700)], a=[(DN, 1350, "stand", "determined", -1)], shake=4, fx=[T("BANG", 1450, 250, 140, 0.1)]),
 S("Jackson pushes the crate away with his boot. Sixty doses, three hundred people, he says. Do the math, kid. I'm not worth one.", GL(cam=(1.6, 1.8, 800, 650)), post=[("crates24", 1200, 900, 1), ("veins", 790, 760, 1.0)], a=[(J, 700, "sit", "angry", 1, 0.9, None, 760)], fx=[T("NO WAY", 1450, 250, 120, 0.15)]),
 S("Biscuit walks over and puts her head on his knee. The same Biscuit he jumped in front of twenty minutes ago.", GL(cam=(1.5, 1.7, 750, 700)), post=[DOG(880, "sad", False, 0.7), ("veins", 790, 760, 1.0)], a=[(J, 700, "sit", "sad", 1, 0.9, None, 760)], fx=[T("...", 1450, 250, 140, 0.4)]),
 S("Everybody looks at me. Tommy. Vetrova. Daniels. Even Biscuit. Like I'm the one who has to decide. And maybe I am.", GL(cam=(1.2, 1.35, 900, 650)), post=[DOG(1450, "happy", False, 0.65)], a=[(TM, 500, "stand", "worried", 1), (VT, 700, "stand", "worried", 1), (N, 1050, "think", "worried", -1), (DN, 1300, "stand", "worried", -1)], fx=[T("YOUR CALL", 1450, 250, 110, 0.15)]),
 S("So I decide. Fifty-nine doses for three hundred people is still fifty-nine. But one friend is one friend. Vetrova, give it to him.", GL(cam=(1.3, 1.45, 900, 650)), a=[(N, 1100, "point", "determined", -1), (J, 700, "sit", "shock", 1, 0.9, None, 760)], post=[("crates24", 1400, 900, 1)], fx=[T("DO IT", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("A quick pinch in the arm. One minute. Two. And the green lines stop climbing. Then, slowly, they start to fade.", GL(cam=(1.7, 1.9, 760, 700)), post=[("veins", 790, 760, 0.4)], a=[(J, 700, "sit", "happy", 1, 0.9, None, 760)], fx=[T("FADING", 1450, 250, 130, 0.15, "#c6ff3d")]),
 S("Jackson stares at his arm. Then at me. You stubborn kid, he says. And for the first time since the bite, he laughs.", GL(cam=(1.5, 1.7, 760, 650)), a=[(J, 700, "sit", "happy", 1, 0.9, None, 760), (N, 1000, "stand", "happy", -1)], fx=[T("HA", 1450, 250, 140, 0.15, "#c6ff3d")]),
 S("Then the radio crackles. Kane. Frozen Kettle Lake, the old ice fishing camp. One hour. Bring the dog. And come alone.", GL(cam=(1.4, 1.6, 900, 600)), post=[("radio23", 960, 700)], a=[(N, 700, "phone", "angry", 1)], shake=2, fx=[T("ONE HOUR", 1450, 250, 120, 0.15, "#e03131")]),
 S("Tommy pulls something out of Biscuit's harness. A tiny silver whistle on a ring. He whispers: she's a lab dog. She was trained with this.", GL(cam=(1.6, 1.8, 900, 650)), post=[("whistle25", 900, 600), DOG(1150, "happy", False, 0.7)], a=[(TM, 700, "stand", "determined", 1)], fx=[T("A PLAN", 1450, 250, 130, 0.15, "#c6ff3d")]),
 S("We sneak out through the spillway door. Ruth's red truck is waiting, engine running, and three zombies are slapping its windows.", RR(cam=(1.0, 1.12)), post=[("logtruck24", 700, 700, 950, 0.85, False), H_(6, 950, 0.75, 19, -1, 1000, 1700, 20, 1)], shake=3, fx=[T("SLAP SLAP", 1450, 250, 120, 0.15)]),
 S("Ruth kicks her door open, knocks one flat, and yells: in! The lake is forty minutes away. We have one hour. If the road is clear.", RR(cam=(1.3, 1.5, 900, 700)), post=[("logtruck24", 700, 700, 950, 0.85, False)], a=[(RU, 1150, "point", "angry", -1)], fx=[T("40 MIN", 1450, 250, 130, 0.15, "#e03131")]),
 # ================= LOOP 2 — the road and the ice camp
 S("Ruth's truck roars down the forest road. Snow everywhere. And zombies stumbling out from between the pines, drawn by the engine.", PR(cam=(1.0, 1.12)), post=[("logtruck24", 300, 1300, 1000, 0.75, False), H_(14, 980, 0.7, 6, -1, 1200, 2300, 40, 2)], shake=3, fx=[T("FASTER", 1450, 250, 120, 0.15)]),
 S("One grabs the side mirror. Ruth doesn't even slow down. The mirror and the zombie both stay behind in the snow.", PR(cam=(1.3, 1.5, 1000, 750)), post=[("logtruck24", 900, 1100, 1000, 0.85, False), H_(8, 980, 0.75, 7, -1, 1300, 2300, 40, 1)], a=[(Z, 1500, "reach", "angry", -1)], shake=5, fx=[T("BYE", 1450, 250, 140, 0.1, "#c6ff3d")]),
 S("Then the road isn't clear. A snowplow lies on its side across both lanes. And around it, a crowd of zombies in orange road worker vests.", PR(cam=(1.2, 1.35, 960, 760)), post=[("barrier", 960, 930, False), H_(18, 980, 0.75, 20, -1, 500, 2300, 30, 2)], shake=4, fx=[T("BLOCKED", 1450, 250, 130, 0.1, "#e03131")]),
 S("Ruth doesn't stop. She drops two wheels into the ditch and drives along it, tilted, branches screaming down the side of the truck, zombies bouncing off the doors.", PR(cam=(1.1, 1.25, 960, 760)), post=[("logtruck24", 200, 1700, 1040, 0.8, False), H_(12, 980, 0.75, 21, -1, 600, 2300, 40, 2)], shake=7, fx=[T("HOLD ON", 1450, 250, 130, 0.1)]),
 S("Kettle Lake. A frozen white field with little colored fishing huts everywhere. Every door is open. And it's very, very quiet.", IC(cam=(1.0, 1.1)), post=[H_(4, 820, 0.5, 8, -1, 1500, 2300, 60, 1)], fx=[T("TOO QUIET", 1450, 250, 110, 0.2)]),
 S("Caleb drills a hole with an old auger from the truck and measures. Five inches of clear ice. He says: people, yes. Truck, no.", IC(cam=(1.4, 1.6, 900, 750)), post=[("auger25", 900, 900)], a=[(CB, 1150, "crouch", "determined", -1)], fx=[T('5 INCHES', 1450, 250, 120, 0.15, "#1971c2")]),
 S("Ice experts say you need at least four inches of new, clear ice just to walk on it. A car needs nine to ten.", card="icefact"),
 S("And white, snowy ice is only about half as strong, so you double those numbers. There's no such thing as one hundred percent safe ice.", card="icefact"),
 S("Kane said come alone. So here's the plan. I walk out with Biscuit. Everyone else hides behind the huts. And Tommy keeps the whistle.", IC(cam=(1.2, 1.35, 900, 700)), post=[DOG(1200, "happy", False, 0.65)], a=[(N, 900, "point", "determined", 1), (TM, 700, "stand", "determined", 1, 0.85)], fx=[T("THE PLAN", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("So I walk out with Biscuit. Tommy, Caleb and Daniels follow far behind, spread out, so the ice doesn't take all our weight in one spot.", IC(cam=(1.0, 1.12)), post=[DOG(980, "worried", False, 0.6), ("leash25", 880, 800, 960, 840), H_(5, 800, 0.5, 9, -1, 1600, 2300, 80, 1)], a=[(N, 860, "walk", "worried", 1, 0.8), (TM, 420, "walk", "worried", 1, 0.6, None, 760), (CB, 220, "walk", "determined", 1, 0.6, None, 760)], fx=[T("SPREAD OUT", 1450, 250, 110, 0.15)]),
 S("We pass the first hut. Something inside bumps against the wall. We pass the second. A hand reaches out of the door and grabs at the air.", IC(cam=(1.4, 1.6, 900, 650)), post=[H_(3, 740, 0.65, 10, 1, 700, 1300, 80, 1)], a=[(N, 1150, "tiptoe", "scared", 1)], shake=2, fx=[T("BUMP", 1450, 250, 140, 0.1)]),
 S("I don't look back. If I look back, I'll run. And if I run on this ice, I'll fall. So I walk. Slow. Biscuit's leash shaking in my hand.", IC(cam=(1.5, 1.7, 1000, 700)), post=[DOG(1180, "scared", False, 0.65), ("leash25", 1040, 800, 1150, 840), H_(10, 820, 0.6, 24, 1, -400, 700, 40, 2)], a=[(N, 1000, "walk", "scared", 1)], fx=[T("SLOW", 1450, 250, 140, 0.2)]),
 S("Behind us, one by one, the zombies come out of the huts. Slow. Following us onto the lake.", IC(cam=(1.1, 1.25, 900, 700)), post=[H_(16, 820, 0.6, 11, 1, -400, 800, 50, 2), DOG(1350, "scared", False, 0.6)], a=[(N, 1250, "scared", "scared", -1)], fx=[T("FOLLOWING", 1450, 250, 110, 0.15, "#e03131")]),
 S("And in the middle of the lake, a helicopter is already waiting. Kane stands in front of it, with two men and one white crate.", LM(cam=(1.0, 1.12)), pre=[HELI(1400, 420, 0.4)], post=[("crates24", 1350, 840, 1), H_(10, 800, 0.45, 12, 1, -300, 700, 40, 2)], a=[(KN, 1600, "stand", "angry", -1, 0.7, None, 800), (GV, 1180, "stand", "angry", -1, 0.7, None, 800)], fx=[T("KANE", 1450, 250, 140, 0.15, "#e03131")]),
 # ================= LOOP 3 — the trade
 S("The middle of the lake. Kane smiles. Send the dog over, she says, and my man will slide the crate to you. Halfway. Nice and slow.", LM(cam=(1.4, 1.6, 1300, 700)), pre=[HELI(1500, 420, 0.45)], a=[(KN, 1450, "point", "happy", -1, 0.8, None, 820)], post=[("crates24", 1250, 860, 1)], fx=[T("HALFWAY", 1450, 250, 120, 0.15)]),
 S("She looks at the zombies trailing behind me across the ice and laughs. I said come alone, Niko. You brought friends after all.", LM(cam=(1.6, 1.8, 1400, 650)), a=[(KN, 1450, "stand", "happy", -1, 0.8, None, 820)], post=[H_(14, 800, 0.5, 22, 1, -300, 800, 40, 2)], fx=[T("FRIENDS", 1450, 250, 120, 0.15, "#e03131")]),
 S("I kneel down. Biscuit looks at me. I unclip the leash, and she walks toward Kane's man, tail low, looking back at me every two steps.", LM(cam=(1.5, 1.7, 1000, 780)), post=[DOG(1100, "sad", False, 0.7)], a=[(N, 800, "crouch", "sad", 1)], fx=[T("GO, GIRL", 1450, 250, 120, 0.2)]),
 S("The man grabs her collar. The crate slides across the ice and stops at my feet. Kane starts to turn toward the helicopter.", LM(cam=(1.2, 1.35, 1100, 760)), post=[("crates24", 850, 880, 1), DOG(1300, "scared", False, 0.7)], a=[(GV, 1400, "reach", "angry", -1), (N, 700, "crouch", "determined", 1)], fx=[T("GOT IT", 1450, 250, 130, 0.15, "#c6ff3d")]),
 S("Sixty doses. Right at my feet. I grab the handles. It's heavier than I thought. And Biscuit is still with them.", LM(cam=(1.6, 1.8, 850, 820)), post=[("crates24", 850, 880, 1)], a=[(N, 700, "carry", "worried", 1)], fx=[T("60", 1450, 250, 150, 0.15, "#c6ff3d")]),
 S("Then Tommy, far behind me, puts the silver whistle to his lips and blows. I hear nothing. Nothing at all.", IC(cam=(1.5, 1.7, 700, 650)), post=[("whistle25", 740, 560)], a=[(TM, 700, "point", "determined", 1)], fx=[T("...", 1450, 250, 140, 0.4)]),
 S("But Biscuit hears it. Her ears snap up. She twists out of her collar like it's made of butter and sprints back across the ice to Tommy.", LM(cam=(1.1, 1.25, 1000, 760)), post=[("dog", (1400, 300), 880, 0.75, -1, "happy", True)], a=[(GV, 1500, "scared", "shock", -1)], shake=3, fx=[T("RUN, BISCUIT", 1450, 250, 110, 0.1, "#c6ff3d")]),
 S("A dog whistle is real, and it's not magic. People hear sounds up to about twenty thousand hertz. Dogs hear up to around forty-five thousand.", card="whistlefact"),
 S("Most dog whistles sit around thirty-five thousand hertz. Way too high for us. Perfect for her. Kane never even heard the signal.", card="whistlefact"),
 S("Kane screams. Her man fires a flare into the sky. Bright red. Loud. And every zombie on the lake turns its head toward the noise.", LM(cam=(1.0, 1.12, 960, 500)), pre=[HELI(1500, 420, 0.45)], post=[("flare", 1300, 300), H_(28, 800, 0.55, 13, -1, -300, 2300, 30, 3)], shake=4, fx=[T("FLARE", 1450, 600, 130, 0.1, "#e03131")]),
 S("Kane points at me and yells: get the crate back! Her men run at me across the ice, boots slipping, and the zombies run at all of us.", LM(cam=(1.1, 1.25, 1100, 760)), post=[H_(20, 820, 0.6, 25, -1, 800, 2300, 50, 2)], a=[(GV, (1600, 1150), "run", "angry", -1), (N, 800, "carry", "scared", 1)], shake=4, fx=[T("RUN", 1450, 250, 150, 0.1)]),
 S("A hundred of them, from every hut, all running at once. The helicopter, the zombies, me with the crate, all on the same piece of ice.", LM(cam=(1.2, 1.35, 960, 760)), post=[H_(34, 820, 0.6, 14, -1, -300, 2300, 60, 3), ("crack25", 960, 900, 1200)], a=[(N, 900, "carry", "scared", 1)], shake=6, fx=[T("TOO HEAVY", 1450, 250, 110, 0.15, "#e03131")]),
 S("The ice under my boot makes one long, deep sound. Like a giant guitar string. And then it opens.", LM(cam=(1.6, 1.8, 900, 860)), post=[("crack25", 900, 900, 1400)], a=[(N, 900, "freeze", "shock", 1)], shake=8, fx=[T("CRAAACK", 1450, 250, 140, 0.1)]),
 # ================= LOOP 4 — under the ice
 S("Splash. Black water closes over my head. The cold hits me like a punch. My chest locks up and I gasp, and gasp, and gasp.", IH(cam=(1.0, 1.12)), post=[("splash25", 960, 620)], a=[(N, 960, "arms_up", "shock", 1, 0.85, None, 880)], shake=7, fx=[T("SPLASH", 1450, 250, 150, 0.1, "#1971c2")]),
 S("Divers and ice rescuers have a rule for exactly this moment. One. Ten. One. The first minute, just control your breathing. Don't panic, don't swim.", card="coldfact"),
 S("Then you have about ten minutes of good movement to get out. And about an hour before hypothermia knocks you out. So: one minute to breathe.", card="coldfact"),
 S("I hang on the edge of the hole and breathe. In. Out. In. Out. Somewhere a zombie falls through the ice too and doesn't come back up.", IH(cam=(1.4, 1.6, 960, 640)), a=[(N, 960, "reach", "worried", 1, 0.85, None, 880)], post=[("shiver25", 1000, 560)], fx=[T("BREATHE", 1450, 250, 140, 0.2, "#a5d8ff")]),
 S("My fingers are already going numb. The edge keeps breaking off in my hands like thin glass. Ten minutes. I have ten minutes.", IH(cam=(1.6, 1.8, 960, 600)), a=[(N, 960, "reach", "scared", 1, 0.85, None, 880)], post=[("shiver25", 1000, 560)], shake=2, fx=[T("10 MIN", 1450, 250, 130, 0.15, "#e03131")]),
 S("First, I push the crate up onto the ice. Then I turn back the way I came, because that ice held me. I kick my legs flat behind me like I'm swimming.", IH(cam=(1.2, 1.35, 960, 600)), post=[("crates24", 760, 520, 1)], a=[(N, 960, "reach", "determined", 1, 0.85, None, 880)], shake=2, fx=[T("KICK", 1450, 250, 150, 0.1)]),
 S("Kick and pull. Kick and pull. Then something grabs my hood. Not a zombie. Biscuit. Teeth in my hood, paws digging, pulling backward.", IH(cam=(1.5, 1.7, 960, 600)), post=[DOG(1250, "angry", False, 0.75)], a=[(N, 960, "reach", "shock", 1, 0.85, None, 880)], fx=[T("GOOD GIRL", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("I slide out onto the ice and I don't stand up. Standing puts all your weight on one spot. I roll. Roll, roll, roll, away from the hole.", LM(cam=(1.2, 1.35, 900, 860)), post=[("crack25", 600, 900, 600), DOG(1100, "happy", True, 0.7)], a=[(N, (500, 900), "lie", "determined", 1)], fx=[T("ROLL", 1450, 250, 150, 0.1)]),
 S("Behind me the hole fills up with zombies who never heard about the one-ten-one rule. They go in. They don't come out.", IH(cam=(1.2, 1.35, 960, 640)), post=[("splash25", 960, 620), H_(6, 560, 0.6, 23, 1, 600, 1300, 30, 1)], shake=3, fx=[T("GONE", 1450, 250, 140, 0.15)]),
 S("Behind me the helicopter is lifting off, tilted, a zombie hanging from one skid. Kane is shouting at the pilot. Then it's gone over the trees.", LM(cam=(1.0, 1.15, 960, 500)), pre=[HELI(1300, 420, 0.5, 120)], post=[H_(20, 820, 0.55, 15, -1, -300, 2300, 30, 3)], shake=3, fx=[T("GONE", 1450, 600, 140, 0.15)]),
 S("Caleb and Daniels drag me and the crate to the truck. Ruth throws her big coat over me. My teeth are clacking so hard I can't talk.", TC(cam=(1.2, 1.35, 900, 650)), post=[("shiver25", 900, 560), ("crates24", 1400, 900, 1)], a=[(N, 900, "sit", "scared", 1, 0.9, None, 860), (RU, 1150, "hug", "worried", -1)], fx=[T("SO COLD", 1450, 250, 130, 0.15, "#a5d8ff")]),
 S("Ruth turns the heater all the way up. Wet clothes off, she says, dry coat on, right now. Wet clothes steal your heat. Every minute counts.", TC(cam=(1.4, 1.6, 1000, 650)), post=[("shiver25", 900, 560)], a=[(RU, 1150, "point", "determined", -1), (N, 900, "sit", "scared", 1, 0.9, None, 860)], fx=[T("HEATER", 1450, 250, 130, 0.15, "#ffa94d")]),
 S("But we have it. Two crates now. Fifty-nine doses plus sixty. A hundred and nineteen. And Biscuit is sitting on my feet, keeping them warm.", TC(cam=(1.4, 1.6, 1000, 650)), post=[("crates24", 1250, 900, 2), DOG(900, "happy", False, 0.7)], fx=[T("119", 1450, 250, 150, 0.15, "#c6ff3d")]),
 S("Tommy wraps his arms around Biscuit and whispers into her fur: good girl, good girl, good girl. She licks his face until he laughs.", TC(cam=(1.6, 1.8, 900, 650)), post=[DOG(950, "happy", False, 0.75)], a=[(TM, 800, "hug", "happy", 1)], fx=[T("GOOD GIRL", 1450, 250, 120, 0.15, "#c6ff3d")]),
 S("Then Ruth's radio crackles. A woman's voice. Mira, the scientist who led the three hundred people out of the dam. She's whispering.", TC(cam=(1.5, 1.7, 960, 600)), post=[("radio23", 960, 700)], a=[(RU, 1200, "phone", "worried", -1)], fx=[T("MIRA?", 1450, 250, 140, 0.15, "#ffe066")]),
 S("We're at Ruth's old sawmill. The zombies found us. The doors won't hold much longer. Please. Whoever has the doses. Hurry.", RR(cam=(1.0, 1.12)), post=[H_(30, 900, 0.65, 16, -1, -300, 2300, 30, 3), ("eyesdark", 40, 17, 600, 1000)], shake=4, fx=[T("HURRY", 1450, 250, 140, 0.1, "#e03131")]),
 S("And I'm soaking wet, shaking, with blue lips, in a truck in the snow. And Kane's helicopter is still flying north to wherever she's going.", TC(cam=(1.3, 1.45, 900, 650)), post=[("shiver25", 900, 560)], a=[(N, 900, "sit", "worried", 1, 0.9, None, 860)], fx=[T("DECIDE", 1450, 250, 140, 0.15, "#e03131")]),
 S("Jackson says: the sawmill is fifteen minutes away. Tommy says: Niko can't stop shaking. Caleb points at the sky: and that's Kane, still in sight.", TC(cam=(1.2, 1.35, 900, 600)), pre=[HELI(1300, 260, 0.25)], a=[(J, 600, "point", "determined", 1), (TM, 1100, "stand", "worried", -1)], fx=[T("3 CHOICES", 1450, 600, 120, 0.15, "#ffe066")]),
 S("So what do we do? Race to the sawmill with a hundred and nineteen doses? Warm me up first, before the cold takes me? Or follow Kane's helicopter? Tell me in the comments.", card="question25"),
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
