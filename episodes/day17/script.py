# Day 17 — WHITEOUT. Dopamine loops:
# LOOP 1 (radio room): stakes — Brooks turning, ~10 min left / question — give him a dose? / twist — we lock him up instead, and he spits out a secret: GenVita's Station Zero holds 300 prisoners / hook — radio: "Falcon to Brooks, landing at Station 7 in thirty minutes."
# LOOP 2 (station yard): stakes — GenVita soldiers in 30 min, hovercraft empty / question — who flies the helicopter? / twist — Daniels flew helicopters in the army / hook — fuel needle on a quarter, the lab is 60 miles away.
# LOOP 3 (cockpit, whiteout): stakes — blizzard, no horizon / question — why does Daniels think we're flying level? / twist — spatial disorientation: his inner ear lies, Tommy reads the instruments aloud, they survive / hook — the engine coughs. Fuel: zero.
# LOOP 4 (falling): stakes — engine dead over a frozen lake / question — can a helicopter land without an engine? / twist — autorotation: rising air spins the blades, soft crash in the snow / hook — in the dark, three fires in a triangle on the shore.
# LOOP 5 (fire shore): stakes — the fires mean someone needs help / question — who? / twist — Hayes, Ortiz and Greene; the lab is overrun; zombie scientists attack out of the dark; Daniels pushes Tommy away and gets bitten / hook — question for comments.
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
WR = mk("wxroom", 0.35)
CO = mk("coldlab", 0.3)
WX = mk("wxstation", 0.3, [("fogwash",)])
CP = mk("cockpit", 0.3, [("snowblast",)])
WO = mk("whiteout", 0.2, [("snowblast",)])
NL = mk("nightlake", 0.35)
FS = mk("fireshore", 0.35)

N, M, TM, J = "niko", "mira", "tema", "palych"
B, DN, CK, HY = "guard", "soldier", "cook", "doctor"
Z, ZW, ZD = "zombie", "zwoman", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [ZD, ZD, ZW, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]
C1 = ("clock17", "BROOKS TURNS: 10 MIN")
C2 = ("clock17", "GENVITA LANDS: 30 MIN")
C3 = ("clock17", "FUEL: 1/4 TANK")
INS = [("horizon", 420, 760, 0.0), ("fuel", 1500, 760, 0.22, 0.12)]

MUSIC = [(None, "Night Attack"), ("Thirty minutes.", "Dark Hallway"), ("The rotor spins up", "Horror Suspense"),
         ("Silence.", "Hidden Truth"), ("We walk toward", "Dark Hallway"), ("Then the trees", "Night Attack")]

LINES = [
 # ================= LOOP 1 — Brooks
 S("Brooks's eyes are turning red. His hands are shaking. And he's sitting three feet away from Tommy.", WR(cam=(1.6, 1.8, 600, 600)), a=[(B, 600, "sit", "sad", 1), (TM, 1000, "stand", "scared", -1)], fx=[C1, T("RED EYES", 1450, 300, 120, 0.2, "#e03131")]),
 S("A bitten man becomes a zombie in about ten minutes. We have three doses of the cure. And everyone is looking at me.", WR(cam=(1.2, 1.3, 900, 640)), a=[(N, 900, "stand", "worried", 1)], post=[("vials", 900, 420, 3)], fx=[C1, T("3 DOSES", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Day seventeen.", card="title17"),
 S("Jackson says: let him turn. He stole Tommy. Mira says: if he dies, everything he knows dies with him.", WR(cam=(1.2, 1.3, 900, 640)), a=[(J, 700, "point", "angry", 1), (M, 1100, "stand", "worried", -1)], fx=[C1, T("LET HIM TURN?", 1450, 300, 110, 0.3)]),
 S("Tommy just looks at the floor. He was tied to a chair in this room two hours ago.", WR(cam=(1.6, 1.8, 1000, 600)), a=[(TM, 1000, "stand", "sad", -1)], fx=[C1, T("2 HOURS AGO", 600, 300, 110, 0.3)]),
 S("So I make the call. No dose. And no leaving him to die either. We lock him in the station's cold storage room. Cold slows them down.", CO(cam=(1.0, 1.08)), a=[(N, 700, "point", "determined", 1), (B, 1200, "walk", "sad", -1)], fx=[C1, T("LOCK HIM UP", 1450, 300, 120, 0.3, "#c6ff3d")]),
 S("We tie up his pilot too and put him in the other corner. Brooks doesn't fight. He just laughs. A tired, ugly laugh.", CO(cam=(1.4, 1.5, 1100, 640)), a=[(B, 1100, "sit", "sad", 1)], fx=[C1, T("HA... HA...", 600, 300, 110, 0.2, "#8ce99a")]),
 S("Then he says something that freezes my blood. You think this is the only lab? There's Station Zero. Three hundred people locked inside. Waiting for tests.", CO(cam=(1.8, 2.0, 1100, 560)), a=[(B, 1100, "sit", "angry", 1)], fx=[C1, T("STATION ZERO", 600, 300, 110, 0.3, "#e03131")]),
 S("Three hundred. Where? He smiles with red eyes and says: ask your little radio.", CO(cam=(1.6, 1.8, 1100, 560)), a=[(B, 1100, "sit", "happy", 1)], fx=[C1, T("300", 600, 300, 160, 0.2, "#e03131")]),
 S("Jackson holds the door shut while I lock it. I can hear Brooks breathing on the other side. Slow. Heavy. Not quite human anymore.", CO(cam=(1.6, 1.8, 960, 560)), a=[(J, 900, "reach", "worried", 1), (N, 1100, "reach", "scared", -1)], shake=3, fx=[C1, T("CLICK", 600, 300, 130, 0.2)]),
 S("I slam the door. And right then, the radio on the desk starts talking.", WR(cam=(1.6, 1.8, 500, 420)), shake=4, fx=[T("SLAM!", 1450, 300, 140, 0.1)]),
 S("Falcon to Brooks. Falcon to Brooks. We land at Station Seven in thirty minutes. Have the boy ready.", WR(cam=(1.8, 2.0, 500, 400)), fx=[C2, T("FALCON", 1400, 300, 130, 0.2, "#ff6b6b")]),
 # ================= LOOP 2 — who flies?
 S("Thirty minutes. GenVita is sending a plane full of soldiers. And they're coming for Tommy.", WX(cam=(1.0, 1.08)), post=[("iceheli", 650, 720, 1.5, 0.0, 0)], fx=[C2, T("30 MIN", 1450, 200, 140, 0.3, "#ff6b6b")]),
 S("The hovercraft? Empty. We burned every drop of fuel getting here. Jackson kicks it so hard he hurts his foot.", WX(cam=(1.2, 1.3, 1300, 700)), post=[("hover", 1400, 900, 0.6, -1)], a=[(J, 1100, "point", "angry", 1)], fx=[C2, T("EMPTY", 600, 300, 140, 0.3, "#e03131")]),
 S("So there's only one way out. Brooks's helicopter. But the pilot is tied up in a freezer. And none of us can fly.", WX(cam=(1.2, 1.3, 700, 640)), post=[("iceheli", 650, 720, 1.5, 0.0, 0)], a=[(N, 1200, "think", "worried", -1)], fx=[C2, T("WHO FLIES?", 1450, 200, 120, 0.3)]),
 S("Then Daniels clears his throat. He says: six years in the army. Search and rescue. Helicopters.", WX(cam=(1.4, 1.5, 1200, 640)), a=[(DN, 1200, "stand", "determined", -1)], fx=[C2, T("6 YEARS!", 600, 300, 130, 0.3, "#c6ff3d")]),
 S("We all stare at him. Mira says: you drove us across a lake in a snowcat… and you didn't think to mention this?", WX(cam=(1.2, 1.3, 1000, 640)), a=[(M, 800, "point", "shock", 1), (DN, 1200, "wave", "happy", -1)], fx=[C2, T("SERIOUSLY?", 1450, 200, 120, 0.3)]),
 S("He shrugs. Nobody asked. Ten seconds later we're all inside: me, Mira, Jackson, Tommy, Biscuit, and Daniels in the pilot seat.", CP(cam=(1.0, 1.08)), post=INS, fx=[C2, T("EVERYONE IN", 960, 300, 110, 0.3, "#c6ff3d")]),
 S("I look back at the cold storage door. Through the little window, Brooks is watching us leave. He isn't laughing anymore.", CO(cam=(1.8, 2.0, 1100, 500)), a=[(B, 1100, "stand", "sad", 1)], fx=[C2, T("WATCHING", 600, 300, 120, 0.3)]),
 S("The rotor spins up. Whup. Whup. Whup-whup-whup. The ground falls away under us.", WX(cam=(1.0, 1.08)), post=[("flyheli", 650, 900, 720, 300, 1.4)], shake=4, fx=[T("WHUP WHUP", 1450, 200, 120, 0.1, "#ffffff")]),
 S("Below us, the weather station gets smaller and smaller. Somewhere in that freezer, Brooks is turning into a monster. And I left him there.", WX(cam=(1.2, 1.4, 960, 500)), post=[("flyheli", 900, 1400, 300, 120, 1.0)], fx=[T("GOODBYE, BROOKS", 600, 200, 100, 0.3)]),
 S("Daniels taps a gauge. The fuel needle is sitting on a quarter. The lab island is sixty miles away.", CP(cam=(1.6, 1.8, 1500, 760)), post=INS, fx=[C3, T("1/4", 1000, 300, 150, 0.2, "#ff6b6b")]),
 S("Mira asks: is a quarter enough for sixty miles? Daniels doesn't answer. That's an answer.", CP(cam=(1.2, 1.3, 960, 600)), post=INS, fx=[C3, T("...", 1450, 300, 160, 0.4)]),
 # ================= LOOP 3 — whiteout
 S("Daniels says the wind is pushing us east. Every minute, the island might be getting farther, not closer. We fly blind into the white.", WO(cam=(1.0, 1.08)), post=[("flyheli", 600, 900, 520, 480, 0.8)], fx=[C3, T("BLIND", 1450, 200, 130, 0.3)]),
 S("Then the snow hits us. Not snow. A wall. Everything outside the window turns pure white. No ground. No sky. Nothing.", WO(cam=(1.0, 1.08)), post=[("flyheli", 700, 1000, 500, 520, 0.8)], shake=5, fx=[T("WHITEOUT", 1450, 200, 130, 0.2, "#495057")]),
 S("Daniels grips the stick. His face is calm. He says: we're level, we're fine.", CP(cam=(1.4, 1.5, 960, 500)), post=[("horizon", 420, 760, 0.5), ("fuel", 1500, 760, 0.12, 0.08)], fx=[C3, T("LEVEL?", 1450, 300, 120, 0.3)]),
 S("But Tommy is staring at the little ball on the dashboard. The blue and brown one. And it's tilted. Way tilted.", CP(cam=(1.8, 2.0, 420, 760)), post=[("horizon", 420, 760, 0.7), ("fuel", 1500, 760, 0.1, 0.08)], fx=[C3, T("TILTED!", 1000, 300, 130, 0.2, "#e03131")]),
 S("Tommy yells: we're turning! We're going down! Daniels says: no we're not, I can feel it.", CP(cam=(1.2, 1.3, 960, 600)), post=[("horizon", 420, 760, 0.8), ("fuel", 1500, 760, 0.1, 0.08)], shake=4, fx=[C3, T("DOWN!", 1450, 300, 140, 0.2, "#e03131")]),
 S("And that's exactly the problem. When pilots can't see the horizon, the inner ear lies. You can be spiraling toward the ground and feel perfectly level.", card="sdfact"),
 S("Between five and ten percent of small-plane crashes are caused by this. And about nine out of ten of those crashes are deadly. The rule is simple: trust the instruments, not your body.", card="sdfact"),
 S("Tommy grabs Daniels's arm. Look at the ball! Daniels looks. His face goes white. He pulls the stick hard the other way.", CP(cam=(1.4, 1.5, 700, 650)), post=[("horizon", 420, 760, 0.3), ("fuel", 1500, 760, 0.1, 0.07)], shake=6, fx=[C3, T("PULL!", 1450, 300, 150, 0.1)]),
 S("My stomach drops into my shoes. Biscuit slides across the floor. Then… the little ball goes flat. Level. For real this time.", CP(cam=(1.2, 1.3, 960, 640)), post=[("horizon", 420, 760, 0.05), ("fuel", 1500, 760, 0.07, 0.06), DOG(1200, "scared", s=0.6)], fx=[C3, T("LEVEL", 1450, 300, 130, 0.3, "#c6ff3d")]),
 S("Daniels breathes out. He says: kid, you just saved six lives. Tommy grins for the first time today.", CP(cam=(1.0, 1.08)), post=INS, a=[(TM, 1300, "stand", "happy", -1)], fx=[C3, T("HERO", 600, 300, 140, 0.3, "#ffe066")]),
 S("Daniels says: if we hadn't leveled out, we'd have hit the ice at a hundred miles an hour. Nobody says anything for a long time.", CP(cam=(1.2, 1.3, 960, 600)), post=INS, fx=[C3, T("100 MPH", 1450, 300, 130, 0.3, "#e03131")]),
 S("Then the engine coughs. Once. Twice. And the fuel light starts blinking red.", CP(cam=(1.8, 2.0, 1500, 760)), post=[("fuel", 1500, 760, 0.04, 0.0), ("alarm",)], shake=5, fx=[("clock17", "FUEL: 0"), T("COUGH COUGH", 1000, 300, 110, 0.1)]),
 # ================= LOOP 4 — engine dead
 S("Silence. The engine is dead. No roar. Just the wind. And we're still a thousand feet in the air.", WO(cam=(1.2, 1.3, 900, 500)), post=[("flyheli", 900, 950, 400, 520, 0.9)], fx=[("clock17", "ENGINE: OFF"), T("SILENCE", 1450, 200, 130, 0.4)]),
 S("I wait to fall like a rock. Mira grabs my hand. Jackson closes his eyes.", CP(cam=(1.4, 1.5, 960, 640)), post=[("horizon", 420, 760, 0.1)], a=[(N, 800, "freeze", "scared", 1), (M, 1100, "stand", "scared", -1)], fx=[T("...", 1450, 300, 160, 0.4)]),
 S("But we don't fall like a rock. Above us, the rotor is still spinning. Whoosh. Whoosh. All by itself.", WO(cam=(1.0, 1.08)), post=[("flyheli", 800, 1100, 350, 650, 1.0)], fx=[T("STILL SPINNING?!", 1450, 200, 110, 0.2, "#1c7ed6")]),
 S("It's called autorotation. When the engine dies, the pilot drops the nose, and the air rushing up through the blades keeps them turning — like a windmill.", card="autofact"),
 S("The spinning blades store energy. Right before the ground, the pilot spends it all in one big pull — and the helicopter floats down instead of crashing. Pilots practice this again and again.", card="autofact"),
 S("Daniels counts out loud. Five hundred feet. Three hundred. One hundred. Brace!", WO(cam=(1.2, 1.4, 960, 700)), post=[("flyheli", 1000, 1050, 600, 900, 1.2)], shake=4, fx=[T("BRACE!", 1450, 200, 150, 0.1, "#e03131")]),
 S("He pulls. The helicopter lifts its nose, slows down… and slams into deep snow on a frozen lake. Crunch.", NL(cam=(1.0, 1.08)), post=[("iceheli", 900, 900, 1.2, 0.0, 0)], shake=10, fx=[T("CRUNCH!", 1450, 300, 150, 0.1)]),
 S("We're alive. All six of us. Biscuit licks my face like nothing happened.", NL(cam=(1.2, 1.3, 900, 800)), post=[("iceheli", 900, 900, 1.2, 0.0, 0), DOG(1250, "happy", s=0.6)], a=[(N, 1100, "lie", "happy", -1, 1.0, None, F)], fx=[T("ALIVE!", 600, 300, 140, 0.3, "#c6ff3d")]),
 S("We climb out into the cold. The helicopter is lying on its side. One skid is bent. It will never fly again — and we have no fuel anyway.", NL(cam=(1.2, 1.3, 900, 800)), post=[("iceheli", 900, 900, 1.2, 0.0, 0)], a=[(DN, 1300, "stand", "sad", -1)], fx=[T("NEVER AGAIN", 600, 300, 110, 0.3)]),
 S("But where are we? It's dark. The storm is passing. The lake is silent. The lab island should be close… but there's no light anywhere.", NL(cam=(1.0, 1.08)), a=[(N, 500, "stand", "worried", 1), (M, 700, "stand", "worried", 1)], fx=[T("WHERE?", 1450, 300, 130, 0.3)]),
 S("Then Tommy points at the shore. Fire. Three fires. In a perfect triangle.", NL(cam=(1.4, 1.6, 1000, 600)), post=[("fires3", 1000, 600, 160, 0.25)], a=[(TM, 400, "point", "shock", 1)], fx=[T("3 FIRES", 1450, 300, 130, 0.2, "#fab005")]),
 S("And that's not a campfire. Three fires in a triangle is an international signal. It means one thing: help.", card="firefact"),
 S("Three of anything means distress. Three fires, three whistle blasts, three flashes of light. One fire looks like someone cooking. Three fires look like someone in trouble.", card="firefact"),
 # ================= LOOP 5 — the fire shore
 S("We walk toward the fires across the ice. Slowly. Quietly. Jackson has a flare gun from the helicopter.", NL(cam=(1.0, 1.08)), post=[("fires3", 1300, 600, 160, 0.25)], a=[(J, (300, 700), "walk", "determined", 1), (N, (150, 550), "walk", "worried", 1)], fx=[T("QUIET", 600, 300, 120, 0.3)]),
 S("A voice calls out of the dark. Niko? Is that you? It's Ortiz! Holding a frying pan like a sword.", FS(cam=(1.2, 1.3, 1000, 640)), post=[("fire1", 1000, 840, 0.6)], a=[(CK, 1300, "arms_up", "happy", -1)], fx=[T("ORTIZ!", 600, 300, 140, 0.3, "#c6ff3d")]),
 S("Behind her, Hayes and Doctor Greene. Cold, scared, but alive. Biscuit runs straight to Hayes and jumps into his arms.", FS(cam=(1.0, 1.08)), post=[("fire1", 1000, 840, 0.6), DOG(1450, "happy", s=0.6)], a=[(HY, 1450, "hug", "happy", -1), (ZD, 1650, "stand", "happy", -1)], fx=[T("REUNION", 600, 300, 130, 0.3, "#ffe066")]),
 S("Ortiz hugs Tommy so hard he squeaks. She says: I saved you a pancake. It's frozen. Tommy eats it anyway.", FS(cam=(1.4, 1.5, 1200, 640)), post=[("fire1", 1000, 840, 0.6)], a=[(CK, 1150, "hug", "happy", 1), (TM, 1300, "hug", "happy", -1)], fx=[T("PANCAKE", 600, 300, 130, 0.3, "#ffe066")]),
 S("Why are you out here? Hayes says: the cold room door. The cold made the metal brittle. It cracked an hour ago.", FS(cam=(1.4, 1.5, 1450, 640)), post=[("fire1", 1000, 840, 0.6)], a=[(HY, 1450, "point", "worried", -1)], fx=[T("CRACKED", 600, 300, 130, 0.3, "#e03131")]),
 S("Twenty zombie scientists walked out. The lab is theirs now. We ran with nothing but matches and the last vial of plasma.", FS(cam=(1.2, 1.3, 1200, 640)), post=[("fire1", 1000, 840, 0.6)], a=[(CK, 1200, "stand", "sad", -1)], fx=[T("THE LAB IS GONE", 600, 300, 100, 0.3)]),
 S("Hayes starts counting heads, then stops. He says: where's the pilot? Where's Brooks? I tell him. Locked up. Turning. He just nods.", FS(cam=(1.2, 1.3, 1400, 640)), post=[("fire1", 1000, 840, 0.6)], a=[(HY, 1400, "think", "worried", -1)], fx=[T("LOCKED UP", 600, 300, 120, 0.3)]),
 S("Greene adds quietly: and the fires? They can see them too. We had no choice.", FS(cam=(1.6, 1.8, 1650, 600)), post=[("fire1", 1000, 840, 0.6)], a=[(ZD, 1650, "stand", "worried", -1)], fx=[T("THEY SEE IT", 700, 300, 120, 0.3, "#e03131")]),
 S("Then the trees behind us start to move.", FS(cam=(1.8, 2.0, 960, 500)), post=[("fire1", 1000, 840, 0.6)], fx=[T("...", 1450, 300, 160, 0.4)]),
 S("Lab coats. Green faces. Red eyes. Ten of them. Fifteen. Coming out of the forest toward the light.", FS(cam=(1.0, 1.08)), post=[("fire1", 1000, 840, 0.6)], a=HORDE([1300, 1500, 1700, 1850]), fx=[T("THEY'RE HERE", 600, 300, 120, 0.2, "#e03131")]),
 S("Jackson fires the flare. Fssshhh! Red light explodes over the ice. For a second, the zombies freeze, staring up.", FS(cam=(1.0, 1.08)), post=[("fire1", 1000, 840, 0.6), ("alarm",)], a=[(J, 600, "point", "determined", 1)] + HORDE([1300, 1500, 1700], walk=False), shake=5, fx=[T("FSSSHH!", 1450, 300, 140, 0.1, "#ff6b6b")]),
 S("Run! To the helicopter! We sprint across the ice. Tommy slips. A zombie lunges at him from the side.", FS(cam=(1.0, 1.08)), a=[(TM, 900, "lie", "scared", 1, 1.0, None, F), (N, (300, 700), "run", "scared", 1)] + HORDE([1150], f=-1), shake=6, fx=[T("TOMMY!", 1450, 300, 140, 0.2, "#e03131")]),
 S("And Daniels jumps between them. He shoves Tommy away. The zombie's teeth sink into Daniels's hand.", FS(cam=(1.4, 1.5, 1000, 640)), a=[(DN, 1000, "reach", "scared", -1), (ZD, 1180, "zwalk", "angry", -1)], shake=10, fx=[T("CHOMP", 1450, 300, 150, 0.1, "#e03131")]),
 S("Jackson knocks the zombie down with the flare gun. We drag Daniels back to the helicopter and slam the doors.", NL(cam=(1.0, 1.08)), post=[("iceheli", 900, 900, 1.2, 0.0, 0)], shake=6, fx=[T("SLAM!", 1450, 300, 140, 0.1)]),
 S("Outside, hands bang on the windows. Inside, Daniels holds his bleeding hand and looks at me.", CP(cam=(1.2, 1.3, 960, 600)), post=INS, a=[(DN, 960, "sit", "sad", 1)], shake=3, fx=[T("BANG BANG", 1450, 300, 120, 0.1, "#ffffff")]),
 S("He says: Tommy was bitten and he lived. Maybe I'll be lucky too. Don't waste a dose on me.", CP(cam=(1.6, 1.8, 960, 560)), post=INS, a=[(DN, 960, "sit", "sad", 1)], fx=[T("DON'T WASTE IT", 600, 300, 110, 0.3)]),
 S("Hayes kneels next to him and looks at the bite. He says: it's deep. If he turns, it'll be fast. Faster than Brooks.", CP(cam=(1.4, 1.5, 960, 600)), post=INS, a=[(HY, 1150, "crouch", "worried", -1), (DN, 900, "sit", "sad", 1)], fx=[T("FAST", 600, 300, 140, 0.3, "#e03131")]),
 S("Tommy sits next to him and takes his good hand. He says: I was scared too. The first ten minutes are the worst. Daniels squeezes back.", CP(cam=(1.6, 1.8, 960, 600)), post=INS, a=[(TM, 1100, "sit", "sad", -1), (DN, 900, "sit", "sad", 1)], fx=[T("10 MINUTES", 600, 300, 120, 0.3)]),
 S("Mira opens her pocket. Three golden vials. Ten minutes until we know. And no fuel to go anywhere.", CP(cam=(1.0, 1.08)), post=INS + [("vials", 960, 420, 3)], fx=[("clock17", "DANIELS: 10 MIN"), T("3 DOSES", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Do we give Daniels a dose right now? Or do we wait and watch, and hope he's immune like Tommy? What would you do? Write it in the comments.", card="question17"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
