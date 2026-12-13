# Day 18 — THE ULTIMATUM. Dopamine loops ("с крючками"):
# LOOP 1 (wreck, night): stakes — Daniels bitten, 10-minute timer, zombies on the windows / question — dose now or wait? / twist — we wait, green veins climb his wrist: he is NOT immune; Mira injects at minute 8 and it works — 2 doses left / hook — a window cracks.
# LOOP 2 (night ice): stakes — 15 zombies around the wreck / question — how do we get rid of them in the dark? / twist — they follow light: Jackson fires a flare over the open water lead, the zombies walk after it into the black water; Niko slips into the water himself — 1-10-1, Jackson pulls him out / hook — at dawn, an engine in the sky.
# LOOP 3 (dawn): stakes — GenVita search plane, we're a red wreck on white ice / question — hide or run? / twist — Daniels reads its expanding-square pattern and times the gaps; the plane drops a radio on a parachute / hook — a woman's voice: bring the boy to Station Zero in 48 hours… and "your professor Vetrova is with us."
# LOOP 4 (sun on ice): stakes — walk 3 miles to the lab island in blinding sun / question — why can't Mira see? / twist — snow blindness; tape slit goggles / hook — the lab is silent… too silent.
# LOOP 5 (lab): stakes — maybe zombies inside / question — is Vetrova really gone? / twist — vault open, note in her handwriting: Station Zero is the old dam; with its big machine one dog = 1,000 doses / hook — question for comments.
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
CP = mk("cockpit", 0.35)
NL = mk("nightlake", 0.35)
OL = mk("openlead", 0.35)
DL = mk("dawnlake", 0.3)
SI = mk("sunice", 0.2, [("glare",)])
LC = mk("lab_corr", 0.35)
VA = mk("vault", 0.35)
CL = mk("centlab", 0.3)

N, M, TM, J = "niko", "mira", "tema", "palych"
DN, CK, HY = "soldier", "cook", "doctor"
Z, ZW, ZD = "zombie", "zwoman", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [ZD, ZD, ZW, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]
WRECK = ("iceheli", 900, 900, 1.2, 0.0, 0)
C48 = ("clock18", "STATION ZERO: 48 HOURS")

MUSIC = [(None, "Night Attack"), ("So what now?", "Dark Hallway"), ("Dawn.", "Hidden Truth"),
         ("The radio crackles.", "Horror Suspense"), ("Three miles", "Dark Hallway"), ("The vault door", "Hidden Truth")]

LINES = [
 # ================= LOOP 1 — Daniels
 S("Ten minutes. That's how long it takes a bite to turn you. Daniels is holding his bleeding hand. And three golden vials are shaking in Mira's pocket.", CP(cam=(1.4, 1.5, 960, 600)), a=[(DN, 960, "sit", "sad", 1)], post=[("vials", 960, 420, 3)], fx=[("clock18", "DANIELS: 10:00"), T("10 MIN", 1450, 300, 140, 0.2, "#ff6b6b")]),
 S("Outside, fifteen zombie scientists are slapping the windows of our crashed helicopter. Bang. Bang. Bang.", NL(cam=(1.0, 1.08)), post=[WRECK], a=HORDE([600, 750, 1100, 1250]), shake=4, fx=[T("BANG BANG", 1450, 300, 120, 0.1, "#ffffff")]),
 S("Day eighteen.", card="title18"),
 S("Daniels says it again: don't waste a dose on me. Tommy lived. Maybe I will too. Give me five minutes.", CP(cam=(1.6, 1.8, 960, 560)), a=[(DN, 960, "sit", "determined", 1)], fx=[("clock18", "DANIELS: 9:00"), T("5 MINUTES", 1450, 300, 120, 0.3)]),
 S("So we wait. Nobody talks. Biscuit puts her head on his knee. Hayes holds a flashlight on the bite.", CP(cam=(1.2, 1.3, 960, 640)), post=[DOG(1150, "sad", s=0.6)], a=[(DN, 900, "sit", "sad", 1), (HY, 1250, "crouch", "worried", -1)], fx=[("clock18", "DANIELS: 7:30"), T("...", 1450, 300, 160, 0.4)]),
 S("Minute five. Thin green lines start crawling up his wrist. Like ink spreading under the skin.", CP(cam=(1.8, 2.0, 960, 640)), post=[("veins", 990, 700, 1.0)], a=[(DN, 960, "sit", "scared", 1)], fx=[("clock18", "DANIELS: 5:00"), T("GREEN VEINS", 1450, 300, 120, 0.2, "#2b8a3e")]),
 S("Hayes shakes his head. Tommy never had that. He's not immune. Daniels whispers: okay. Okay. Do it.", CP(cam=(1.4, 1.5, 1100, 600)), a=[(HY, 1150, "crouch", "sad", -1), (DN, 900, "sit", "sad", 1)], fx=[("clock18", "DANIELS: 3:30"), T("NOT IMMUNE", 600, 300, 120, 0.3, "#e03131")]),
 S("Mira pulls out a vial. Her hands are shaking so hard Hayes has to hold the needle with her. In it goes.", CP(cam=(1.6, 1.8, 960, 560)), post=[("vials", 960, 420, 1)], a=[(M, 800, "reach", "scared", 1), (DN, 1050, "sit", "scared", -1)], fx=[("clock18", "DANIELS: 2:00"), T("INJECT", 1450, 300, 130, 0.2)]),
 S("One minute. His eyes flicker. Red. Brown. Red. I grab Tommy and pull him back, just in case.", CP(cam=(1.8, 2.0, 1050, 520)), a=[(DN, 1050, "sit", "angry", -1)], shake=3, fx=[("clock18", "DANIELS: 1:00"), T("RED?", 600, 300, 140, 0.2, "#e03131")]),
 S("Then he coughs, blinks, and says: why is everyone staring at me? The green lines are fading. Brown eyes. Daniels is back.", CP(cam=(1.2, 1.3, 960, 600)), a=[(DN, 960, "sit", "happy", 1)], fx=[("clock18", "DANIELS: SAFE"), T("HE'S BACK!", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("Ortiz cries. Jackson punches the ceiling and hurts his hand. Two doses left now.", CP(cam=(1.0, 1.08)), post=[("vials", 960, 420, 2)], a=[(CK, 700, "arms_up", "happy", 1), (J, 1250, "arms_up", "happy", -1)], fx=[T("2 DOSES", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Daniels stares at his own hand for a long time. Then he looks at Tommy and says: I owe you one, kid. Tommy says: you owe me two. You flew the helicopter.", CP(cam=(1.4, 1.5, 960, 600)), a=[(DN, 900, "sit", "happy", 1), (TM, 1150, "sit", "happy", -1)], fx=[T("I OWE YOU", 1450, 300, 120, 0.3, "#ffe066")]),
 S("And that's when we hear it. Crack. A spiderweb runs across the side window. A gray hand is pushing through.", CP(cam=(1.8, 2.0, 1400, 300)), shake=6, fx=[T("CRACK!", 600, 300, 150, 0.1)]),
 # ================= LOOP 2 — the flare
 S("So what now? Fifteen of them. Nine of us. One flare gun with two flares. And the glass won't last ten more minutes.", NL(cam=(1.0, 1.08)), post=[WRECK], a=HORDE([550, 700, 1150, 1300]), fx=[T("2 FLARES", 1450, 300, 130, 0.3, "#ff6b6b")]),
 S("A fire extinguisher to the face slows them down, so Jackson keeps one ready by the door. But there are fifteen of them, and only one extinguisher.", NL(cam=(1.2, 1.3, 900, 700)), post=[WRECK], a=[(J, 1250, "stand", "determined", -1)] + HORDE([600, 750]), fx=[T("ONLY ONE", 600, 300, 120, 0.3)]),
 S("Doctor Greene says quietly: they came to our fires. They come to light. They always go to light.", CP(cam=(1.4, 1.5, 960, 600)), a=[(ZD, 960, "sit", "worried", 1)], fx=[T("LIGHT", 1450, 300, 140, 0.3, "#ffe066")]),
 S("Then Daniels points south. Remember the open water? The crack in the lake the hovercraft flew over? It's half a mile that way.", CP(cam=(1.2, 1.3, 960, 600)), a=[(DN, 960, "point", "determined", 1)], fx=[T("OPEN WATER", 1450, 300, 120, 0.3, "#1c7ed6")]),
 S("I get it. Jackson gets it. He opens the door one inch, aims the flare gun high over the black water… and fires.", NL(cam=(1.2, 1.3, 900, 700)), post=[WRECK], a=[(J, 1250, "point", "determined", -1)], shake=4, fx=[T("FSSSHH!", 600, 300, 140, 0.1, "#ff6b6b")]),
 S("A red star hangs in the sky and slowly drifts down onto the far side of the crack. And every single zombie turns its head.", OL(cam=(1.0, 1.08)), post=[("flareglow", 1500, 640, 260)], a=HORDE([500, 700, 900], f=1), fx=[T("THEY TURN", 600, 300, 120, 0.3)]),
 S("They walk toward the light. Slow. Stiff. In a long line. They don't see the black water in front of them.", OL(cam=(1.0, 1.08)), post=[("flareglow", 1500, 640, 240)], a=HORDE([(400, 800), (600, 1000), (800, 1150)], f=1), fx=[T("WALK...", 600, 300, 120, 0.3)]),
 S("The first one steps off the edge. Splash. Then the second. Then the third. They sink like stones in their heavy lab coats.", OL(cam=(1.2, 1.3, 1000, 800)), post=[("flareglow", 1500, 640, 220), ("splash", 1050, 830)], fx=[T("SPLASH", 600, 300, 140, 0.1, "#74c0fc")]),
 S("I creep closer to make sure they're all gone. Bad idea. The ice under my boot goes soft. And then I'm in.", OL(cam=(1.4, 1.5, 900, 760)), post=[("splash", 900, 860)], a=[(N, 900, "scared", "shock", 1, 0.8, None, 900)], shake=8, fx=[T("NIKO!", 1450, 300, 150, 0.1, "#e03131")]),
 S("The cold hits like a hammer. My lungs gasp by themselves. I can't breathe. I can't think.", OL(cam=(1.8, 2.0, 900, 760)), post=[("splash", 900, 870)], a=[(N, 900, "scared", "shock", 1, 0.8, None, 920)], shake=5, fx=[T("GASP", 1450, 300, 150, 0.1, "#74c0fc")]),
 S("Survival experts teach a rule for this: one, ten, one. One minute of gasping before you can control your breath. About ten minutes of useful movement to get out. Up to an hour before the cold knocks you out.", card="coldfact"),
 S("It's a rough guide, not a stopwatch. But the lesson is clear: don't panic in the first minute — breathe, then get out fast.", card="coldfact"),
 S("I force myself to breathe. Slow. Then Jackson is lying flat on the ice, grabbing my hood. He drags me out like a wet fish.", OL(cam=(1.2, 1.3, 900, 760)), a=[(J, 700, "lie", "determined", 1, 1.0, None, 830), (N, 950, "lie", "scared", -1, 1.0, None, 840)], fx=[T("PULL!", 1450, 300, 140, 0.1)]),
 S("We spend the rest of the night in the wreck, all nine of us pressed together for warmth, me wrapped in every jacket we have.", CP(cam=(1.0, 1.08)), a=[(N, 960, "sit", "sad", 1), (TM, 1150, "sit", "happy", -1)], fx=[T("WARMTH", 1450, 300, 130, 0.3, "#ffd8a8")]),
 S("Nobody sleeps. Until the sky turns pink… and we hear an engine. Not a helicopter. A plane.", DL(cam=(1.0, 1.08)), post=[WRECK], fx=[T("ENGINE...", 1450, 300, 120, 0.3)]),
 # ================= LOOP 3 — the plane
 S("Dawn. A gray plane with a green logo. GenVita. Falcon. It flies low over the lake, then turns.", DL(cam=(1.0, 1.08)), post=[WRECK, ("plane", -200, 2100, 260, 0.9, 1)], fx=[T("FALCON", 600, 300, 140, 0.2, "#ff6b6b")]),
 S("Our helicopter is a bright red-and-white wreck on a white lake. We're the easiest thing to find on the planet.", DL(cam=(1.2, 1.3, 900, 800)), post=[WRECK], fx=[T("EASY TARGET", 1450, 300, 110, 0.3)]),
 S("But Daniels is watching the plane. Not scared. Counting. He says: look. Short leg. Turn. Longer leg. Turn. Longer again.", DL(cam=(1.2, 1.3, 1100, 640)), post=[("square", 1450, 400)], a=[(DN, 900, "point", "determined", 1)], fx=[T("COUNTING", 600, 300, 120, 0.3)]),
 S("That's an expanding square. Search planes use it when they know roughly where you are. They start at the last known spot and spiral outward, wider and wider.", card="searchfact"),
 S("Daniels flew these patterns himself. He knows exactly how long each leg takes. He says: every four minutes it's looking the other way. That's our window.", card="searchfact"),
 S("So we move in bursts. Run while the plane turns away. Freeze under white blankets when it comes back. Run. Freeze. Run.", DL(cam=(1.0, 1.08)), post=[("plane", 2000, 1400, 200, 0.6, -1)], a=[(N, (300, 700), "run", "worried", 1), (M, (150, 550), "run", "worried", 1)], fx=[T("RUN · FREEZE", 1450, 300, 110, 0.3)]),
 S("Then, on its last pass, the plane drops something. A small red parachute. It floats down and lands twenty feet away.", DL(cam=(1.0, 1.08)), post=[("package", 1100, 100, 860)], fx=[T("PARACHUTE", 600, 300, 120, 0.3, "#ff6b6b")]),
 S("A box. Inside, a radio. Already switched on. Jackson says: don't touch it. It's a trap. Tommy picks it up anyway.", DL(cam=(1.4, 1.5, 1000, 700)), a=[(TM, 1000, "stand", "worried", 1), (J, 750, "point", "angry", 1)], fx=[T("DON'T!", 1450, 300, 130, 0.2)]),
 S("The radio crackles. A woman's voice. Calm. Cold. This is Doctor Kane. I run GenVita now that Brooks is… indisposed.", DL(cam=(1.8, 2.0, 1000, 600)), a=[(TM, 1000, "stand", "scared", 1)], fx=[T("DR. KANE", 600, 300, 130, 0.2, "#e03131")]),
 S("Bring the boy to Station Zero in forty-eight hours. Do that, and three hundred people walk free. Don't, and they become my test subjects.", DL(cam=(1.6, 1.8, 1000, 600)), fx=[C48, T("48 HOURS", 1450, 300, 130, 0.2, "#ff6b6b")]),
 S("Then a pause. And she adds: oh, and your professor says hello. Then another voice, weak and tired. Niko… don't come…", DL(cam=(1.8, 2.0, 1000, 600)), shake=3, fx=[C48, T("VETROVA?!", 1450, 300, 130, 0.2, "#e03131")]),
 S("Click. Static. That was Professor Vetrova. The woman who made the cure. And GenVita has her.", DL(cam=(1.2, 1.3, 960, 640)), a=[(N, 960, "freeze", "shock", 1)], fx=[C48, T("THEY HAVE HER", 600, 300, 110, 0.3)]),
 # ================= LOOP 4 — sun on the ice
 S("I pick up the radio and press the button. I say: Kane, if you hurt her, I swear… But nobody answers. Just static. She already said everything she wanted to say.", DL(cam=(1.4, 1.5, 960, 600)), a=[(N, 960, "phone", "angry", 1)], fx=[C48, T("STATIC", 1450, 300, 130, 0.3)]),
 S("Three miles to the lab island. Hayes says: we need the lab. Food, warm clothes, and the machines. Whatever's left.", SI(cam=(1.0, 1.08)), a=[(HY, (300, 650), "walk", "determined", 1), (N, (150, 500), "walk", "worried", 1)], fx=[C48, T("3 MILES", 1450, 300, 130, 0.3)]),
 S("The sun comes up over the ice, and the whole world turns blinding white. It's like walking across a giant mirror.", SI(cam=(1.0, 1.08)), a=[(M, (300, 600), "walk", "worried", 1)], fx=[C48, T("BLINDING", 1450, 300, 130, 0.3, "#fab005")]),
 S("After an hour, Mira stops. She rubs her eyes. She says: everything's blurry. My eyes feel like they're full of sand.", SI(cam=(1.4, 1.5, 800, 640)), a=[(M, 800, "think", "sad", 1)], fx=[C48, T("SAND?", 1450, 300, 130, 0.3)]),
 S("It's snow blindness. Snow can reflect more than eighty percent of the sun's ultraviolet light — straight up into your eyes. It's basically a sunburn on the eye.", card="snowfact"),
 S("It's painful, it blurs your vision, and it happens even in freezing weather. That's why skiers and climbers wear dark goggles.", card="snowfact"),
 S("We have no goggles. So Hayes tears strips of black tape and cuts thin slits in them. We tape them over our eyes. Less light gets in. Mira can walk again.", SI(cam=(1.2, 1.3, 900, 640)), a=[(HY, 750, "reach", "determined", 1), (M, 1000, "stand", "happy", -1)], fx=[C48, T("TAPE GOGGLES", 1450, 300, 110, 0.3, "#c6ff3d")]),
 S("We look ridiculous. Tommy says we look like a gang of very cold ninjas. For the first time in days, everybody laughs.", SI(cam=(1.0, 1.08)), a=[(TM, 800, "arms_up", "happy", 1), (N, 1000, "stand", "happy", -1), (J, 1200, "stand", "happy", -1)], fx=[C48, T("NINJAS", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Then we reach the island. The lab door is wide open. Swinging in the wind. No sound at all.", LC(cam=(1.0, 1.08)), a=[(N, 500, "tiptoe", "worried", 1)], fx=[C48, T("SILENCE", 1450, 300, 130, 0.4)]),
 # ================= LOOP 5 — the lab
 S("Jackson goes first with a fire extinguisher. I go second with a mop. The hallways are wrecked. Papers everywhere. Broken glass. But no zombies.", LC(cam=(1.0, 1.08)), a=[(J, (300, 800), "walk", "determined", 1), (N, (150, 600), "tiptoe", "worried", 1)], fx=[C48, T("EMPTY?", 1450, 300, 130, 0.3)]),
 S("Greene was right. Every single one of them followed the light. They're at the bottom of the lake now.", LC(cam=(1.2, 1.3, 900, 640)), a=[(ZD, 900, "stand", "sad", 1)], fx=[C48, T("ALL GONE", 1450, 300, 130, 0.3)]),
 S("Ortiz runs to the kitchen and comes back with an armful of cans and a jar of peanut butter. We eat with our fingers. Best meal of my life.", CL(cam=(1.0, 1.08)), a=[(CK, 900, "carry", "happy", 1), (TM, 1150, "sit", "happy", -1)], fx=[C48, T("FOOD!", 1450, 300, 140, 0.2, "#ffe066")]),
 S("Then I remember. The safe room. The vault where Vetrova was hiding when we left for the weather station.", LC(cam=(1.6, 1.8, 960, 560)), a=[(N, 960, "think", "shock", 1)], fx=[C48, T("THE VAULT", 1450, 300, 130, 0.3)]),
 S("The vault door is open. The steel wheel is bent, like someone forced it from outside with a machine. Vetrova's blanket is on the floor.", VA(cam=(1.2, 1.3, 960, 600)), a=[(N, 700, "stand", "shock", 1)], fx=[C48, T("FORCED OPEN", 1450, 300, 110, 0.3, "#e03131")]),
 S("So she really is gone. GenVita came while we were away. Kane wasn't lying.", VA(cam=(1.4, 1.5, 960, 600)), a=[(N, 960, "sit", "sad", 1)], fx=[C48, T("GONE", 1450, 300, 140, 0.3)]),
 S("But Tommy is staring at the wall behind the door. Someone wrote on it in marker. Fast, shaky letters. Vetrova's handwriting.", VA(cam=(1.2, 1.3, 1300, 520)), post=[("wallmsg", 1450, 420)], a=[(TM, 1000, "point", "shock", 1)], fx=[C48, T("A MESSAGE", 600, 300, 120, 0.3, "#ffe066")]),
 S("Station Zero is the old dam. The big machine is there. With it, one dog's blood can make a thousand doses. Don't trade Tommy. V.", VA(cam=(1.5, 1.6, 1450, 430)), post=[("wallmsg", 1450, 420)], fx=[C48, T("1,000 DOSES", 600, 300, 120, 0.2, "#c6ff3d")]),
 S("A thousand doses. Enough to cure a whole city. And the only machine that can make them is inside the place where they want Tommy.", VA(cam=(1.2, 1.3, 960, 600)), post=[DOG(1200, "sad", s=0.6)], a=[(N, 900, "stand", "worried", 1)], fx=[C48, T("THE DAM", 1450, 300, 130, 0.3)]),
 S("Jackson says: the army base in the North Zone has soldiers and guns. We go there first and come back with help.", CL(cam=(1.2, 1.3, 900, 640)), a=[(J, 900, "point", "determined", 1)], fx=[C48, T("NORTH ZONE", 1450, 300, 120, 0.3, "#74c0fc")]),
 S("Mira says: forty-eight hours. By the time we get help, three hundred people could be gone. And Vetrova with them.", CL(cam=(1.2, 1.3, 1000, 640)), a=[(M, 1000, "stand", "worried", -1)], fx=[C48, T("300 PEOPLE", 600, 300, 120, 0.3, "#e03131")]),
 S("Everyone looks at me again. Like always. And Tommy squeezes my hand and says: I'm not scared. Let's go get them. Biscuit barks once, like she agrees. And somewhere far away, the clock is already ticking.", CL(cam=(1.6, 1.8, 960, 560)), a=[(TM, 1050, "stand", "determined", -1), (N, 850, "stand", "worried", 1)], fx=[C48, T("LET'S GO", 1450, 300, 130, 0.3, "#c6ff3d")]),
 S("Do we go straight to Station Zero to save Vetrova and the three hundred? Or north to the army base for help first? Tell me in the comments.", card="question18"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
