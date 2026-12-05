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
FG = mk("foggy", 0.3, [("fog", 1.0)])
CP = mk("checkpoint", 0.3, [("fog", 0.7)])
GT, TE, CA, STA, ST = mk("gate", 0.25), mk("tent", 0.25), mk("camp", 0.3), mk("station", 0.2), mk("street")

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, DR = "guard", "doctor"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=False, f=-1, y=None):
    ks = [Z, ZW, ZG, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]

MUSIC = [(None, "Night Attack"), ("Eleven days ago", "Hidden Truth"), ("Morning. Twelve miles", "Dark Hallway"),
         ("Then the dog stops.", "Night Attack"), ("The fog thins.", "Hidden Truth"), ("A searchlight hits us.", "Night Attack"),
         ("Inside the gate,", "Horror Mytery"), ("Night in the camp.", "Dark Hallway"), ("In the morning,", "Horror Suspense")]

LINES = [
 # ================= HOOK
 S("The fog is so thick I can't see my own feet. And somewhere in it, something is breathing.", FG(cam=(1.2, 1.35, 900, 600)), post=[("redeyes", 6, 2)], a=[(N, 900, "freeze", "scared", 1)], fx=[T("hhhh...", 1300, 400, 90, 0.3, "#ffffff")]),
 S("Ten red eyes. Twenty. All around us.", FG(cam=(1.0, 1.08)), post=[("redeyes", 16, 3)], fx=[T("20", 1500, 300, 160, 0.4, "#e03131")]),
 S("My name is Niko. This is day eleven of the zombie apocalypse.", card="title11"),
 # ================= RECAP
 S("Eleven days ago, a lab called GenVita lost one test rat. Now the world belongs to the dead.", ST(cam=(1.0, 1.08)), post=[("rat", (200, 900), 860, 1.2, 1, True)], a=[(Z, (1500, 1300), "zwalk", "neutral", -1)], fx=[T("1 RAT", 1400, 300, 140, 0.2, "#e03131")]),
 S("This is my team. Mira, a scientist. Tommy, fifteen. Bitten, and cured.", card="recap"),
 S("Professor Vetrova, who made the cure. And a dog from the same lab. Immune. Her name is the password to the formula. It starts with B.", card="recap"),
 S("Yesterday, a stranger named Jackson brought us to a station twelve miles from the North Zone. A safe place. Walls. Doctors.", STA(cam=(1.3, 1.4, 1430, 520)), fx=[T("12 MILES", 1430, 260, 120, 0.4, "#2b8a3e")]),
 S("Then he saw the bite scar on Tommy's arm.", STA(cam=(2.2, 2.4, 900, 560)), a=[(J, 850, "freeze", "shock", 1, 1.0, None, F)], fx=[T("THE SCAR", 1150, 300, 120, 0.3, "#e03131")]),
 S("Lie to him, or tell the truth? I decided on the truth. All of it.", STA(cam=(1.4, 1.5, 1000, 600)), a=[(N, 1100, "point", "determined", -1, 1.0, None, F), (J, 850, "stand", "worried", 1, 1.0, None, F)], fx=[T("THE TRUTH", 1300, 300, 130, 0.4, "#2b8a3e")]),
 S("The bite. The cure. The dog. The hard drive. Everything.", STA(cam=(1.6, 1.8, 1000, 600)), a=[(N, 1100, "point", "determined", -1, 1.0, None, F)], fx=[T("BITE", 700, 250, 80, 0.05), T("CURE", 900, 330, 80, 0.25), T("DOG", 1100, 250, 80, 0.45), T("DRIVE", 1300, 330, 80, 0.65)]),
 S("Jackson was quiet for a long time. Then he said: if that's true, you just saved the world. If it's a lie, the Zone will shoot all of us.", STA(cam=(2.0, 2.2, 850, 560)), a=[(J, 850, "think", "worried", 1, 1.0, None, F)], fx=[T("TRUE?", 1100, 300, 120, 0.3, "#2b8a3e"), T("LIE?", 1100, 450, 120, 0.7, "#e03131")]),
 # ================= FOG ROAD
 S("Then he checked Tommy himself. Eyes. Pulse. Temperature. Thirty six point six. Perfectly normal.", STA(cam=(1.8, 2.0, 950, 560)), a=[(J, 850, "reach", "worried", 1, 1.0, "flashlight", F), (TM, 1050, "stand", "scared", -1, 1.0, None, F)], fx=[T("36.6", 1250, 300, 140, 0.6, "#2b8a3e")]),
 S("He said: okay, kid. Eleven days and you're not a zombie. That's either a miracle or a cure.", STA(cam=(1.6, 1.8, 950, 560)), a=[(J, 850, "stand", "happy", 1, 1.0, None, F)], fx=[T("MIRACLE?", 1200, 300, 110, 0.4)]),
 S("Morning. Twelve miles to walk. Vetrova can't walk. We find an old wheelbarrow behind the station.", STA(cam=(1.4, 1.5, 900, 640)), post=[("barrow", 900, 900)], a=[(TM, 700, "point", "happy", 1, 1.0, None, F)], fx=[T("TAXI!", 1100, 330, 130, 0.4, "#ffe066")]),
 S("Vetrova laughs for the first time in days. A professor of virology. In a wheelbarrow.", STA(cam=(1.8, 2.0, 900, 640)), post=[("barrow", 900, 900)], a=[(V, 860, "sit", "happy", 1, 0.8, None, 790)], fx=[T("HA HA", 1100, 330, 110, 0.3, "#ffffff")]),
 S("Then the fog rolls in. Thick and white. In ten minutes, we can't see further than five meters.", FG(cam=(1.0, 1.06)), post=[("barrow", (300, 900), 920)], a=[(N, (150, 750), "walk", "worried", 1), (TM, (0, 600), "walk", "worried", 1), (M, (450, 1050), "walk", "worried", 1)], fx=[T("5 m", 1400, 300, 150, 0.5, "#ffffff")]),
 S("Fog is just a cloud lying on the ground. Cold ground cools the air, and the water vapor turns into tiny droplets.", card="fogfact"),
 S("Pilots hate it. Drivers hate it. And today, I hate it most of all.", card="fogfact"),
 S("Mira whispers: hold hands. Nobody lets go. Nobody makes a sound.", FG(cam=(1.4, 1.5, 900, 600)), a=[(M, 750, "hug", "worried", 1), (TM, 900, "stand", "scared", 1), (N, 1050, "stand", "worried", 1)], fx=[T("SHH...", 1250, 300, 120, 0.3, "#ffffff")]),
 S("A crow screams somewhere above us. Tommy jumps so high he almost lands in the wheelbarrow with Vetrova.", FG(cam=(1.4, 1.5, 900, 560)), a=[(TM, 900, "arms_up", "shock", 1)], shake=6, fx=[T("CAW!", 1200, 250, 150, 0.05, "#ffffff")]),
 S("Nobody laughs. Not even me.", FG(cam=(1.8, 2.0, 1050, 560)), a=[(N, 1050, "stand", "scared", 1)], fx=[T("...", 1250, 330, 140, 0.3)]),
 S("Then the dog stops. Ears up. Nose down. A low growl.", FG(cam=(1.8, 2.0, 1100, 760)), post=[DOG(1100, "bark", s=0.8)], fx=[T("GRRR", 1300, 500, 120, 0.3, "#ffffff")]),
 S("Shapes in the fog. Left side. Right side. Walking slowly. Not toward us. Not yet.", FG(cam=(1.0, 1.06)), a=HORDE([(-100, 200), (1900, 1650), (2050, 1800)], True), post=[("redeyes", 6, 9)]),
 S("We freeze. A zombie walks past. One meter from Tommy. I can smell it. Wet dog and rotten meat.", FG(cam=(1.6, 1.8, 950, 560)), a=[(ZG, (1300, 700), "zwalk", "neutral", -1), (TM, 900, "freeze", "scared", 1)], fx=[T("1 m", 1100, 300, 140, 0.4, "#e03131")]),
 S("Tommy holds his breath so long his face turns red.", FG(cam=(2.4, 2.6, 900, 520)), a=[(TM, 900, "freeze", "shock", 1)], fx=[T("...", 1100, 330, 140, 0.4)]),
 S("Then the wheelbarrow squeaks. Eeeeek.", FG(cam=(2.0, 2.2, 900, 780)), post=[("barrow", 900, 920)], shake=4, fx=[T("EEEEEK", 1100, 600, 120, 0.1, "#ffffff")]),
 S("Every head in the fog turns toward us.", FG(cam=(1.0, 1.06)), post=[("redeyes", 18, 4)], shake=6, fx=[T("!!!", W/2, 300, 170, 0.3, "#e03131")]),
 S("Run! Mira pushes the wheelbarrow. Tommy pulls. I run behind with a stick.", FG(cam=(1.0, 1.06)), post=[("barrow", (400, 1500), 920), DOG((700, 1800), "happy", True)], a=[(TM, (500, 1600), "run", "scared", 1), (M, (300, 1400), "run", "scared", 1), (N, (100, 1200), "run", "angry", 1)] + HORDE([(-200, 500), (-400, 300)], True, 1), shake=6, fx=[T("RUN!", W/2, 250, 170, 0.05, "#e03131")]),
 S("The wheel hits a rock. Vetrova almost flies out. Jackson catches her in the air.", FG(cam=(1.4, 1.5, 1100, 640)), a=[(J, 1100, "reach", "shock", 1), (V, 1250, "lie", "shock", 1, 1.0, None, 760)], shake=10, fx=[T("CATCH!", 1300, 300, 140, 0.3)]),
 # ================= CHECKPOINT
 S("Behind us, footsteps in the fog. Fast ones. I don't look back. Looking back slows you down.", FG(cam=(1.2, 1.3, 600, 600)), a=HORDE([(-200, 300)], True, 1), fx=[T("DON'T LOOK BACK", 1100, 300, 100, 0.3, "#e03131")]),
 S("Out of the fog: a checkpoint. Sandbags. A red and white barrier. An empty guard booth.", CP(cam=(1.0, 1.08)), fx=[T("CHECKPOINT", W/2, 300, 110, 0.3, "#2b8a3e")]),
 S("We dive behind the sandbags. The zombies stumble past in the fog, following the squeak that isn't there anymore.", CP(cam=(1.2, 1.3, 400, 700)), a=[(N, 250, "crouch", "scared", 1), (TM, 400, "crouch", "scared", 1)] + HORDE([(900, 1600), (1100, 1900)], True, 1)),
 S("In the booth, a radio. A logbook. And a soldier's helmet with a name written inside. Private Daniels.", CP(cam=(2.0, 2.2, 1280, 600)), fx=[T("DANIELS", 1300, 380, 90, 0.4)]),
 S("The last entry in the logbook: they're coming through the fog. Don't wait for us.", CP(cam=(2.2, 2.4, 1280, 600)), fx=[T("\"don't wait for us\"", 1300, 330, 70, 0.3, "#e03131")]),
 S("Then the booth door creaks. Something under the table moves. A soldier. Green skin. Helmet missing. Private Daniels.", CP(cam=(2.0, 2.2, 1280, 640)), a=[(ZG, 1280, "crouch", "neutral", -1, 1.0, None, 820)], shake=6, fx=[T("DANIELS!", 1000, 330, 130, 0.4, "#e03131")]),
 S("His leg is stuck in the collapsed floor. He reaches for me. Fingers in the air. Snapping teeth.", CP(cam=(1.6, 1.8, 1150, 640)), a=[(ZG, 1280, "reach", "neutral", -1, 1.0, None, 820), (N, 1000, "lie", "shock", 1, 1.0, None, F)], fx=[T("SNAP!", 1150, 330, 130, 0.3, "#ffffff")]),
 S("I crawl back. Tommy grabs the logbook and a box of crackers. We leave Daniels where he is.", CP(cam=(1.2, 1.3, 900, 640)), a=[(TM, 800, "carry", "determined", 1), (N, 1000, "stand", "worried", -1)], fx=[T("CRACKERS!", 1100, 300, 110, 0.4, "#ffe066")]),
 S("Then I hear it. Far away. A low hum. Steady. Like a giant refrigerator.", CP(cam=(1.2, 1.3)), fx=[T("HMMMMM", W/2, 300, 140, 0.3, "#ffffff")]),
 S("Jackson smiles. That's the Zone's generator. We're close. Six miles, maybe less.", CP(cam=(1.6, 1.8, 900, 560)), a=[(J, 900, "point", "happy", 1)], fx=[T("6 MILES", 1150, 300, 130, 0.4, "#2b8a3e")]),
 S("Six miles, and we can hear it? Here's why. On cold, still mornings, the air near the ground is colder than the air above it.", card="soundfact"),
 S("Sound bends back down toward the ground instead of escaping into the sky. That's why faraway sounds can seem so clear on cold, still mornings and at night.", card="soundfact"),
 # ================= WALK TO GATE
 S("The fog thins. The sun comes through. And on the horizon: a wall.", GT(cam=(1.0, 1.15)), fx=[T("THE WALL", W/2, 220, 130, 0.4, "#2b8a3e")]),
 S("Ten meters high. Concrete. Barbed wire. Two watchtowers. A green sign. North Zone.", GT(cam=(1.3, 1.5, 960, 400)), fx=[T("10 m", 400, 300, 120, 0.3, "#ffe066")]),
 S("Tommy starts running toward it. I grab his hoodie. Wait. Slowly. Hands up.", GT(cam=(1.2, 1.3, 900, 640)), a=[(TM, 900, "run", "happy", 1), (N, 700, "reach", "worried", 1)], fx=[T("WAIT!", 1150, 300, 130, 0.3, "#e03131")]),
 S("A searchlight hits us. Even in daylight, it's blinding.", GT(cam=(1.0, 1.06)), post=[("searchlight", 180, 150)], a=[(N, 700, "arms_up", "shock", 1), (TM, 850, "arms_up", "scared", 1), (M, 1000, "arms_up", "worried", 1), (J, 1150, "arms_up", "neutral", 1)], fx=[T("FREEZE!", W/2, 300, 160, 0.3, "#e03131")]),
 S("A voice through a megaphone. Stop. Do not move. Is anyone in your group bitten?", GT(cam=(1.4, 1.5, 1740, 300)), post=[("searchlight", 180, 150)], fx=[T("ANYONE BITTEN?", 1500, 330, 100, 0.4, "#e03131")]),
 S("Rifle barrels poke out of the tower. All pointing at us. The dog barks at them like she's not scared of anything.", GT(cam=(1.3, 1.4, 1350, 620)), post=[DOG(1200, "bark", s=0.7, y=F)], fx=[T("WOOF! WOOF!", 1300, 600, 100, 0.3, "#ffffff")]),
 S("Jackson shouts back: one kid. Bitten eleven days ago. Cured. He's fine. I vouch for him.", GT(cam=(1.6, 1.8, 1150, 560)), a=[(J, 1150, "point", "determined", 1)], fx=[T("I VOUCH", 1350, 300, 120, 0.5, "#2b8a3e")]),
 S("Silence. Then laughter from the tower. Cured. Sure. And I'm the president.", GT(cam=(1.4, 1.5, 1740, 300)), fx=[T("HA! HA!", 1500, 330, 120, 0.3, "#ffffff")]),
 S("Behind us, the fog is moving again. Groaning. The zombies found the squeak.", GT(cam=(1.0, 1.06)), post=[("fog", 0.6)], a=HORDE([(-300, 50), (-150, 180), (-400, -60)], True, 1), fx=[T("THEY'RE BACK", 1300, 300, 110, 0.3, "#e03131")]),
 S("Jackson yells: open the gate or watch them eat us. Your choice, Brooks!", GT(cam=(1.6, 1.8, 1150, 560)), a=[(J, 1150, "point", "angry", 1)], fx=[T("OPEN IT!", 1350, 300, 140, 0.3, "#e03131")]),
 S("Ten seconds. Nothing. The first zombie reaches Mira's backpack.", GT(cam=(1.2, 1.3, 800, 600)), a=[(Z, 700, "reach", "neutral", 1), (M, 900, "scared", "scared", -1)], clock="0:10", shake=6, fx=[T("10", 1100, 300, 140, 0.2, "#e03131")]),
 S("Then a loud buzz. The gate slides open. Two soldiers pull us in. The gate slams behind us. Clang!", GT(cam=(1.0, 1.06)), a=[(B, 900, "reach", "determined", 1), (N, (600, 960), "run", "scared", 1), (TM, (500, 900), "run", "scared", 1)], shake=12, fx=[T("BZZZT", 960, 300, 120, 0.05, "#ffe066"), T("CLANG!", 960, 450, 150, 0.7, "#ffffff")]),
 # ================= INSIDE / QUARANTINE
 S("Inside the gate, a man in a uniform is waiting. Gray hair. Cold eyes. Colonel Brooks.", CA(cam=(1.6, 1.8, 960, 560)), a=[(B, 960, "stand", "angry", -1)], fx=[("tag", "BROOKS", "COLONEL", 1300, 300)]),
 S("He looks at Tommy's arm. Then at the dog. Then at Vetrova. Quarantine. All of you. Now.", CA(cam=(1.3, 1.4, 960, 600)), a=[(B, 960, "point", "angry", -1), (TM, 700, "freeze", "scared", 1)], post=[DOG(600, "scared", s=0.6)], fx=[T("QUARANTINE", 1250, 300, 120, 0.5, "#e03131")]),
 S("Quarantine. Funny word. It comes from Italian. Quaranta giorni. Forty days.", card="quarantine"),
 S("Over six hundred years ago, during the plague, ships arriving in Venice had to wait forty days before anyone could come ashore.", card="quarantine"),
 S("We get a tent instead of a ship. Green canvas. Two cots. A table with needles.", TE(cam=(1.0, 1.08)), a=[(N, 500, "stand", "worried", 1, 1.0, None, F), (TM, 650, "sit", "worried", 1, 1.0, None, 780)]),
 S("On the way to the tent, people stare at us. Hundreds of faces. Then they see Tommy's arm. And they step back.", CA(cam=(1.0, 1.08)), a=[("woman", 300, "stand", "shock", 1), ("guy", 500, "stand", "worried", 1), ("granny", 1500, "stand", "shock", -1), (TM, (800, 1100), "walk", "scared", 1)], fx=[T("BITTEN...", 1300, 300, 110, 0.4, "#e03131")]),
 S("A little girl gives Tommy a drawing. A dog with a cape. She says: for the brave boy. Tommy doesn't know what to say.", CA(cam=(1.8, 2.0, 1000, 600)), a=[("woman", 900, "reach", "happy", 1, 0.7), (TM, 1100, "stand", "happy", -1)], fx=[T("BRAVE BOY", 1300, 300, 110, 0.5, "#2b8a3e")]),
 S("A doctor comes in. Mask. Gloves. Tired eyes. Doctor Hayes. She takes blood from Tommy. Then from me. Then from the dog.", TE(cam=(1.4, 1.5, 960, 600)), a=[(DR, 960, "reach", "neutral", -1, 1.0, None, F), (TM, 780, "sit", "scared", 1, 1.0, None, 780)], fx=[T("BLOOD TEST", 1250, 300, 110, 0.4)]),
 S("Two hours later, she comes back. Her hands are shaking. She looks at Tommy like he's a miracle.", TE(cam=(1.8, 2.0, 960, 560)), a=[(DR, 960, "freeze", "shock", -1, 1.0, None, F)], clock="2:00", fx=[T("!!", 1200, 330, 140, 0.4, "#2b8a3e")]),
 S("She whispers: his blood is full of antibodies. I've never seen anything like it. It's true. It's all true.", TE(cam=(1.6, 1.8, 900, 600)), a=[(DR, 960, "stand", "happy", -1, 1.0, None, F), (TM, 780, "sit", "happy", 1, 1.0, None, 780)], fx=[T("IT'S TRUE", 1200, 300, 130, 0.5, "#2b8a3e")]),
 S("Tommy grins. Mira cries. Vetrova closes her eyes and says: finally.", TE(cam=(1.2, 1.3)), a=[(TM, 700, "arms_up", "happy", 1, 1.0, None, F), (M, 1000, "hug", "happy", -1, 1.0, None, F), (V, 1300, "sit", "happy", -1, 1.0, None, 780)]),
 S("Doctor Hayes says: with his blood and her formula, we could make a vaccine. For everyone. In weeks, not years.", TE(cam=(1.6, 1.8, 960, 600)), a=[(DR, 960, "point", "happy", -1, 1.0, None, F)], fx=[T("VACCINE", 1250, 300, 130, 0.4, "#2b8a3e")]),
 S("For one minute, the tent is the happiest place on Earth.", TE(cam=(1.2, 1.3)), fx=[T(":)", W/2, 300, 160, 0.3, "#ffe066")]),
 S("Then the tent flap opens. Colonel Brooks. Two soldiers behind him.", TE(cam=(1.4, 1.5, 1500, 560)), a=[(B, 1500, "stand", "angry", -1, 1.0, None, F), (B, 1700, "stand", "neutral", -1, 0.9, None, F)], fx=[T("...", 1600, 300, 140, 0.3)]),
 S("He says: the dog and the hard drive belong to the Zone now. For everyone's safety.", TE(cam=(1.8, 2.0, 1500, 560)), a=[(B, 1500, "point", "angry", -1, 1.0, None, F)], fx=[T("THE DOG", 1250, 280, 100, 0.2, "#e03131"), T("THE DRIVE", 1250, 400, 100, 0.5, "#e03131")]),
 S("Mira stands up. No. The formula needs a password. Only the dog's name opens it. And only Vetrova remembers it.", TE(cam=(1.6, 1.8, 1000, 560)), a=[(M, 1000, "stand", "angry", 1, 1.0, None, F)], fx=[T("NO.", 1250, 300, 150, 0.2, "#e03131")]),
 S("Brooks looks at Vetrova. She's asleep again. Or pretending to be.", TE(cam=(2.0, 2.2, 1300, 640)), a=[(V, 1300, "lie", "sleepy", -1, 1.0, None, 760)], fx=[T("Zzz...?", 1500, 400, 110, 0.4, "#ffffff")]),
 S("He says: then you'll stay here until she wakes up. And walks out.", TE(cam=(1.4, 1.5, 1500, 560)), a=[(B, (1500, 1900), "walk", "angry", 1, 1.0, None, F)], fx=[T("STAY.", 1300, 300, 140, 0.3, "#e03131")]),
 # ================= NIGHT / CLIFFHANGER
 S("Night in the camp. Hundreds of tents. Lamps. Generators humming. Somewhere a baby is crying. People. Real, living people.", CA(cam=(1.0, 1.1)), fx=[T("PEOPLE", 1300, 280, 130, 0.5, "#2b8a3e")]),
 S("We eat hot soup from tin cups. Real soup. Tommy has three bowls and still asks for more.", CA(cam=(1.6, 1.8, 900, 600)), a=[(TM, 900, "sit", "happy", 1), (N, 1100, "sit", "happy", -1)], fx=[T("SOUP!", 1100, 300, 130, 0.3, "#ff922b")]),
 S("Tommy falls asleep in two seconds. The dog sleeps at his feet, tied to the cot with a red leash.", TE(cam=(1.6, 1.8, 700, 700)), post=[DOG(800, "happy", s=0.7), ("leash", 650, 800)], a=[(TM, 650, "lie", "sleepy", 1, 1.0, None, 760)], fx=[T("Zzz", 900, 450, 110, 0.3, "#ffffff")]),
 S("I try to stay awake. I really try. But for the first time in eleven days, I feel safe.", TE(cam=(1.8, 2.0, 1300, 600)), a=[(N, 1300, "sit", "sleepy", -1, 1.0, None, 780)], fx=[T("SAFE...", 1500, 330, 110, 0.4)]),
 S("Around midnight, I hear footsteps outside. Slow. Careful. Somebody whispers. A man's voice.", TE(cam=(1.6, 1.8, 1500, 500)), fx=[T("step... step...", 1500, 330, 80, 0.2, "#ffffff"), T("psst...", 1600, 450, 90, 0.6, "#ffffff")]),
 S("A shadow on the tent wall. Tall. It stops right next to Tommy's cot. Then it moves on.", TE(cam=(1.2, 1.3, 800, 500)), post=[("silhouette", 750, 780)], fx=[T("SHADOW", 900, 280, 120, 0.3, "#e03131")]),
 S("I tell myself it's a guard. Just a guard. And I close my eyes.", TE(cam=(2.0, 2.2, 1300, 560)), a=[(N, 1300, "sit", "sleepy", -1, 1.0, None, 780)]),
 S("In the morning, Tommy is shaking me. Niko. Niko, wake up.", TE(cam=(1.4, 1.6, 1200, 600)), a=[(TM, 1100, "reach", "scared", 1, 1.0, None, F), (N, 1300, "sit", "shock", -1, 1.0, None, 780)], shake=6, fx=[T("WAKE UP!", 1300, 300, 140, 0.2, "#e03131")]),
 S("The red leash is still tied to the cot. But it's been cut. Clean. With a knife.", TE(cam=(2.2, 2.4, 700, 760)), post=[("leash", 650, 800)], fx=[T("CUT.", 900, 600, 150, 0.4, "#e03131")]),
 S("The dog is gone.", TE(cam=(1.2, 1.3, 700, 700)), a=[(TM, 700, "freeze", "shock", 1, 1.0, None, F), (N, 900, "freeze", "shock", -1, 1.0, None, F)], fx=[T("GONE", W/2, 300, 190, 0.3, "#e03131")]),
 S("And Jackson's cot is empty too.", TE(cam=(1.8, 2.0, 1450, 720)), fx=[T("EMPTY", 1450, 500, 140, 0.4, "#e03131")]),
 S("Outside, in the mud: boot prints. And paw prints. Side by side. Leading toward the north wall.", CA(cam=(1.4, 1.5, 960, 760)), post=[("prints",)], fx=[T("BOOTS + PAWS", 960, 600, 100, 0.4, "#e03131")]),
 S("Jackson? Colonel Brooks? Or someone we haven't met yet? Who took the dog? Write your guess in the comments.", card="question11"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
