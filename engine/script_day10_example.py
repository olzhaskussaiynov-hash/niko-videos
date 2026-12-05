from engine import FLOOR, W, H

def S(text, base=None, **sp):
    d = dict(base or {}); d.update(sp)
    return (text, d)
def T(s, x, y, size=100, dl=0.1, col="#ffe066"):
    return ("t", s, x, y, size, dl, col)
def mk(bg, vig=0.25, pre=None):
    def f(**kw):
        d = dict(bg=bg, vig=vig)
        if pre: d["pre"] = pre
        d.update(kw); return d
    return f
RF = mk("roof2", 0.25, [("land", 1.0)])
BX = mk("boxcar", 0.3, [("doorview", 1.0)])
TN, STA, RL, ST, VI = mk("tunnel2", 0.5), mk("station", 0.2), mk("rail"), mk("street"), mk("van_in", 0.3)

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
FB = 860   # feet inside boxcar
RY = 722   # roof top
def DOG(x, mood="happy", run=False, s=0.8, f=1, y=860):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=False, f=-1, y=None):
    ks = [Z, ZW, ZG, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]

LINES = [
 # ================= HOOK
 S("I'm on the roof of a moving train. A zombie is crawling toward me. And there's a tunnel coming.", RF(cam=(1.0, 1.1, 960, 600)), post=[("tunnelmouth", 0.5, 0.8)], a=[(N, 500, "lie", "scared", 1, 1.0, None, RY), (ZG, 1100, "lie", "neutral", -1, 1.0, None, RY)], fx=[T("TUNNEL!", 1450, 260, 140, 0.6, "#e03131")]),
 S("If I stand up now, I don't make it.", RF(cam=(1.6, 1.8, 600, 640)), post=[("tunnelmouth", 0.8, 1.0)], a=[(N, 560, "lie", "shock", 1, 1.0, None, RY)], fx=[T("DON'T STAND UP", 900, 330, 110, 0.2, "#e03131")]),
 S("My name is Niko. This is day ten of the zombie apocalypse.", card="title10"),
 # ================= RECAP
 S("Ten days ago, a lab called GenVita lost one test rat. Now most of the world is gone.", ST(cam=(1.0, 1.08)), post=[("rat", (200, 900), 860, 1.2, 1, True)], a=[(Z, (1500, 1300), "zwalk", "neutral", -1), (ZW, (1750, 1550), "zwalk", "neutral", -1)], fx=[T("1 RAT", 1400, 300, 140, 0.2, "#e03131")]),
 S("This is my team. Mira, a scientist. Tommy, fifteen. Bitten, and cured.", card="recap"),
 S("Professor Vetrova, who made the cure. And a dog from the same lab. Immune. Her name is the password to the cure formula. Seven letters. Starts with B.", card="recap"),
 S("Last night, a stranger named Jackson stopped us at a railway crossing. He said there's a safe place up north. The North Zone.", RL(cam=(1.3, 1.4, 1300, 600)), a=[(J, 1400, "stand", "happy", -1), (N, 1100, "stand", "worried", 1)], fx=[T("NORTH ZONE", 1300, 300, 110, 0.5, "#2b8a3e")]),
 S("And zombies were coming across the fields. We had five minutes to decide.", RL(cam=(1.0, 1.06)), a=HORDE([(-200, 200), (-100, 330), (-300, 80)], True, 1), clock="5:00"),
 # ================= BOARDING
 S("We said yes.", RL(cam=(1.8, 2.0, 1100, 560)), a=[(N, 1100, "stand", "determined", 1)], fx=[T("YES", 1350, 330, 170, 0.2, "#2b8a3e")]),
 S("Jackson runs to the front. This old locomotive still works. He's been fixing it for a week.", RL(cam=(1.2, 1.3, 1400, 600)), a=[(J, (1300, 1900), "run", "determined", 1)], fx=[T("IT WORKS", 1300, 300, 120, 0.4)]),
 S("We carry Vetrova into a boxcar. Then Mira. Tommy. The dog. I jump in last.", RL(cam=(1.0, 1.06)), a=[(M, (700, 1000), "carry", "determined", 1), (TM, (550, 850), "run", "worried", 1), (N, (300, 700), "run", "scared", 1)], post=[("dog", (400, 900), 880, 0.6, 1, "happy", True)]),
 S("The first zombie grabs the door as I slide it shut. Its fingers are in the gap.", BX(cam=(1.6, 1.8, 960, 500)), a=[(N, 900, "reach", "angry", 1, 1.0, None, FB), (Z, 1150, "reach", "neutral", -1, 1.0, None, FB)], shake=8, fx=[T("SHUT IT!", 1200, 260, 130, 0.3, "#e03131")]),
 S("I push. It pushes. Tommy throws his whole body against the door. Slam!", BX(cam=(1.4, 1.5, 960, 560)), a=[(N, 850, "reach", "angry", 1, 1.0, None, FB), (TM, 700, "reach", "angry", 1, 1.0, None, FB)], shake=12, fx=[T("SLAM!", 1100, 300, 160, 0.6, "#ffffff")]),
 S("The engine roars. The train starts to move. Slowly. Way too slowly.", RL(cam=(1.0, 1.06)), shake=4, fx=[T("CHUG... CHUG...", W/2, 300, 110, 0.2, "#ffffff")]),
 S("They walk beside us. Hands on the metal. Bang-bang-bang!", RL(cam=(1.2, 1.3, 900, 640)), a=HORDE([(200, 500), (400, 700), (600, 900)], True, 1), shake=8, fx=[T("BANG-BANG-BANG!", 1000, 300, 110, 0.05, "#ffffff")]),
 S("Faster. Now they're jogging. Now they fall behind. One by one.", RF(cam=(1.0, 1.06), pre=[("land", 1.8)]), a=HORDE([(900, 200), (700, 0), (500, -200)], True, 1, 950)),
 S("Except one runner. It sprints beside the train for a whole minute. Mouth open. Arms pumping.", RF(cam=(1.3, 1.4, 900, 750), pre=[("land", 1.8)]), a=[(Z, 900, "run", "neutral", 1, 1.0, None, 950)], fx=[T("A RUNNER?!", 1250, 330, 120, 0.3, "#e03131")]),
 S("Then it trips over a rail and is gone.", RF(cam=(1.0, 1.06), pre=[("land", 1.8)]), a=[(Z, (900, 100), "lie", "neutral", 1, 1.0, None, 950)], fx=[T("BYE", 1200, 300, 130, 0.4, "#2b8a3e")]),
 S("Except one. Hanging on the ladder right outside our door.", BX(cam=(1.6, 1.8, 960, 450), pre=[("doorview", 1.8)]), a=[(ZW, 960, "reach", "neutral", -1, 0.9, None, 700)], fx=[T("ONE LEFT", 1200, 260, 110, 0.3, "#e03131")]),
 S("Tommy smacks its fingers with the flashlight. Once. Twice. It drops into the grass.", BX(cam=(1.4, 1.5, 960, 500), pre=[("doorview", 1.8)]), a=[(TM, 800, "reach", "angry", 1, 1.0, "flashlight", FB)], shake=6, fx=[T("SMACK!", 1100, 300, 140, 0.3, "#ffffff"), T("BYE!", 1200, 450, 120, 0.7, "#2b8a3e")]),
 # ================= BOXCAR
 S("Inside the boxcar. Crates. Blankets. Water bottles. Jackson has been living here.", BX(cam=(1.0, 1.08)), a=[(N, 500, "stand", "worried", 1, 1.0, None, FB), (M, 1500, "crouch", "neutral", -1, 1.0, None, FB)]),
 S("A walkie-talkie on a crate crackles. Jackson's voice. Welcome aboard. Three rules.", BX(cam=(1.8, 2.0, 1500, 640)), a=[(N, 1350, "phone", "worried", 1, 1.0, "phone", FB)], fx=[T("kssh...", 1550, 450, 90, 0.2, "#ffffff"), T("3 RULES", 1600, 300, 110, 0.5)]),
 S("No noise. No lights after dark. And nobody bitten gets on this train. Ever.", BX(cam=(2.0, 2.2, 700, 560)), a=[(TM, 700, "freeze", "scared", 1, 1.0, None, FB)], fx=[T("NO NOISE", 950, 260, 80, 0.05), T("NO LIGHTS", 950, 360, 80, 0.3), T("NO BITTEN", 950, 460, 90, 0.6, "#e03131")]),
 S("Tommy looks at me. I look at Mira. Nobody says a word.", BX(cam=(1.2, 1.3, 900, 600)), a=[(TM, 700, "stand", "scared", 1, 1.0, None, FB), (N, 950, "stand", "worried", -1, 1.0, None, FB), (M, 1200, "stand", "worried", -1, 1.0, None, FB)], fx=[T("...", 950, 300, 140, 0.3)]),
 S("On the wall, he painted three lines. Three minutes. Three days. Three weeks.", BX(cam=(2.0, 2.2, 360, 380)), fx=[T("?", 600, 300, 140, 0.4)]),
 S("It's the survival rule of threes. A rough guide to what kills you first.", card="rule3"),
 S("About three minutes without air. Three hours without shelter in bad weather. Three days without water. Three weeks without food.", card="rule3"),
 S("So water before food. Always. Mira gives Vetrova small sips. Her fever is gone. She's weak, but awake.", BX(cam=(1.6, 1.8, 1400, 640)), a=[(V, 1300, "sit", "neutral", 1, 1.0, None, FB), (M, 1550, "crouch", "happy", -1, 1.0, None, FB)], fx=[T("AWAKE", 1450, 330, 120, 0.4, "#2b8a3e")]),
 S("Vetrova strokes the dog's head and whispers: good girl. You found me.", BX(cam=(2.0, 2.2, 1300, 700)), a=[(V, 1300, "sit", "happy", 1, 1.0, None, FB)], post=[DOG(1450, "happy", s=0.7, f=-1)], fx=[T("\"good girl\"", 1300, 420, 80, 0.4, "#ffffff")]),
 S("Tommy pulls his sleeve down over the bite scar. Jackson hasn't seen it. Not yet.", BX(cam=(2.2, 2.4, 700, 560)), a=[(TM, 700, "stand", "worried", 1, 1.0, None, FB)], fx=[T("SCAR", 900, 330, 120, 0.4, "#e03131")]),
 # ================= TRACKS
 S("The dog lies down next to him and puts her head on his knee. Like she knows.", BX(cam=(2.0, 2.2, 800, 700)), a=[(TM, 700, "sit", "worried", 1, 1.0, None, FB)], post=[DOG(880, "happy", s=0.7, f=-1)], fx=[T("...", 950, 450, 120, 0.3)]),
 S("Then the brakes scream.", BX(cam=(1.0, 1.05)), shake=14, fx=[T("SCREEEEECH!", W/2, 300, 140, 0.05, "#ffffff")]),
 S("I look out the door. Ahead, on the tracks: a crowd. Fifty of them. Standing between the rails.", RL(cam=(1.0, 1.06)), a=HORDE([400, 560, 720, 880, 1040, 1200, 1360, 1520]), fx=[T("50", 1700, 300, 170, 0.4, "#e03131")]),
 S("Jackson yells from the front: I can't stop! Hold on to something!", BX(cam=(1.2, 1.3)), a=[(N, 700, "freeze", "shock", 1, 1.0, None, FB), (TM, 1100, "scared", "scared", -1, 1.0, None, FB)], shake=8, fx=[T("CAN'T STOP!", W/2, 260, 140, 0.1, "#e03131")]),
 S("He's not lying. A freight train going fifty five miles an hour needs a mile or more to stop.", card="trainstop"),
 S("That's about eighteen football fields. By the time the driver sees you on the tracks, it's already too late.", card="trainstop"),
 S("We hit them. Thump. Thump-thump-thump. The whole car shakes.", BX(cam=(1.0, 1.05)), shake=20, fx=[T("THUMP!", 500, 300, 140, 0.05, "#ffffff"), T("THUMP!", 1000, 420, 140, 0.3, "#ffffff"), T("THUMP!", 1400, 300, 140, 0.55, "#ffffff")]),
 S("Something flies past the open door. I don't look at what.", BX(cam=(1.3, 1.4, 960, 450), pre=[("doorview", 1.6)]), a=[(Z, (1300, 600), "lie", "neutral", -1, 0.8, None, 500)], fx=[T("WHOOSH", 960, 300, 120, 0.3, "#ffffff")]),
 S("Then silence. Just wheels on rails. The dog whines.", BX(cam=(1.6, 1.8, 900, 700)), post=[DOG(900, "scared", s=0.7)], fx=[T("whine...", 1100, 500, 80, 0.3, "#ffffff")]),
 # ================= ROOF
 S("The walkie crackles again. Everybody okay back there? Mira answers: we're okay. Barely.", BX(cam=(1.6, 1.8, 1400, 600)), a=[(M, 1400, "phone", "worried", -1, 1.0, "phone", FB)], fx=[T("BARELY", 1600, 330, 110, 0.4)]),
 S("Knock-knock-knock! On the ceiling. Right above our heads.", BX(cam=(1.2, 1.3, 960, 300)), shake=8, fx=[T("KNOCK!", 600, 200, 120, 0.05, "#ffffff"), T("KNOCK!", 960, 260, 120, 0.2, "#ffffff"), T("KNOCK!", 1320, 200, 120, 0.35, "#ffffff")]),
 S("Something is on the roof. Footsteps. Dragging. Toward the front. Toward Jackson.", BX(cam=(1.4, 1.5, 960, 400)), a=[(N, 900, "freeze", "scared", 1, 1.0, None, FB)], fx=[T("drag... drag...", 1200, 250, 80, 0.2, "#ffffff")]),
 S("If it reaches the locomotive, Jackson is dead. And nobody can stop the train.", BX(cam=(1.8, 2.0, 900, 560)), a=[(N, 900, "think", "worried", 1, 1.0, None, FB)], fx=[T("NO DRIVER = NO BRAKES", 1100, 300, 80, 0.4, "#e03131")]),
 S("So I climb the ladder. The wind hits me so hard I almost let go.", RF(cam=(1.6, 1.8, 600, 700), pre=[("land", 1.6)]), a=[(N, 600, "arms_up", "scared", 1, 1.0, None, 800)], shake=6, fx=[T("WHOOOSH", 900, 330, 120, 0.2, "#ffffff")]),
 S("On the roof. The world is flying past. Fields. Trees. Sky.", RF(cam=(1.0, 1.06), pre=[("land", 1.6)]), a=[(N, 400, "crouch", "shock", 1, 1.0, None, RY)]),
 S("A branch whips past my head. My cap almost flies off. I catch it with one hand.", RF(cam=(1.8, 2.0, 400, 600), pre=[("land", 1.6)]), a=[(N, 400, "reach", "shock", 1, 1.0, None, RY)], shake=6, fx=[T("WHIP!", 650, 330, 130, 0.2, "#ffffff")]),
 S("Nobody touches the cap.", RF(cam=(2.2, 2.4, 400, 520), pre=[("land", 1.6)]), a=[(N, 400, "crouch", "determined", 1, 1.0, None, RY)], fx=[T("MY CAP", 650, 380, 100, 0.3, "#e03131")]),
 S("Three cars ahead: the zombie. A railroad worker. Orange vest. Crawling forward.", RF(cam=(1.6, 1.8, 1400, 640), pre=[("land", 1.6)]), a=[(ZG, 1400, "lie", "neutral", 1, 1.0, None, RY)], fx=[T("ORANGE VEST", 1500, 400, 90, 0.4, "#ff922b")]),
 S("I crawl after it. Hands on the cold metal. Don't look down. Don't look down.", RF(cam=(1.2, 1.3, 800, 640), pre=[("land", 1.6)]), a=[(N, (400, 800), "lie", "determined", 1, 1.0, None, RY)], fx=[T("DON'T LOOK DOWN", 900, 330, 100, 0.3)]),
 S("The train rocks left. My knee slips off the edge. For one second, there's nothing under my leg but air.", RF(cam=(1.8, 2.0, 700, 700), pre=[("land", 1.6)]), a=[(N, 700, "lie", "shock", 1, 1.0, None, RY+20)], shake=12, fx=[T("SLIP!", 900, 400, 150, 0.2, "#e03131")]),
 S("It turns its head. It sees me. And it starts crawling back. Toward me.", RF(cam=(1.4, 1.5, 1100, 640), pre=[("land", 1.6)]), a=[(N, 800, "lie", "scared", 1, 1.0, None, RY), (ZG, (1400, 1200), "lie", "neutral", -1, 1.0, None, RY)], fx=[T("IT SEES ME", 1100, 330, 110, 0.3, "#e03131")]),
 S("And behind it, a black hole in the mountain. The tunnel.", RF(cam=(1.0, 1.08), pre=[("land", 1.6)]), post=[("tunnelmouth", 0.5, 0.9)], a=[(N, 800, "lie", "shock", 1, 1.0, None, RY), (ZG, 1150, "lie", "neutral", -1, 1.0, None, RY)]),
 S("I lie flat. Press my face to the metal. The zombie doesn't know. It stands up.", RF(cam=(1.3, 1.4, 1000, 600), pre=[("land", 1.6)]), post=[("tunnelmouth", 0.9, 1.3)], a=[(N, 800, "lie", "scared", 1, 1.0, None, RY), (ZG, 1150, "zstand", "neutral", -1, 1.0, None, RY)], fx=[T("GET DOWN!", 1300, 260, 120, 0.3, "#e03131")]),
 S("Whoosh. Darkness. And the zombie is just... gone.", TN(cam=(1.0, 1.05)), post=[("black", 0.85)], shake=10, fx=[T("WHOOSH", W/2, 400, 160, 0.05, "#ffffff")]),
 # ================= TUNNEL
 S("Total darkness. I can't even see my own hands.", TN(cam=(1.2, 1.3)), post=[("black", 0.92)], fx=[T("...", W/2, 500, 140, 0.3, "#555555")]),
 S("Somewhere below me, metal scrapes on metal. Something under the train. Or someone.", TN(cam=(1.3, 1.4)), post=[("black", 0.9)], shake=4, fx=[T("SCRAAAPE", W/2, 650, 110, 0.3, "#888888")]),
 S("Here's the thing about darkness. Your eyes need time. About twenty to thirty minutes to fully adjust.", card="darkeyes"),
 S("Your pupils open wide and your eyes become thousands of times more sensitive. But not right away.", card="darkeyes"),
 S("I don't have thirty minutes. I crawl back by touch. Ladder. Rungs. Door.", TN(cam=(1.6, 1.8, 900, 560)), post=[("black", 0.75)], a=[(N, 900, "arms_up", "scared", 1)], fx=[T("rung... rung...", 1150, 330, 80, 0.3, "#aaaaaa")]),
 S("Tommy pulls me inside. The dog licks my whole face. I'm shaking.", BX(cam=(1.6, 1.8, 900, 640)), post=[DOG(1050, "happy", s=0.7, f=-1), ("black", 0.55)], a=[(N, 900, "sit", "scared", 1, 1.0, None, FB), (TM, 750, "crouch", "worried", 1, 1.0, None, FB)], fx=[T("LICK", 1200, 450, 110, 0.4, "#ff8fa3")]),
 S("Then the train slows down. Inside the tunnel. And stops.", TN(cam=(1.0, 1.06)), post=[("black", 0.6)], shake=8, fx=[T("STOP?!", W/2, 300, 160, 0.5, "#e03131")]),
 S("Jackson's voice from the front: rocks on the track. We walk from here.", TN(cam=(1.4, 1.5, 1300, 600)), post=[("beam", 1300, 560, -1)], a=[(J, 1350, "point", "determined", -1, 1.0, "flashlight")], fx=[T("ROCKS", 900, 300, 120, 0.4, "#ff922b")]),
 S("Walk. Through a dark tunnel. Carrying a sick professor. Perfect.", TN(cam=(1.2, 1.3)), post=[("beam", 700, 560, 1)], a=[(N, 700, "carry", "worried", 1, 1.0, "flashlight"), (M, 520, "carry", "worried", 1)]),
 S("Flashlights on. Wet walls. Old cables. Water dripping somewhere.", TN(cam=(1.0, 1.08)), post=[("beam", 600, 560, 1)], fx=[T("drip...", 1300, 300, 90, 0.3, "#74c0fc"), T("drip...", 1500, 450, 90, 0.7, "#74c0fc")]),
 S("My flashlight flickers. Low battery. On. Off. On.", TN(cam=(1.6, 1.8, 800, 560)), post=[("beam", 800, 560, 1)], fx=[T("flicker", 1100, 300, 90, 0.2, "#ffe066")]),
 S("Tommy smacks it against his hand. It comes back. Brighter. We both breathe again.", TN(cam=(1.6, 1.8, 800, 560)), post=[("beam", 800, 560, 1)], a=[(TM, 750, "reach", "determined", 1, 1.0, "flashlight")], fx=[T("SMACK", 1000, 300, 100, 0.2, "#ffffff")]),
 S("Mira and I carry Vetrova. Tommy holds the light. The dog leads.", TN(cam=(1.0, 1.06)), post=[("beam", 1100, 540, 1), DOG((800, 1300), "happy", True, 0.6, y=880)], a=[(TM, (500, 1000), "walk", "determined", 1, 1.0, "flashlight"), (N, (300, 800), "carry", "worried", 1), (M, (150, 650), "carry", "worried", 1)]),
 S("A sound behind us. Drip. Drip. Then a shuffle.", TN(cam=(1.6, 1.8, 500, 560)), post=[("beam", 900, 560, 1)], fx=[T("shuffle...", 400, 330, 100, 0.5, "#ffffff")]),
 S("Tommy swings the light back. Nothing. Just the dark train.", TN(cam=(1.2, 1.3)), post=[("beam", 1200, 560, -1)], a=[(TM, 1250, "point", "scared", -1, 1.0, "flashlight")], fx=[T("NOTHING...", 700, 300, 110, 0.4)]),
 S("Five hundred meters to go. Far ahead, a tiny white dot of daylight.", TN(cam=(1.0, 1.1)), post=[("dot", 10, 30)], fx=[T("500 m", W/2, 300, 140, 0.3, "#ffe066")]),
 S("Then the dog stops. And growls. At the walls.", TN(cam=(1.8, 2.0, 1000, 700)), post=[("beam", 700, 600, 1), DOG(1000, "bark", s=0.7, y=880)], fx=[T("GRRR", 1200, 500, 120, 0.3, "#ffffff")]),
 S("There are doors in the walls. Old maintenance rooms. One of them is wide open.", TN(cam=(1.6, 1.8, 1400, 560)), post=[("beam", 900, 560, 1)], fx=[T("OPEN", 1450, 300, 120, 0.4, "#e03131")]),
 S("Hands come out of the dark. Three. Four. Orange vests. The rest of the railroad crew.", TN(cam=(1.2, 1.3, 1300, 600)), post=[("beam", 900, 560, 1)], a=HORDE([1250, 1450, 1650, 1850], True), shake=8, fx=[T("3", 1250, 300, 110, 0.1, "#e03131"), T("4", 1450, 300, 110, 0.4, "#e03131")]),
 S("Run! Jackson grabs Vetrova's legs. We run toward the light.", TN(cam=(1.0, 1.06)), post=[("dot", 30, 80)], a=[(N, (500, 1100), "carry", "scared", 1), (J, (300, 900), "carry", "determined", 1), (TM, (700, 1300), "run", "scared", 1)] + HORDE([(-100, 300), (-300, 120)], True, 1), shake=6, fx=[T("RUN!", W/2, 250, 170, 0.05, "#e03131")]),
 S("Tommy trips on a rail. Falls. The flashlight rolls away into the dark.", TN(cam=(1.4, 1.5, 900, 700)), post=[("beam", 1300, 820, 1)], a=[(TM, 900, "lie", "shock", 1, 1.0, None, 880)], shake=8, fx=[T("TRIP!", 1100, 400, 140, 0.1, "#ffffff")]),
 S("A hand grabs his shoe. The dog bites the hand. I pull Tommy up by his hoodie. Go! Go!", TN(cam=(1.2, 1.3, 800, 640)), post=[DOG(700, "bark", s=0.7, f=-1, y=880)], a=[(N, 950, "reach", "angry", -1), (TM, 820, "scared", "scared", 1), (ZG, 500, "reach", "neutral", 1)], shake=8, fx=[T("GO! GO!", 1100, 300, 140, 0.4, "#e03131")]),
 S("The dot gets bigger. Bigger. Bigger.", TN(cam=(1.0, 1.2)), post=[("dot", 80, 400)], fx=[T("FASTER!", W/2, 250, 140, 0.4, "#ffe066")]),
 S("Daylight! We fall out onto the grass. Blinking. Half blind.", STA(cam=(1.0, 1.06)), post=[("flash",)], a=[(N, 500, "lie", "shock", 1, 1.0, None, 880), (TM, 700, "sit", "shock", 1, 1.0, None, 880)], fx=[T("LIGHT!", 1000, 300, 160, 0.2, "#ffe066")]),
 S("I count everyone. Mira. Tommy. Vetrova. Jackson. The dog. Me. Six. Everyone made it.", STA(cam=(1.2, 1.3, 800, 640)), a=[(M, 600, "stand", "worried", 1, 1.0, None, 880), (TM, 750, "sit", "worried", 1, 1.0, None, 880), (V, 900, "sit", "sleepy", 1, 1.0, None, 880), (J, 1100, "stand", "neutral", -1, 1.0, None, 880)], post=[DOG(1280, "happy", s=0.6, y=880)], fx=[T("6", 1400, 300, 170, 0.6, "#2b8a3e")]),
 S("Going from dark to light is faster. Just a few minutes. But those minutes hurt.", STA(cam=(1.6, 1.8, 600, 640)), a=[(N, 550, "crouch", "worried", 1, 1.0, None, 880)], fx=[T("OUCH", 800, 330, 120, 0.4)]),
 S("The crew stops at the tunnel exit. Right at the edge of the sunlight. Squinting. Swaying.", STA(cam=(1.4, 1.5, 300, 640)), a=HORDE([60, 160], False, 1, 800), fx=[T("THEY STOPPED", 500, 300, 110, 0.4, "#2b8a3e")]),
 S("Jackson whispers: I've seen that before. In the first days, they never came out at noon. Not right away.", STA(cam=(1.6, 1.8, 900, 600)), a=[(J, 900, "think", "worried", 1, 1.0, None, 880)], fx=[T("NOON", 1150, 300, 120, 0.4, "#ffe066")]),
 S("After so long in the dark, the sun blinds them too. They turn back into the tunnel.", STA(cam=(1.2, 1.3, 300, 640)), a=HORDE([(160, -40), (260, 40)], True, -1, 800)),
 # ================= STATION / END
 S("Below the hill, an old train station. A green sign: North Zone, twelve miles.", STA(cam=(1.4, 1.6, 1430, 480)), fx=[T("12 MILES", 1430, 260, 130, 0.4, "#2b8a3e")]),
 S("Jackson laughs. Twelve miles. We'll be there tomorrow.", STA(cam=(1.6, 1.8, 900, 600)), a=[(J, 900, "arms_up", "happy", 1, 1.0, None, 880)], fx=[T("TOMORROW!", 1150, 300, 120, 0.4, "#2b8a3e")]),
 S("He shows us a map. The North Zone is an old army base. Walls ten meters high. Doctors. Electricity. Hot showers.", STA(cam=(1.6, 1.8, 900, 600)), a=[(J, 900, "phone", "happy", 1, 1.0, "phone", 880), (TM, 1100, "stand", "happy", -1, 1.0, None, 880)], fx=[T("10 m WALLS", 1200, 260, 90, 0.2), T("HOT SHOWERS", 1200, 380, 90, 0.6, "#2b8a3e")]),
 S("Tommy says: hot showers. He says it like it's a prayer.", STA(cam=(2.0, 2.2, 1100, 560)), a=[(TM, 1100, "arms_up", "happy", -1, 1.0, None, 880)], fx=[T("SHOWER!", 1300, 300, 130, 0.3, "#74c0fc")]),
 S("On the station wall, a board covered in paper. Hundreds of notes. Photos. Names.", STA(cam=(1.8, 2.0, 1430, 580)), fx=[T("NOTES", 1430, 300, 120, 0.3)]),
 S("Looking for my son. We went north. Mom, if you read this, we're alive. I stop reading.", STA(cam=(2.2, 2.4, 1430, 560)), fx=[T("\"we're alive\"", 1430, 330, 80, 0.4, "#ffffff")]),
 S("Mira hugs Tommy. The dog runs circles in the grass. Vetrova smiles with her eyes closed.", STA(cam=(1.0, 1.06)), a=[(M, 800, "hug", "happy", 1, 1.0, None, 880), (TM, 900, "stand", "happy", -1, 1.0, None, 880), (V, 1150, "sit", "happy", 1, 1.0, None, 880)], post=[DOG((300, 650), "happy", True, 0.6, y=880)]),
 S("For one second, everything is okay.", STA(cam=(1.2, 1.4, 960, 500)), fx=[T("...", W/2, 300, 120, 0.3, "#ffffff")]),
 S("Then Jackson helps Tommy up from the grass. And Tommy's sleeve slides back.", STA(cam=(1.6, 1.8, 900, 620)), a=[(J, 800, "reach", "happy", 1, 1.0, None, 880), (TM, 1000, "reach", "worried", -1, 1.0, None, 880)]),
 S("Jackson sees the bite scar. His smile disappears.", STA(cam=(2.4, 2.6, 900, 560)), a=[(J, 850, "freeze", "shock", 1, 1.0, None, 880)], fx=[T("!!!", 1100, 300, 160, 0.3, "#e03131")]),
 S("He lets go. Steps back. Slowly. And says: you didn't tell me the kid was bitten.", STA(cam=(1.6, 1.8, 900, 600)), a=[(J, (850, 650), "freeze", "angry", 1, 1.0, None, 880), (TM, 1000, "scared", "scared", -1, 1.0, None, 880)], fx=[T("BITTEN.", 1150, 300, 130, 0.5, "#e03131")]),
 S("Mira steps between them. Tommy looks at me. Everyone is waiting for me to say something.", STA(cam=(1.2, 1.3, 900, 600)), a=[(J, 650, "freeze", "angry", 1, 1.0, None, 880), (M, 820, "stand", "determined", -1, 1.0, None, 880), (TM, 1000, "scared", "scared", -1, 1.0, None, 880), (N, 1200, "freeze", "worried", -1, 1.0, None, 880)]),
 S("If I tell him about the cure, he might take us to the North Zone as heroes. Or he might take the dog. And the formula.", STA(cam=(1.8, 2.0, 1200, 560)), a=[(N, 1200, "think", "think", -1, 1.0, None, 880)], fx=[T("HEROES?", 900, 280, 100, 0.2, "#2b8a3e"), T("OR...?", 1450, 380, 110, 0.6, "#e03131")]),
 S("The truth, or a lie? What should I tell Jackson? Write it in the comments.", card="question10"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
