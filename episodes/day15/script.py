# Day 15 — THE ICE ROAD. Dopamine loops:
# LOOP 1 (base): stakes — Brooks has 1 password try left at sunrise, wrong = drive erases itself forever; then he comes for the dog / question — how do we cross 200 miles before sunrise? / twist — Hayes: the vaccine needs the island lab too, so both choices are the same road; Ortiz stows away with pancakes / hook — sign: ICE ROAD CLOSED.
# LOOP 2 (ice road): stakes — 5-ton snowcat on lake ice / question — will the ice hold? / twist — the scary booming is normal; the real danger is the silent crack — the snowcat sinks with our supplies / hook — 3 miles on foot, night, -30.
# LOOP 3 (walk + shack): stakes — frostbite in 30 minutes, Tommy's fingers white / question — can we make it 3 miles? / twist — the dog finds a warm fishing shack… with a frozen fisherman zombie that thaws / hook — the white helicopter on the island.
# LOOP 4 (island lab): stakes — sunrise in 40 min, attempt 3 / question — how do we get past the electric fence and to Brooks? / twist — the fence is dead, the lab is overrun; Brooks never needed the password — he needs the dog's blood / hook — "Hello, Niko."
# LOOP 5 (finale): stakes — Brooks's men go for the dog / question — can we stop them? / twist — we save the dog and the drive, but Brooks takes Tommy instead / hook — question for comments.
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
HP = mk("helipad", 0.3, [("snow", 0.4)])
MP = mk("motorpool", 0.3)
IR = mk("iceroad", 0.3, [("snow", 0.5)])
IN = mk("icenight", 0.35, [("snow", 0.6)])
SH = mk("shack", 0.35)
SO = mk("shore", 0.35, [("snow", 0.5)])
LC = mk("lab_corr", 0.35)
VE = mk("vent", 0.4)
SV = mk("server", 0.35)
VA = mk("vault", 0.3)

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, DN, CK, HY = "guard", "soldier", "cook", "doctor"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [ZD, Z, ZD, ZW]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]

MUSIC = [(None, "Night Attack"), ("The lake.", "Dark Hallway"), ("We walk.", "Horror Suspense"),
         ("The island.", "Hidden Truth"), ("Boots in the corridor.", "Night Attack")]

LINES = [
 # ================= LOOP 1 — the clock
 S("Carter's radio crackles at midnight. It's Brooks. And he's not talking to us. He's talking to his pilot.", HP(cam=(1.6, 1.8, 900, 560)), post=[("radio", 900, 560)], a=[(N, 700, "stand", "shock", 1)], fx=[T("*crackle*", 1350, 300, 110, 0.2, "#ffffff")]),
 S("He says: password, try two. Wrong. One try left. If the third one is wrong, the drive erases itself. Forever.", HP(cam=(1.8, 2.0, 900, 560)), post=[("radio", 900, 560)], shake=3, fx=[T("1 TRY LEFT", 1350, 300, 120, 0.2, "#e03131")]),
 S("Forever means no cure. Not for Tommy, not for anybody.", HP(cam=(1.4, 1.5, 700, 640)), a=[(TM, 600, "stand", "scared", 1), (N, 800, "stand", "worried", -1)], fx=[T("NO CURE", 1350, 300, 130, 0.3, "#e03131")]),
 S("Then Brooks says: I try the last one at sunrise. If it fails, we go back for the dog.", HP(cam=(1.8, 2.0, 900, 560)), post=[("radio", 900, 560), DOG(1200, "scared", s=0.6)], fx=[("sunclock", "6:40"), T("THE DOG", 1400, 300, 120, 0.3, "#e03131")]),
 S("Sunrise is at six forty. The island is two hundred miles north. We have six hours.", card="title15"),
 S("Daniels shakes his head. The highway north is buried under snow. No truck can get through.", MP(cam=(1.4, 1.5, 1000, 640)), a=[(DN, 1000, "think", "worried", -1)], fx=[("sunclock", "6:40"), T("BLOCKED", 600, 300, 130, 0.3, "#e03131")]),
 S("Then he smiles. But a snowcat can. The army has one. Orange, ugly, and it eats snow for breakfast.", MP(cam=(1.0, 1.08)), post=[("snowcat", 1350, F, 0.9, -1)], a=[(DN, 700, "point", "happy", 1)], fx=[("sunclock", "6:40"), T("SNOWCAT", 700, 300, 130, 0.3, "#ff922b")]),
 S("Mira grabs my arm. She says: Niko, we can't leave. Tommy's blood is our cure. We should make a vaccine here.", MP(cam=(1.4, 1.5, 800, 640)), a=[(M, 800, "point", "worried", 1), (N, 1000, "stand", "worried", -1)], fx=[("sunclock", "6:40"), T("STAY?", 1400, 300, 130, 0.3)]),
 S("Doctor Hayes, still holding an ice pack on his head, says the worst thing possible.", MP(cam=(1.4, 1.5, 1100, 640)), a=[(HY, 1100, "stand", "sad", -1)], fx=[("sunclock", "6:40"), T("...", 700, 300, 150, 0.4)]),
 S("We can't make a vaccine here. We need a machine called a centrifuge. The only one left is in the GenVita lab. On the island.", MP(cam=(1.6, 1.8, 1100, 600)), a=[(HY, 1100, "point", "worried", -1)], fx=[("sunclock", "6:40"), T("ON THE ISLAND", 700, 300, 110, 0.3, "#e03131")]),
 S("So both roads lead to the same place. The island. Same lab. Same Brooks.", MP(cam=(1.0, 1.08)), post=[("snowcat", 1350, F, 0.9, -1)], a=[(N, 600, "stand", "determined", 1), (M, 450, "stand", "determined", 1)], fx=[("sunclock", "6:40"), T("ONE ROAD", 1000, 280, 130, 0.3, "#c6ff3d")]),
 S("Six of us climb in. Me, Mira, Tommy, Jackson, Doctor Hayes, and the dog. Daniels drives.", MP(cam=(1.2, 1.3, 1300, 640)), post=[("snowcat", 1350, F, 0.9, -1)], fx=[("sunclock", "6:40"), T("GO!", 700, 300, 150, 0.2)]),
 S("Ten minutes later, something in the back seat sneezes. And it's not the dog.", MP(cam=(1.6, 1.8, 1300, 560)), post=[("snowcat", 1350, F, 0.9, -1)], fx=[("sunclock", "6:40"), T("ACHOO!", 700, 300, 140, 0.2, "#ffe066")]),
 S("It's Sergeant Ortiz, the cook. Under a blanket. With a whole box of pancakes. She says: you kids can't fight on an empty stomach.", MP(cam=(1.4, 1.5, 900, 640)), a=[(CK, 900, "wave", "happy", 1)], fx=[("sunclock", "6:40"), T("PANCAKES!", 1400, 300, 120, 0.3, "#ffe066")]),
 S("Five hours of snow later, the headlights hit a sign at the edge of a frozen lake. Ice road. Closed. Unsafe.", IR(cam=(1.2, 1.3, 600, 640)), post=[("snowcat", 400, F, 0.7, 1)], fx=[("sunclock", "6:40"), T("ICE ROAD CLOSED", 1300, 300, 100, 0.3, "#e03131")]),
 # ================= LOOP 2 — the ice
 S("The lake. The island is out there in the middle. Forty miles of ice. And our snowcat weighs five tons.", IR(cam=(1.0, 1.08)), post=[("snowcat", 400, F, 0.7, 1)], fx=[("sunclock", "6:40"), T("5 TONS", 1300, 300, 140, 0.3, "#e03131")]),
 S("Jackson jumps out with an ice drill. Zzzzzz. He measures. Fourteen inches.", IR(cam=(1.4, 1.5, 900, 700)), post=[("drill", 900, F, '14"')], a=[(J, 760, "reach", "determined", 1)], fx=[("sunclock", "6:40"), T("ZZZZZ", 1400, 300, 120, 0.1, "#ffffff")]),
 S("Is fourteen inches enough? Here's the real rule. On new clear ice you need four inches to walk, about five to seven for a snowmobile, nine to twelve for a car.", card="icefact"),
 S("And thirteen to seventeen for a truck. On white, snowy ice, you double it. We are a truck. On the edge.", card="icefact"),
 S("Daniels says: we drive slow, doors open, seatbelts off. If we go through, we jump.", IR(cam=(1.4, 1.5, 500, 640)), post=[("snowcat", 500, F, 0.7, 1)], a=[(DN, 800, "point", "determined", -1)], fx=[("sunclock", "6:40"), T("DOORS OPEN", 1300, 300, 110, 0.3)]),
 S("We crawl across the ice. Ten miles. Twenty. Then the lake starts to make noise.", IR(cam=(1.0, 1.08)), post=[("snowcat", (200, 900), F, 0.7, 1)], fx=[("sunclock", "6:40"), T("BOOOOM", 1400, 300, 140, 0.2, "#1c7ed6")]),
 S("A deep boom under us. Like a giant drum. Then a long whale song. Tommy grabs the dog. Hayes grabs Ortiz's pancakes.", IR(cam=(1.4, 1.5, 900, 700)), post=[("snowcat", 900, F, 0.7, 1)], shake=6, fx=[("sunclock", "6:40"), T("WHOOOO", 1400, 300, 130, 0.2, "#ffffff")]),
 S("But the booming isn't the danger. Frozen lakes boom all the time. Ice grows and shrinks when the temperature changes, and the cracking echoes like a drum.", card="singfact"),
 S("The real danger is quiet. Jackson sees it first. A dark line in the ice ahead. And it's running toward us.", IR(cam=(1.2, 1.3, 1100, 760)), post=[("snowcat", 700, F, 0.7, 1), ("icecrack", 1700, 1000, 900, 920)], fx=[("sunclock", "6:40"), T("CRACK!", 1500, 300, 140, 0.1, "#e03131")]),
 S("Daniels yells: out! We jump. The dog flies over the snow. I land on my face.", IR(cam=(1.0, 1.08)), post=[("snowcat", 900, F, 0.7, 1), DOG(400, "bark", run=True, s=0.6)], a=[(N, 250, "lie", "shock", 1, 1.0, None, F), (M, 500, "run", "scared", -1), (TM, 650, "run", "scared", -1)], shake=10, fx=[("sunclock", "6:40"), T("OUT!", 1400, 300, 150, 0.1)]),
 S("Behind me, the snowcat tilts. Slowly. Then fast. Black water swallows it. With the food, the blankets, and Carter's radio.", IR(cam=(1.2, 1.3, 1000, 760)), post=[("sink", 1000, F, 0.7)], shake=5, fx=[("sunclock", "6:40"), T("SPLOOSH", 600, 300, 140, 0.2, "#1c7ed6")]),
 S("Ortiz is holding the box of pancakes over her head. She saved the pancakes. Of course she did.", IR(cam=(1.4, 1.5, 700, 640)), a=[(CK, 700, "arms_up", "happy", 1)], fx=[("sunclock", "6:40"), T("SAVED!", 1300, 300, 130, 0.3, "#ffe066")]),
 S("Three miles to the island. On foot. At night. Thirty below.", IN(cam=(1.0, 1.08)), fx=[("sunclock", "6:40"), T("-30°", 1350, 300, 160, 0.3, "#74c0fc")]),
 # ================= LOOP 3 — the cold walk
 S("We walk. The wind cuts my face like sand. After ten minutes, I can't feel my nose.", IN(cam=(1.2, 1.3, 800, 700)), a=[(N, (500, 900), "walk", "sad", 1), (M, (300, 700), "walk", "sad", 1)], post=[("wind",)], fx=[("sunclock", "6:40"), T("WHOOSH", 1400, 300, 130, 0.2, "#ffffff")]),
 S("Tommy holds up his hand. The tips of his fingers are white. Hayes goes pale. That's frostbite. Starting.", IN(cam=(1.8, 2.0, 700, 600)), a=[(TM, 700, "reach", "scared", 1), (HY, 900, "stand", "shock", -1)], fx=[("sunclock", "6:40"), T("WHITE FINGERS", 1350, 300, 100, 0.3, "#74c0fc")]),
 S("Here's how fast it happens. When the wind chill is twenty below Fahrenheit, about minus twenty-nine Celsius, bare skin can freeze in thirty minutes.", card="frostfact"),
 S("And we've already walked twenty. Tommy puts his hands in the dog's fur. Hayes puts Tommy's hands in his armpits. Nobody laughs.", IN(cam=(1.4, 1.5, 800, 700)), post=[DOG(700, "happy", s=0.6)], a=[(TM, 800, "crouch", "sad", -1), (HY, 1000, "hug", "worried", -1)], fx=[("sunclock", "6:40"), T("WARM UP", 1400, 300, 120, 0.3)]),
 S("Then the dog stops. Ears up. She barks once and runs off into the dark.", IN(cam=(1.2, 1.3, 1000, 760)), post=[DOG((900, 1700), "bark", run=True, s=0.6)], fx=[("sunclock", "6:40"), T("WOOF!", 900, 300, 140, 0.2, "#ffe066")]),
 S("We follow her paw prints. And there it is. A tiny wooden fishing shack on the ice. With smoke coming out of the chimney.", IN(cam=(1.2, 1.3, 1300, 700)), post=[("steam", 1500, 600)], fx=[("sunclock", "6:40"), T("SMOKE!", 900, 300, 140, 0.3, "#ffe066")]),
 S("Smoke means fire. Fire means warm. I don't care who's inside. I open the door.", SH(cam=(1.0, 1.08)), a=[(N, 300, "walk", "determined", 1)], fx=[("sunclock", "6:40"), T("WARM!", 1300, 300, 140, 0.3, "#ff922b")]),
 S("The stove is still burning. A fishing hole in the floor. Two fishing rods. And nobody here. Lucky.", SH(cam=(1.2, 1.3, 1100, 640)), post=[("fire", 1510, 720, 0.3)], a=[(N, 900, "stand", "happy", 1), (TM, 1150, "crouch", "happy", 1)], fx=[("sunclock", "6:40"), T("LUCKY?", 700, 300, 130, 0.3)]),
 S("Not lucky. Something is lying under a pile of coats in the corner. Something with green fingers.", SH(cam=(1.6, 1.8, 400, 760)), a=[(Z, 400, "lie", "neutral", 1, 1.0, None, F)], fx=[("sunclock", "6:40"), T("GREEN FINGERS", 1300, 300, 100, 0.3, "#8ce99a")]),
 S("The fisherman froze solid out here weeks ago. And now the stove is thawing him out.", SH(cam=(1.8, 2.0, 400, 760)), a=[(Z, 400, "lie", "neutral", 1, 1.0, None, F)], post=[("steam", 400, 800)], fx=[("sunclock", "6:40"), T("drip... drip...", 1300, 300, 90, 0.3, "#74c0fc")]),
 S("His eyes open. Red. He sits up with a crunch, like a bag of frozen peas.", SH(cam=(1.4, 1.5, 500, 640)), a=[(Z, 500, "zstand", "neutral", 1)], shake=5, fx=[("sunclock", "6:40"), T("CRUNCH", 1300, 300, 140, 0.1, "#ffffff")]),
 S("He lunges at Tommy. Ortiz hits him with the pancake box. Jackson pushes. The zombie slides across the floor and drops into the fishing hole. Plop.", SH(cam=(1.0, 1.08)), a=[(Z, (700, 500), "zwalk", "neutral", -1), (CK, 900, "reach", "angry", -1), (J, 1100, "reach", "angry", -1)], shake=8, fx=[("sunclock", "6:40"), T("PLOP!", 600, 300, 150, 0.1, "#1c7ed6")]),
 S("Hayes puts the lid on the hole and sits on it. Ortiz checks the pancakes. Still perfect.", SH(cam=(1.4, 1.5, 600, 700)), a=[(HY, 500, "sit", "worried", 1), (CK, 750, "stand", "happy", -1)], fx=[("sunclock", "6:40"), T("PERFECT", 1300, 300, 120, 0.3, "#ffe066")]),
 S("We warm Tommy's hands at the stove, slowly. His fingers turn pink. He screams at the pain. Pain is good. Pain means alive.", SH(cam=(1.4, 1.5, 1300, 640)), post=[("fire", 1510, 720, 0.3)], a=[(TM, 1250, "reach", "sad", 1)], fx=[("sunclock", "6:40"), T("PINK!", 800, 300, 140, 0.3, "#ff8787")]),
 S("Through the little window I see the island. A searchlight sweeping the ice. And on the roof, a white helicopter.", SH(cam=(1.3, 1.4, 970, 450)), a=[(N, 700, "stand", "shock", 1)], fx=[("sunclock", "6:40"), T("THE CHOPPER", 1400, 650, 120, 0.3, "#e03131")]),
 # ================= LOOP 4 — the island
 S("The island. Forty minutes to sunrise. A tall fence all around the lab. Yellow signs. Danger. High voltage.", SO(cam=(1.0, 1.08)), fx=[("sunclock", "6:40"), T("40 MIN", 400, 200, 120, 0.3, "#ffa94d")]),
 S("How do we get through an electric fence with no tools, no radio, and a box of pancakes?", SO(cam=(1.4, 1.5, 350, 760)), post=[("fence_spark", 600, 720)], a=[(N, 450, "think", "worried", 1)], fx=[("sunclock", "6:40"), T("HOW?", 1400, 300, 150, 0.3)]),
 S("Jackson throws a snowball at the wire. No spark. He touches it with a stick. Nothing. He grabs it with his glove.", SO(cam=(1.4, 1.5, 600, 760)), a=[(J, 600, "reach", "scared", 1)], fx=[("sunclock", "6:40"), T("NOTHING...", 1400, 300, 120, 0.3)]),
 S("The fence is dead. No power. And the gate is wide open. That's not a good sign. That's a terrible sign.", SO(cam=(1.0, 1.08)), fx=[("sunclock", "6:40"), T("TOO EASY", 450, 200, 120, 0.3, "#e03131")]),
 S("We slip inside. The lab hallway smells like bleach and rotten meat. Papers everywhere. A broken coffee machine.", LC(cam=(1.0, 1.08)), a=[(N, 400, "tiptoe", "scared", 1), (M, 250, "tiptoe", "scared", 1)], fx=[("sunclock", "6:40"), T("BLEACH", 1400, 300, 120, 0.3)]),
 S("Then I see them. People in white lab coats, standing still in the dark. Facing the wall. Swaying.", LC(cam=(1.2, 1.3, 1200, 640)), a=HORDE([1050, 1250, 1450, 1650], walk=False), fx=[("sunclock", "6:40"), T("SCIENTISTS", 700, 300, 120, 0.3, "#8ce99a")]),
 S("The GenVita scientists. The people who made the virus. The virus got them too.", LC(cam=(1.4, 1.5, 1350, 600)), a=HORDE([1150, 1350, 1550], walk=False), fx=[("sunclock", "6:40"), T("KARMA", 800, 300, 140, 0.3, "#e03131")]),
 S("Mira points up. An air vent. We leave the dog with Tommy, Ortiz and Hayes behind a desk. Jackson lifts me in.", LC(cam=(1.4, 1.5, 600, 500)), a=[(M, 600, "point", "determined", 1), (J, 800, "reach", "determined", -1)], fx=[("sunclock", "6:40"), T("THE VENT", 1300, 300, 130, 0.3)]),
 S("I crawl through the vent. Dust in my mouth. Below me, through a grate, I see a room full of blinking computers.", VE(cam=(1.0, 1.08)), fx=[("sunclock", "6:40"), T("crawl... crawl...", 1300, 300, 90, 0.3, "#ffffff")]),
 S("Brooks is sitting at a terminal. The hard drive is plugged in. The screen says: attempt three of three.", SV(cam=(1.2, 1.3, 960, 560)), a=[(B, 700, "sit", "angry", 1)], fx=[("sunclock", "6:40"), T("3 / 3", 1500, 300, 150, 0.3, "#e03131")]),
 S("Professor Vetrova is tied to a chair next to him. Brooks says: one more chance, Professor. The name of the dog.", SV(cam=(1.2, 1.3, 1100, 640)), a=[(B, 900, "point", "angry", 1), (V, 1300, "sit", "sad", -1)], fx=[("sunclock", "6:40"), T("THE NAME", 700, 300, 130, 0.3)]),
 S("Vetrova looks at him and smiles. She says: it starts with B. That's all you get.", SV(cam=(1.6, 1.8, 1300, 600)), a=[(V, 1300, "sit", "happy", -1)], fx=[("sunclock", "6:40"), T("B...", 900, 300, 160, 0.3, "#ffe066")]),
 S("And then Brooks laughs. He takes the drive out and drops it on the desk. He says: keep your password.", SV(cam=(1.4, 1.5, 900, 600)), a=[(B, 900, "stand", "happy", 1)], fx=[("sunclock", "6:40"), T("WHAT?", 1400, 300, 150, 0.2)]),
 S("I don't need the formula. I need the dog. Her blood is batch zero. She IS the cure. I'll make my own.", SV(cam=(1.6, 1.8, 900, 600)), a=[(B, 900, "point", "angry", 1)], shake=3, fx=[("sunclock", "6:40"), T("SHE IS THE CURE", 1400, 300, 90, 0.3, "#e03131")]),
 S("My stomach drops. The dog was never the key to the drive. The dog was the prize. And she's downstairs. With Tommy.", VE(cam=(1.6, 1.8, 960, 600)), fx=[("sunclock", "6:40"), T("THE PRIZE", 1300, 300, 130, 0.3, "#e03131")]),
 S("I lean closer to the grate. It creaks. Brooks looks up, right at me. He says: hello, Niko.", SV(cam=(2.0, 2.2, 900, 520)), a=[(B, 900, "stand", "angry", 1)], shake=4, fx=[("sunclock", "6:40"), T("HELLO, NIKO", 1400, 300, 110, 0.3, "#e03131")]),
 # ================= LOOP 5 — the finale
 S("He grabs his radio. He says: two men to the main hall. Find a kid with a dog. Take the dog. Now.", SV(cam=(1.4, 1.5, 900, 600)), a=[(B, 900, "phone", "angry", 1)], fx=[("sunclock", "6:40"), T("TAKE THE DOG", 1400, 300, 110, 0.3, "#e03131")]),
 S("I kick the grate. It falls on Brooks's head. Bonk. I drop down after it. Right on top of him.", SV(cam=(1.0, 1.08)), a=[(N, 900, "lie", "angry", 1, 1.0, None, 760), (B, 900, "lie", "shock", -1, 1.0, None, F)], shake=10, fx=[("sunclock", "6:40"), T("BONK!", 1400, 300, 160, 0.1)]),
 S("I grab the hard drive. I cut Vetrova's ropes with a broken coffee mug. She says: run, Niko, run to the safe room.", SV(cam=(1.4, 1.5, 1200, 640)), a=[(N, 1100, "reach", "determined", 1), (V, 1300, "stand", "worried", -1)], fx=[("sunclock", "6:40"), T("THE DRIVE!", 700, 300, 130, 0.3, "#c6ff3d")]),
 S("Boots in the corridor. Brooks's two men. And all the noise wakes up the scientists.", LC(cam=(1.0, 1.08)), a=[(B, 400, "run", "angry", 1), (B, 600, "run", "angry", 1)] + HORDE([1300, 1500, 1700]), shake=4, fx=[("sunclock", "6:40"), T("STOMP STOMP", 1400, 300, 110, 0.2)]),
 S("The men run straight into the lab coats. Screaming. Shooting. The scientists don't care about rank.", LC(cam=(1.2, 1.3, 1100, 640)), a=[(B, 900, "scared", "shock", 1)] + HORDE([1100, 1300]), shake=8, fx=[("flash", 0.1), T("BANG BANG", 600, 300, 130, 0.1, "#ffffff")]),
 S("Jackson waves from the end of the hall. Safe room. This way. Mira has the dog's leash. Ortiz has the pancakes. Hayes has Vetrova.", LC(cam=(1.0, 1.08)), post=[DOG(700, "bark", run=True, s=0.6)], a=[(J, 300, "wave", "determined", 1), (M, 550, "run", "scared", -1), (CK, 850, "run", "scared", -1)], fx=[("sunclock", "6:40"), T("THIS WAY!", 1400, 300, 120, 0.2)]),
 S("We fall into the safe room. Jackson spins the big steel wheel. The vault door shuts. Clang.", VA(cam=(1.0, 1.08)), a=[(J, 600, "reach", "determined", 1), (N, 1300, "lie", "shock", -1, 1.0, None, F)], shake=8, fx=[("sunclock", "6:40"), T("CLANG!", 1450, 300, 150, 0.1)]),
 S("I count heads. Mira. Jackson. Hayes. Ortiz. Vetrova. The dog, licking my face. And the hard drive in my hand.", VA(cam=(1.2, 1.3)), post=[DOG(1100, "happy", s=0.6)], a=[(M, 500, "stand", "happy", 1), (J, 700, "stand", "happy", 1), (V, 1400, "stand", "happy", -1), (CK, 1600, "stand", "happy", -1)], fx=[("sunclock", "6:40"), T("1, 2, 3...", 1400, 300, 110, 0.3)]),
 S("Six. Wait. Six. We should be seven.", VA(cam=(1.6, 1.8, 960, 560)), a=[(N, 960, "freeze", "shock", 1)], shake=3, fx=[("sunclock", "6:40"), T("WHERE IS TOMMY?", W/2, 300, 110, 0.2, "#e03131")]),
 S("Where is Tommy?", VA(cam=(2.0, 2.2, 960, 520)), a=[(N, 960, "scared", "shock", 1)], fx=[T("TOMMY?!", W/2, 300, 160, 0.1, "#e03131")]),
 S("The little screen by the door shows the roof camera. The sun is coming up. The white helicopter is spinning its blades.", HP(cam=(1.0, 1.08)), post=[("heli", 1100, 600, 1.0), ("wind",)], fx=[T("SUNRISE", 500, 300, 130, 0.3, "#ffa94d")]),
 S("Brooks is climbing in, blood on his forehead. And he's dragging Tommy by the hood.", HP(cam=(1.4, 1.5, 1000, 640)), post=[("heli", 1100, 600, 1.0)], a=[(B, 900, "carry", "angry", 1), (TM, 1050, "scared", "shock", 1)], shake=4, fx=[T("TOMMY!", 500, 300, 150, 0.2, "#e03131")]),
 S("He didn't get the dog. So he took the boy whose blood fights the virus too.", HP(cam=(1.6, 1.8, 1000, 600)), post=[("heli", 1100, 600, 1.0)], fx=[T("PLAN B", 500, 300, 150, 0.3, "#e03131")]),
 S("The helicopter lifts off into the orange sky. Tommy presses his hand against the window. And I can't do anything.", HP(cam=(1.0, 1.08)), post=[("liftoff", 1100, 600, -300, 1.0), ("wind",)], shake=5, fx=[T("NO!", 500, 300, 170, 0.2, "#e03131")]),
 S("We have the drive. We have the dog. We have the lab and the machine. But Brooks has Tommy.", VA(cam=(1.0, 1.08)), post=[DOG(1100, "scared", s=0.6)], a=[(N, 900, "stand", "angry", 1), (M, 700, "stand", "sad", 1)], fx=[T("BROOKS HAS TOMMY", W/2, 300, 100, 0.3, "#e03131")]),
 S("Do we chase the helicopter and save Tommy? Trade the dog for him? Or stay here and make the cure first? What would you do? Write it in the comments.", card="question15"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
