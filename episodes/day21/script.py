# Day 21 — BLACKOUT. Dopamine loops ("с крючками"):
# LOOP 1 (stair shaft): stakes — water at our waists below, Kane waiting above, machine starts in 4 hours / question — up to Kane or into Caleb's tiny shaft? / twist — we split: the grown-ups go up and surrender as a decoy, only Niko, Caleb and Biscuit fit in the shaft; Kane asks "where's the boy in the red cap?" / hook — the shaft is pitch black and something is spinning ahead.
# LOOP 2 (duct): stakes — a giant ventilation fan blocks the shaft / question — how do we get past it? / twist — Caleb jams it with his flashlight; at the end, a vent right above the machine room / hook — the counter says DOSES 120/1000 and Tommy is pale.
# LOOP 3 (vent above the machine): stakes — Tommy is losing blood / question — how do we tell Vetrova we're here? / twist — Niko taps on the steam pipe; sound in steel is fast and loud; Vetrova taps back in Mira's code: "MAIN POWER. TURBINE HALL." / hook — a guard looks up at the vent.
# LOOP 4 (turbine hall): stakes — catwalk over giant generators, guards / question — can we reach the breaker? / twist — Biscuit barks at a rat, a guard sees us, Caleb runs the other way as bait / hook — the red lever: MAIN.
# LOOP 5 (blackout): stakes — pull it and everything goes dark / twist — magnetic locks fail open, cages open, 300 people pour out… but the test cage opens too / hook — Tommy's chair is empty: Kane took him. Question for comments.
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
SS = mk("stairshaft", 0.4)
DU = mk("duct", 0.5)
MR = mk("machroom", 0.4)
TH = mk("turbinehall", 0.35)
BK = mk("breaker", 0.35)

N, M, TM, J = "niko", "mira", "tema", "palych"
DN, CK, HY, GR = "soldier", "cook", "doctor", "igor"
GV, KN, CB, VT, Z = "gv", "kane", "caleb", "vetrova", "zombie"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def MC(s):
    return ("clock21", "MACHINE STARTS: " + s)

MUSIC = [(None, "Night Attack"), ("Something is spinning", "Horror Suspense"), ("Down below, in the middle", "Dark Hallway"),
         ("The turbine hall", "Hidden Truth"), ("I grab the lever", "Horror Suspense"), ("I run to the machine", "Horror Mytery")]

LINES = [
 # ================= LOOP 1 — split up
 S("The water is at my waist. Above us, Kane is waiting with her soldiers. And the machine starts in four hours.", SS(cam=(1.2, 1.3, 960, 600)), post=[("waterrise", 760, 700)], a=[(N, 960, "breathe", "scared", 1)], fx=[MC("04:17"), T("4 HOURS", 1450, 300, 130, 0.2, "#ff6b6b")]),
 S("Day twenty-one.", card="title21"),
 S("Caleb points at a square hole in the wall. Caleb's shaft. It's tiny. Like a mailbox for giants.", SS(cam=(1.6, 1.8, 600, 500)), a=[(CB, 800, "point", "worried", 1)], fx=[MC("04:16"), T("TINY", 1450, 300, 140, 0.2)]),
 S("Jackson tries to squeeze in. His shoulders get stuck. Hayes tries. Stuck. Daniels doesn't even try.", SS(cam=(1.2, 1.3, 700, 600)), a=[(J, 650, "crouch", "angry", 1), (HY, 900, "stand", "worried", -1)], fx=[MC("04:16"), T("STUCK", 1450, 300, 140, 0.2)]),
 S("Only three of us fit. Me. Caleb. And Biscuit.", SS(cam=(1.4, 1.5, 900, 600)), a=[(N, 800, "stand", "worried", 1), (CB, 1050, "stand", "worried", -1)], post=[DOG(950, "sad", s=0.6)], fx=[MC("04:15"), T("ONLY 3", 1450, 300, 140, 0.2, "#ffe066")]),
 S("Mira grabs my arm. She says: Kane wants Biscuit more than anything. If we all go up with the dog, she wins in one second.", SS(cam=(1.6, 1.8, 900, 560)), a=[(M, 900, "reach", "determined", 1)], fx=[MC("04:15"), T("SHE WINS", 1450, 300, 120, 0.2, "#e03131")]),
 S("So here's the plan. The four of them go up and surrender. Loud. Slow. They keep Kane busy. And we crawl.", SS(cam=(1.0, 1.08)), a=[(M, 600, "point", "determined", 1), (J, 850, "stand", "angry", 1), (DN, 1100, "stand", "determined", -1), (HY, 1350, "stand", "worried", -1)], fx=[MC("04:14"), T("THE PLAN", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("Jackson puts his big hand on my cap. He says: don't do anything stupid. Then he smiles. Actually, do something stupid. We need it.", SS(cam=(1.6, 1.8, 800, 560)), a=[(J, 760, "reach", "happy", 1), (N, 980, "stand", "sad", -1)], fx=[MC("04:14"), T("BE STUPID", 1450, 300, 120, 0.3)]),
 S("They climb up the last steps and bang on the grate. Hey, doctor! Room service! The grate swings open. Hands drag them up. One. Two. Three. Four.", SS(cam=(1.4, 1.5, 960, 200)), a=[(J, 960, "arms_up", "angry", 1)], shake=3, fx=[MC("04:13"), T("1… 2… 3… 4", 1450, 300, 110, 0.3)]),
 S("And from above, I hear Kane's voice, calm as ice. Four? Where is the boy in the red cap?", SS(cam=(1.8, 2.0, 960, 120)), fx=[MC("04:13"), T("WHERE IS HE?", 1450, 300, 120, 0.1, "#e03131")]),
 S("Mira answers: he drowned. The water got him. Her voice shakes so well that for a second I almost believe it myself. Kane is quiet. Then she says: check the shaft anyway.", SS(cam=(1.6, 1.8, 960, 160)), fx=[MC("04:12"), T("CHECK THE SHAFT", 1350, 300, 100, 0.2, "#e03131")]),
 S("I'm already gone. Into the shaft, on my belly, with Biscuit in front of me and Caleb behind.", DU(cam=(1.0, 1.08)), a=[(N, 960, "lie", "scared", 1, 1.0, None, 920)], post=[DOG(1150, "sad", s=0.55, y=900)], fx=[MC("04:12"), T("CRAWL", 1450, 300, 140, 0.2)]),
 # ================= LOOP 2 — the fan
 S("It's so dark I can't see my own hands. Metal walls press on my shoulders. Every time I move, the whole shaft goes bonggg.", DU(cam=(1.2, 1.3, 960, 600)), fx=[MC("04:10"), T("BONGGG", 1450, 300, 130, 0.2)]),
 S("Biscuit stops every few feet to sniff. Her tail keeps hitting my face. Caleb whispers directions from behind: left, left, straight, careful, there's a drop here. He has crawled these tunnels for a whole week.", DU(cam=(1.0, 1.08)), a=[(N, 960, "lie", "worried", 1, 1.0, None, 920)], post=[DOG(1150, "happy", s=0.55, y=900)], fx=[MC("04:09"), T("LEFT… LEFT…", 1450, 300, 110, 0.3)]),
 S("Something is spinning ahead. A deep whoom, whoom, whoom. And cold wind blows straight into my face.", DU(cam=(1.4, 1.5, 960, 510)), post=[("fan", 960, 510, 120, True)], fx=[MC("04:08"), T("WHOOM WHOOM", 1450, 300, 110, 0.2)]),
 S("Caleb's flashlight finds it. A ventilation fan. Blades as long as my arm, spinning so fast they turn into a gray circle.", DU(cam=(1.6, 1.8, 960, 510)), post=[("fan", 960, 510, 120, True)], fx=[MC("04:07"), T("THE FAN", 1450, 300, 130, 0.2, "#e03131")]),
 S("No way around it. No way through it. And behind us, I can hear the water gurgling up into the shaft.", DU(cam=(1.2, 1.3, 960, 600)), post=[("fan", 960, 510, 120, True), ("waterrise", 1100, 960)], fx=[MC("04:06"), T("NO WAY OUT", 1450, 300, 110, 0.2)]),
 S("Caleb says: give me a second. He waits for the blades. One, two, three… and jams his heavy metal flashlight between them and the frame.", DU(cam=(1.6, 1.8, 960, 560)), a=[(CB, 800, "reach", "determined", 1)], post=[("fan", 960, 510, 120, True)], fx=[MC("04:05"), T("NOW!", 1450, 300, 140, 0.1)]),
 S("Screeech! Sparks fly. The fan shakes… groans… and stops. The flashlight is bent like a banana. But it holds.", DU(cam=(1.4, 1.5, 960, 510)), post=[("fan", 960, 510, 120, False), ("sparks", 960, 510)], shake=6, fx=[MC("04:05"), T("SCREEECH", 1450, 300, 120, 0.1, "#ffe066")]),
 S("We squeeze between the blades. Biscuit first, then me, then Caleb. If that flashlight slips, the fan cuts us in half.", DU(cam=(1.6, 1.8, 960, 560)), post=[("fan", 960, 510, 120, False), DOG(960, "sad", s=0.5, y=600)], fx=[MC("04:04"), T("DON'T SLIP", 1450, 300, 120, 0.2, "#e03131")]),
 S("Ten more feet. A metal grid. And warm yellow light coming up through it. We're right above the machine room.", DU(cam=(1.0, 1.08)), post=[("glare",)], fx=[MC("04:02"), T("ABOVE THE MACHINE", 1350, 300, 90, 0.3, "#c6ff3d")]),
 # ================= LOOP 3 — the vent
 S("Down below, in the middle of the room, Tommy. Still in the chair. The tube in his arm is dark red. And his face is white like paper.", MR(cam=(1.6, 1.8, 960, 660)), pre=[("chair", 960, 760)], post=[("vent",)], a=[(TM, 960, "sit", "sad", 1, 0.8, None, 760)], fx=[MC("04:00"), T("TOMMY", 1450, 300, 140, 0.2, "#ffe066")]),
 S("The counter on the machine says: doses, one hundred twenty out of a thousand. Every dose is a little more of Tommy's blood.", MR(cam=(1.6, 1.8, 960, 540)), post=[("vent",)], fx=[MC("03:58"), T("120/1000", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("And that's a problem. An adult has only about five liters of blood. A teenager has even less.", card="bloodfact"),
 S("Losing around forty percent of it is life-threatening. Kane doesn't care. She's not taking blood. She's taking Tommy.", card="bloodfact"),
 S("My friends are in a cage on the right. Jackson, Mira, Daniels, Hayes. Jackson is yelling something rude at the guards. Good. Keep them busy.", MR(cam=(1.6, 1.8, 1650, 600)), post=[("vent",)], fx=[MC("03:55"), T("KEEP YELLING", 1450, 300, 110, 0.2)]),
 S("Kane walks along the cage like a teacher in a classroom. She says: when the boy is empty, we start the tests. Cage number one first. The people in cage one go very, very quiet.", MR(cam=(1.2, 1.3, 1300, 600)), a=[(KN, 1250, "walk", "happy", 1)], post=[("vent",)], fx=[MC("03:54"), T("CAGE ONE", 1450, 300, 130, 0.2, "#e03131")]),
 S("Professor Vetrova stands at the control panel. If she looks up, she'll see us. But how do I make her look up without anyone else noticing?", MR(cam=(1.4, 1.5, 760, 560)), a=[(VT, 760, "stand", "sad", 1)], post=[("vent",)], fx=[MC("03:54"), T("LOOK UP…", 1450, 300, 120, 0.2)]),
 S("Then I see the pipe. A big steel steam pipe runs from my vent straight down to her panel. I take off my ring and tap. Tink. Tink tink. Tink.", DU(cam=(1.4, 1.5, 960, 700)), post=[("pipe", 760), ("tap", 960, 760)], fx=[MC("03:53"), T("TINK TINK", 1450, 300, 130, 0.2, "#ffe066")]),
 S("Here's why that works. Sound travels about four times faster in water than in air, and about fifteen times faster in steel.", card="soundfact"),
 S("A steel pipe carries a tiny tap far and clear. Down in the room, it's lost in the machine noise. But with a hand on the pipe, you feel it.", card="soundfact"),
 S("Vetrova freezes. Her hand is on the pipe. She doesn't look up. She just taps back. Long, short, short. A pause. Long, short.", MR(cam=(1.6, 1.8, 760, 560)), a=[(VT, 760, "freeze", "shock", 1)], post=[("tap", 840, 480), ("vent",)], fx=[MC("03:51"), T("SHE HEARD", 1450, 300, 120, 0.2, "#c6ff3d")]),
 S("Caleb whispers: that's not random. That's Mira's knock code from day one. I count the knocks. Main. Power. Turbine. Hall.", DU(cam=(1.4, 1.5, 960, 600)), a=[(CB, 960, "think", "shock", 1)], fx=[MC("03:50"), T("MAIN POWER", 1450, 300, 120, 0.2, "#ffe066")]),
 S("Cut the main power, and the machine stops. And then the guard below looks straight up. At our vent.", MR(cam=(1.8, 2.0, 1180, 560)), a=[(GV, 1180, "point", "angry", -1)], post=[("vent",)], shake=2, fx=[MC("03:50"), T("SPOTTED?", 1450, 300, 120, 0.1, "#e03131")]),
 S("He squints. Then he sneezes, shrugs, and turns away. Dust. Just dust. I breathe again.", MR(cam=(1.6, 1.8, 1180, 560)), a=[(GV, 1180, "stand", "neutral", -1)], post=[("vent",)], fx=[MC("03:49"), T("ACHOO", 1450, 300, 140, 0.2)]),
 # ================= LOOP 4 — turbine hall
 S("The turbine hall. Three giant red generators in a row, each one bigger than a house. The noise is like standing inside thunder.", TH(cam=(1.0, 1.08)), shake=2, fx=[MC("03:30"), T("TURBINE HALL", 1450, 160, 100, 0.3)]),
 S("Every dam with a power plant works the same way. Falling water spins a turbine. The turbine spins a generator. And the generator makes electricity.", card="turbinefact"),
 S("Hoover Dam makes about four billion kilowatt-hours a year. Enough for one point three million people. And right now, Kane's machine is drinking that power.", card="turbinefact"),
 S("We're on a narrow metal catwalk high above the generators. Caleb in front, me behind, Biscuit between us. The breaker room is at the far end.", TH(cam=(1.3, 1.4, 960, 260)), a=[(CB, 700, "tiptoe", "worried", 1, 0.7, None, 300), (N, 1050, "tiptoe", "worried", 1, 0.7, None, 300)], post=[DOG(870, "sad", s=0.4, y=300)], fx=[MC("03:28"), T("TIPTOE", 1450, 400, 120, 0.2)]),
 S("Below us, two guards walk past. If anyone looks up now, we're done.", TH(cam=(1.0, 1.08)), a=[(GV, 600, "walk", "neutral", 1, 0.8), (GV, 1300, "walk", "neutral", -1, 0.8)], fx=[MC("03:27"), T("DON'T LOOK UP", 1450, 400, 110, 0.2)]),
 S("My knees are shaking. The catwalk is shaking with them. One wrong step, and I fall straight into a spinning generator.", TH(cam=(1.6, 1.8, 1050, 300)), a=[(N, 1050, "tiptoe", "scared", 1, 0.7, None, 300)], fx=[MC("03:27"), T("DON'T FALL", 1450, 400, 120, 0.2)]),
 S("Then a rat runs across the catwalk. Right under Biscuit's nose. And Biscuit… barks. Woof! Woof woof!", TH(cam=(1.6, 1.8, 870, 280)), post=[DOG(870, "angry", s=0.5, y=300), ("rat", 1000, 300)], shake=3, fx=[MC("03:26"), T("WOOF!", 1450, 400, 150, 0.1, "#e03131")]),
 S("Both guards look up. One grabs his radio: intruders on the catwalk! The other one starts climbing the ladder.", TH(cam=(1.2, 1.3, 960, 500)), a=[(GV, 700, "phone", "angry", 1), (GV, 1200, "reach", "angry", -1)], fx=[MC("03:26"), T("INTRUDERS!", 1450, 400, 120, 0.1, "#e03131")]),
 S("Caleb looks at me. He says: tell my mom I'm sorry. And before I can stop him, he runs back the way we came, yelling and banging on the railing.", TH(cam=(1.4, 1.5, 700, 280)), a=[(CB, (700, 200), "run", "determined", -1, 0.7, None, 300)], fx=[MC("03:25"), T("CALEB, NO!", 1450, 400, 120, 0.1)]),
 S("Every guard in the hall runs after him. Every single one. Caleb just bought me thirty seconds.", TH(cam=(1.0, 1.08)), a=[(GV, (900, 300), "run", "angry", -1, 0.8), (GV, (1200, 500), "run", "angry", -1, 0.8)], fx=[MC("03:25"), T("30 SECONDS", 1450, 400, 120, 0.2, "#ffe066")]),
 S("I hear him behind me, yelling: over here, you slowpokes! Then a crash. Then nothing at all.", TH(cam=(1.4, 1.5, 300, 300)), shake=3, fx=[MC("03:25"), T("CRASH", 1450, 400, 140, 0.1)]),
 S("I run. Biscuit runs. The breaker room door is open. And there it is. A gray panel with a big red lever. Main power.", BK(cam=(1.0, 1.08)), post=[("lever", 960, 620, False)], a=[(N, 500, "run", "scared", 1)], fx=[MC("03:24"), T("MAIN POWER", 1450, 300, 120, 0.2, "#e03131")]),
 # ================= LOOP 5 — blackout
 S("I grab the lever. It's cold and heavy. I think about Tommy's white face. And I pull it down with my whole body.", BK(cam=(1.6, 1.8, 960, 520)), post=[("lever", 960, 620, True)], a=[(N, 820, "reach", "determined", 1)], fx=[MC("03:23"), T("PULL!", 1450, 300, 150, 0.1)]),
 S("Ka-chunk. A huge electric whine dies. The generators slow down. And the whole dam goes black.", TH(cam=(1.0, 1.08)), post=[("blackout",)], shake=4, fx=[T("KA-CHUNK", 1450, 300, 140, 0.1, "#ffffff")]),
 S("Then red emergency lights flicker on. Everything turns the color of blood.", MR(cam=(1.0, 1.08)), post=[("redlight",)], fx=[("clock21", "MACHINE: STOPPED"), T("RED", 1450, 300, 150, 0.3, "#ff6b6b")]),
 S("And I hear it. Click. Click. Click click click. Every cage door in the building, unlocking at the same time.", MR(cam=(1.0, 1.08)), post=[("redlight",), ("opencage",)], fx=[("clock21", "MACHINE: STOPPED"), T("CLICK CLICK", 1450, 300, 120, 0.1, "#ffe066")]),
 S("The cages here use magnetic locks. Electricity holds the door shut like a giant magnet. No power, no magnet, no lock.", card="lockfact"),
 S("They're built to fail open on purpose, so people can escape in a fire. Kane bought the safe locks. Now they're working against her.", card="lockfact"),
 S("Three hundred people push out of the cages. Jackson is the first one out, roaring like a bear. The guards don't know where to run.", MR(cam=(1.0, 1.08)), post=[("redlight",)], a=[(J, 400, "run", "angry", 1), (M, 1500, "run", "determined", -1), (DN, 1250, "run", "angry", -1)], shake=3, fx=[("clock21", "MACHINE: STOPPED"), T("FREEDOM", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("Mira finds me in the red light and hugs me so hard my back cracks. Daniels already has a guard's radio. Hayes is pulling people toward the stairs.", MR(cam=(1.4, 1.5, 900, 600)), post=[("redlight",)], a=[(M, 850, "hug", "happy", 1), (N, 1000, "hug", "happy", -1)], fx=[("clock21", "MACHINE: STOPPED"), T("MIRA!", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("But then someone screams. Not a happy scream. At the far end of the hall, one cage was different. Kane's test cage.", MR(cam=(1.4, 1.5, 1650, 600)), post=[("redlight",)], fx=[("clock21", "MACHINE: STOPPED"), T("THE TEST CAGE", 1450, 300, 110, 0.1, "#e03131")]),
 S("It unlocked too. And the people inside aren't people anymore. Green skin. Red eyes. And they're hungry.", MR(cam=(1.6, 1.8, 1650, 620)), post=[("redlight",)], a=[(Z, 1550, "reach", "angry", -1), (Z, 1750, "reach", "angry", -1)], shake=4, fx=[("clock21", "MACHINE: STOPPED"), T("ZOMBIES!", 1450, 300, 140, 0.1, "#e03131")]),
 S("Jackson grabs a fire extinguisher and sprays the first zombie right in the face. White foam everywhere. It stumbles back. But there are more behind it. Many more.", MR(cam=(1.4, 1.5, 1500, 620)), post=[("redlight",), ("snowblast",)], a=[(J, 1300, "point", "angry", 1), (Z, 1600, "scared", "angry", -1)], shake=3, fx=[("clock21", "MACHINE: STOPPED"), T("PSSSHHH", 1450, 300, 130, 0.1, "#ffffff")]),
 S("I run to the machine. To the middle of the room. To the black chair.", MR(cam=(1.2, 1.3, 960, 660)), pre=[("emptychair", 960, 760)], post=[("redlight",)], a=[(N, (500, 800), "run", "scared", 1)], fx=[("clock21", "MACHINE: STOPPED"), T("TOMMY!", 1450, 300, 140, 0.1)]),
 S("It's empty. The straps are cut. The tube is hanging, dripping. Tommy is gone. And so is Kane.", MR(cam=(1.6, 1.8, 960, 660)), pre=[("emptychair", 960, 760)], post=[("redlight",)], fx=[("clock21", "MACHINE: STOPPED"), T("GONE", 1450, 300, 150, 0.3, "#e03131")]),
 S("Then Biscuit tugs my sleeve. On the floor, next to the chair, there's something small. Tommy's blue cap. And inside it, written with a marker: ROOF.", MR(cam=(1.6, 1.8, 960, 700)), pre=[("emptychair", 960, 760)], post=[("redlight",), ("bluecap", 1300, 560)], fx=[("clock21", "MACHINE: STOPPED")]),
 S("Far above us, I hear a helicopter engine starting on the roof. Behind me, three hundred people and a cage full of zombies. And Professor Vetrova is nowhere to be seen.", MR(cam=(1.0, 1.08)), post=[("redlight",)], a=[(N, 960, "breathe", "scared", 1)], fx=[("clock21", "MACHINE: STOPPED"), T("WHOOP WHOOP", 1450, 300, 120, 0.2)]),
 S("So what do I do? Run to the roof and chase Kane and Tommy? Stay and protect the three hundred from the zombies? Or find Vetrova first? Tell me in the comments.", card="question21"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
