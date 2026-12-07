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
PI = mk("pipe", 0.35)
NW = mk("northwall", 0.25, [("snow", 0.5)])
SF = mk("snowforest", 0.25, [("snow", 0.8)])
LK = mk("lake", 0.25, [("snow", 0.5)])
CB = mk("cabin", 0.3, [("snow", 0.7)])
CI = mk("cabin_in", 0.3, [("winframe",)])
TE, CA, ST = mk("tent", 0.25), mk("camp", 0.3), mk("street")

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, DR, GR = "guard", "doctor", "carter"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=False, f=-1, y=None):
    ks = [Z, ZW, ZG, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]

MUSIC = [(None, "Night Attack"), ("Twelve days ago", "Hidden Truth"), ("Morning. Tommy is", "Dark Hallway"),
         ("The pipe is", "Horror Suspense"), ("On the other side,", "Hidden Truth"), ("The tracks lead", "Dark Hallway"),
         ("Crack.", "Night Attack"), ("On the far shore, a hunting", "Horror Mytery"), ("Then the dog", "Night Attack")]

LINES = [
 # ================= HOOK
 S("I'm crawling through a pipe under a wall ten meters high. The water is ice cold. And something in here is crawling toward me.", PI(cam=(1.2, 1.35)), post=[("darkpipe", 960, 600)], a=[(N, 960, "crouch", "scared", 1, 1.1, "flashlight", 900)], fx=[T("scrrrape...", 1400, 300, 80, 0.4, "#ffffff")]),
 S("Two red eyes. Coming closer. Splash. Splash.", PI(cam=(1.6, 1.9)), post=[("redeyes", 1, 7), ("darkpipe", 960, 540)], shake=4, fx=[T("SPLASH!", 1300, 330, 120, 0.3, "#a5d8ff")]),
 S("My name is Niko. This is day twelve of the zombie apocalypse.", card="title12"),
 # ================= RECAP
 S("Twelve days ago, a lab called GenVita lost one test rat. Now the dead walk, and the living hide.", ST(cam=(1.0, 1.08)), post=[("rat", (200, 900), 860, 1.2, 1, True)], a=[(Z, (1500, 1300), "zwalk", "neutral", -1)], fx=[T("1 RAT", 1400, 300, 140, 0.2, "#e03131")]),
 S("This is my team. Mira, a scientist. Tommy, fifteen. Bitten, and cured.", card="recap"),
 S("Professor Vetrova, who made the cure. And a dog from the same lab. Immune. Her name is the password to the formula. It starts with B.", card="recap"),
 S("Yesterday we finally reached the North Zone. Walls. Soldiers. Hot soup. A doctor said Tommy's blood could become a vaccine.", CA(cam=(1.0, 1.1)), fx=[T("VACCINE", 1300, 280, 130, 0.5, "#2b8a3e")]),
 S("Then Colonel Brooks, the man in charge, said the dog and the hard drive belong to the Zone now.", TE(cam=(1.6, 1.8, 1500, 560)), a=[(B, 1500, "point", "angry", -1, 1.0, None, F)], fx=[T("MINE.", 1250, 300, 130, 0.3, "#e03131")]),
 S("And this morning, the dog's leash was cut. The dog was gone. So was Jackson, the stranger who brought us here.", TE(cam=(1.6, 1.8, 700, 700)), a=[(TM, 700, "freeze", "shock", 1, 1.0, None, F)], fx=[T("GONE", 1350, 300, 150, 0.4, "#e03131")]),
 S("Boot prints and paw prints in the mud. Side by side. Leading to the north wall.", CA(cam=(1.4, 1.5, 960, 760)), post=[("prints",)], fx=[T("BOOTS + PAWS", 960, 600, 100, 0.4, "#e03131")]),
 # ================= MORNING IN THE ZONE
 S("Morning. Tommy is so angry he kicks a bucket across the tent. Bang!", TE(cam=(1.4, 1.5, 800, 640)), a=[(TM, 800, "run", "angry", 1, 1.0, None, F)], shake=8, fx=[T("BANG!", 1100, 300, 140, 0.1, "#ffffff")]),
 S("He says: I trusted Jackson. He saw my scar and I trusted him anyway.", TE(cam=(1.8, 2.0, 800, 560)), a=[(TM, 800, "stand", "angry", 1, 1.0, None, F)], fx=[T("TRUSTED HIM", 1150, 300, 100, 0.4, "#e03131")]),
 S("Mira grabs his shoulders. Calm down. We don't know anything yet.", TE(cam=(1.4, 1.5, 900, 600)), a=[(M, 1000, "reach", "worried", -1, 1.0, None, F), (TM, 800, "stand", "angry", 1, 1.0, None, F)], fx=[T("CALM DOWN", 1250, 300, 110, 0.3)]),
 S("The tent flap opens. Colonel Brooks. Coffee in his hand. Clean uniform. Muddy boots.", TE(cam=(1.6, 1.8, 1500, 600)), a=[(B, 1500, "stand", "neutral", -1, 1.0, None, F)], fx=[T("MUDDY BOOTS?", 1250, 300, 100, 0.5, "#e03131")]),
 S("He says: your friend Jackson is a thief and a deserter. He stole the dog and ran. The gates stay locked. Nobody leaves.", TE(cam=(1.8, 2.0, 1500, 560)), a=[(B, 1500, "point", "angry", -1, 1.0, None, F)], fx=[T("NOBODY LEAVES", 1200, 300, 100, 0.4, "#e03131")]),
 S("He doesn't look surprised. Not even a little. And I can't stop looking at the mud on his boots.", TE(cam=(2.4, 2.6, 1500, 760)), a=[(B, 1500, "stand", "neutral", -1, 1.0, None, F)], fx=[T("HMM...", 1300, 500, 110, 0.4)]),
 S("When he leaves, Vetrova opens her eyes. She wasn't sleeping. She whispers: find her. Without the dog, the drive is just a piece of metal.", TE(cam=(2.0, 2.2, 1300, 640)), a=[(V, 1300, "lie", "worried", -1, 1.0, None, 760)], fx=[T("FIND HER", 1000, 300, 130, 0.5, "#2b8a3e")]),
 S("Mira stays with Vetrova. She hides the hard drive inside Vetrova's blanket. Tommy and I go after the prints.", TE(cam=(1.4, 1.5, 1100, 640)), a=[(M, 1100, "hug", "determined", -1, 1.0, None, F), (N, 600, "stand", "determined", 1, 1.0, None, F), (TM, 450, "stand", "determined", 1, 1.0, None, F)], fx=[T("THE PLAN", 900, 280, 120, 0.4)]),
 S("We follow them behind the supply crates. All the way to the north wall. And they stop at a drain grate.", NW(cam=(1.0, 1.08)), a=[(N, (200, 900), "walk", "worried", 1), (TM, (60, 760), "walk", "worried", 1)], fx=[T("DEAD END?", 1300, 300, 110, 0.5)]),
 S("The grate has been cut. Fresh cuts. Shiny metal. Somebody went out through here last night.", NW(cam=(2.0, 2.2, 1320, 740)), fx=[T("CUT!", 1320, 560, 140, 0.3, "#e03131")]),
 S("A guard walks along the wall. We drop into the snow behind the crates. He stops. Lights a cigarette. Walks on.", NW(cam=(1.2, 1.3, 500, 640)), a=[(B, (1700, 1100), "walk", "neutral", -1), (N, 280, "crouch", "scared", 1), (TM, 420, "crouch", "scared", 1)], fx=[T("SHH!", 700, 300, 130, 0.3, "#ffffff")]),
 S("Tommy looks at me. I look at the pipe. Neither of us wants to go first.", NW(cam=(1.6, 1.8, 1100, 680)), a=[(N, 1000, "think", "worried", 1), (TM, 850, "stand", "scared", 1)], fx=[T("YOU FIRST.", 1300, 300, 110, 0.3)]),
 S("I go first.", NW(cam=(2.0, 2.2, 1250, 740)), a=[(N, 1250, "crouch", "determined", 1, 0.9, "flashlight", F)]),
 # ================= THE PIPE
 S("The pipe is narrow, dark, and freezing. Icy water up to my wrists. My flashlight shows only a few meters ahead.", PI(cam=(1.0, 1.08)), post=[("darkpipe", 960, 560)], a=[(N, 960, "crouch", "worried", 1, 1.1, "flashlight", 900)], fx=[T("BRRR", 1400, 300, 120, 0.4, "#a5d8ff")]),
 S("Behind me, Tommy whispers: if a rat jumps on me, I'm going back. I'm serious.", PI(cam=(1.2, 1.3)), post=[("darkpipe", 960, 560)], a=[(TM, 960, "crouch", "scared", 1, 1.1, None, 900)], fx=[T("I'M SERIOUS", 1350, 300, 100, 0.4)]),
 S("A rat jumps on him. Squeak! He doesn't go back. He just screams very quietly.", PI(cam=(1.6, 1.8, 960, 640)), post=[("rat", (700, 1100), 880, 1.0, 1, False), ("darkpipe", 960, 560)], a=[(TM, 960, "crouch", "shock", 1, 1.1, None, 900)], shake=6, fx=[T("SQUEAK!", 1300, 330, 120, 0.2, "#ffffff")]),
 S("Then my flashlight finds the red eyes. A zombie. A soldier. Stuck in the pipe, wedged between two pipes in the dark.", PI(cam=(1.6, 1.8)), post=[("darkpipe", 960, 520)], a=[(ZG, 960, "crouch", "neutral", -1, 1.0, None, 860)], shake=6, fx=[T("STUCK", 1300, 300, 130, 0.4, "#e03131")]),
 S("His arms are free. His teeth are free. And he's between us and the exit.", PI(cam=(2.0, 2.2, 960, 560)), post=[("darkpipe", 960, 520)], a=[(ZG, 960, "reach", "neutral", -1, 1.0, None, 860)], fx=[T("SNAP! SNAP!", 1300, 330, 100, 0.2, "#ffffff")]),
 S("There's a gap above him. Tiny. I take off my backpack, lie flat in the water, and slide over his head.", PI(cam=(1.4, 1.5)), post=[("darkpipe", 960, 520)], a=[(ZG, 960, "reach", "neutral", -1, 1.0, None, 900), (N, (600, 1300), "lie", "scared", 1, 1.0, None, 640)], fx=[T("SLIDE", 1400, 300, 120, 0.4)]),
 S("His fingers scrape my hoodie. Cold. Slow. I keep sliding. I'm through.", PI(cam=(1.8, 2.0, 1100, 640)), post=[("darkpipe", 1100, 520)], a=[(N, 1200, "lie", "shock", 1, 1.0, None, 640)], shake=4, fx=[T("THROUGH!", 1400, 330, 110, 0.4, "#2b8a3e")]),
 S("Tommy slides next. Halfway over, the zombie grabs his foot. Tommy kicks. Kicks again.", PI(cam=(1.6, 1.8)), post=[("darkpipe", 960, 520)], a=[(ZG, 960, "reach", "neutral", -1, 1.0, None, 900), (TM, 1000, "lie", "scared", 1, 1.0, None, 640)], shake=10, fx=[T("KICK!", 1300, 300, 140, 0.1, "#e03131"), T("KICK!", 1450, 450, 140, 0.5, "#e03131")]),
 S("His shoe comes off in the zombie's hand. Tommy is free. The zombie chews the shoe.", PI(cam=(2.0, 2.2, 960, 640)), post=[("darkpipe", 960, 560)], a=[(ZG, 960, "zstand", "neutral", -1, 1.0, None, 900)], fx=[T("MY SHOE!", 1300, 330, 120, 0.3, "#ffe066")]),
 S("Tommy whispers: that was a brand new shoe. I found it in a mall. Size ten.", PI(cam=(1.6, 1.8, 1100, 600)), post=[("darkpipe", 1100, 560)], a=[(TM, 1100, "crouch", "angry", 1, 1.1, None, 900)], fx=[T("SIZE 10", 1400, 300, 110, 0.4)]),
 # ================= SNOW FOREST
 S("On the other side, snow. Pine trees. Silence. And the prints, going straight into the forest.", SF(cam=(1.0, 1.1)), a=[(N, (300, 800), "walk", "worried", 1), (TM, (150, 650), "walk", "worried", 1)], fx=[T("THE FOREST", 1300, 280, 110, 0.4)]),
 S("Tommy walks with one shoe and one wet sock. Every second step goes crunch. Every other one goes squish.", SF(cam=(1.6, 1.8, 800, 700)), a=[(TM, (500, 1000), "walk", "worried", 1)], fx=[T("crunch", 900, 400, 90, 0.1, "#ffffff"), T("squish", 1150, 480, 90, 0.5, "#a5d8ff")]),
 S("I give him my socks. Both of them. He puts them on his bare foot like a winter boot.", SF(cam=(1.6, 1.8, 900, 640)), a=[(N, 800, "reach", "happy", 1), (TM, 1000, "sit", "happy", -1)], fx=[T("THANKS", 1250, 300, 110, 0.4, "#2b8a3e")]),
 S("Then Tommy stops. Look. Paw prints, deep in the snow. He asks: won't her paws freeze?", SF(cam=(1.8, 2.0, 900, 760)), post=[("prints",)], a=[(TM, 800, "point", "worried", 1)], fx=[T("COLD PAWS?", 1200, 330, 110, 0.4)]),
 S("Good news. Dogs have a trick. In their paws, arteries carrying warm blood run right next to the veins bringing cold blood back.", card="pawfact"),
 S("The warm blood heats the cold blood before it returns to the body. Scientists in Japan found this in 2011. A living heat exchanger.", card="pawfact"),
 S("Then I see something. Two sets of boot prints, not one. Big ones. And smaller ones.", SF(cam=(2.0, 2.2, 960, 800)), post=[("prints",)], fx=[T("TWO PEOPLE", 960, 600, 110, 0.4, "#e03131")]),
 S("And next to the prints: red drops in the snow. Blood.", SF(cam=(2.4, 2.6, 960, 860)), fx=[T("BLOOD", 960, 650, 130, 0.4, "#e03131")]),
 S("A branch cracks. A figure comes out of the trees. An orange hunting vest. Green skin. A zombie hunter.", SF(cam=(1.2, 1.3, 1300, 600)), a=[(ZG, (1700, 1300), "zwalk", "neutral", -1)], shake=4, fx=[T("CRACK!", 1500, 300, 130, 0.1, "#ffffff")]),
 S("We hide behind a pine. He sniffs. Turns toward us. Ten steps. Five.", SF(cam=(1.4, 1.5, 900, 640)), a=[(N, 700, "crouch", "scared", 1), (TM, 820, "crouch", "scared", 1), (ZG, (1400, 1050), "zwalk", "neutral", -1)], fx=[T("5", 1300, 300, 160, 0.4, "#e03131")]),
 S("Tommy shakes the tree. A whole roof of snow falls off the branches. Right on the zombie. Whump.", SF(cam=(1.2, 1.3, 1000, 600)), post=[("snow", 3.0)], a=[(ZG, 1050, "freeze", "neutral", -1)], shake=8, fx=[T("WHUMP!", 1200, 300, 150, 0.2, "#ffffff")]),
 S("Now he's a snowman. A very angry snowman. We run before he digs out.", SF(cam=(1.0, 1.08)), a=[(N, (600, 1500), "run", "happy", 1), (TM, (450, 1350), "run", "happy", 1)], fx=[T("RUN!", W/2, 280, 160, 0.2, "#e03131")]),
 S("Behind a fallen tree, we hear a groan. Not a zombie groan. A human one.", SF(cam=(1.6, 1.8, 1300, 700)), fx=[T("uhhh...", 1300, 450, 100, 0.3, "#ffffff")]),
 S("It's Jackson. Tied to a tree. A bruise on his face. His lips are blue from the cold.", SF(cam=(1.6, 1.8, 1100, 600)), post=[("rope", 1100, F)], a=[(J, 1100, "sit", "worried", -1, 1.0, None, F)], fx=[T("JACKSON!", 1400, 300, 130, 0.4, "#ffe066")]),
 S("Tommy says: you stole our dog. Jackson says: kid, if I stole your dog, why am I tied to a tree?", SF(cam=(1.6, 1.8, 1000, 600)), post=[("rope", 1100, F)], a=[(J, 1100, "sit", "angry", -1, 1.0, None, F), (TM, 850, "point", "angry", 1)], fx=[T("GOOD POINT", 1300, 300, 100, 0.6)]),
 S("He says: at midnight, I saw a man in a gray coat cut the leash. I followed him through the pipe. He was waiting for me out here.", SF(cam=(1.8, 2.0, 1100, 600)), post=[("rope", 1100, F)], a=[(J, 1100, "sit", "worried", -1, 1.0, None, F)], fx=[T("GRAY COAT", 1400, 300, 110, 0.4)]),
 S("He hit me with a rifle. When I woke up, I found this in the snow.", SF(cam=(1.4, 1.5, 1100, 600)), post=[("rope", 1100, F), ("badge", 1450, 420)]),
 S("A badge. GenVita. Security. R. Carter. The same lab that started all of this.", SF(cam=(1.2, 1.3, 1300, 540)), post=[("badge", 1300, 460)], fx=[T("GENVITA?!", 600, 650, 120, 0.4, "#e03131")]),
 S("And one more thing, Jackson says. He had a radio. And he was talking to somebody inside the Zone.", SF(cam=(2.0, 2.2, 1100, 560)), post=[("rope", 1100, F)], a=[(J, 1100, "sit", "worried", -1, 1.0, None, F)], fx=[T("INSIDE?", 1400, 300, 130, 0.4, "#e03131")]),
 S("I think about muddy boots. I think about a colonel who wasn't surprised. I cut the rope.", SF(cam=(1.4, 1.5, 1000, 600)), a=[(N, 900, "reach", "determined", 1), (J, 1100, "stand", "happy", -1)], fx=[T("SNIP", 1300, 300, 120, 0.3)]),
 # ================= FROZEN LAKE
 S("The tracks lead down to a lake. Frozen. Flat. White. A snowmobile track goes straight across it.", LK(cam=(1.0, 1.08)), a=[(N, 400, "stand", "worried", 1), (TM, 250, "stand", "worried", 1), (J, 550, "point", "neutral", 1)], fx=[T("2 HOURS AROUND", 1300, 300, 90, 0.3), T("10 MIN ACROSS", 1300, 420, 90, 0.6, "#2b8a3e")]),
 S("On the far shore, smoke. A chimney. Somebody is warm over there. And I bet somebody has our dog.", LK(cam=(1.8, 2.0, 1620, 470)), fx=[T("SMOKE", 1450, 300, 110, 0.4)]),
 S("Jackson kneels, takes out a knife, and drills a little hole in the ice. He measures it with his finger.", LK(cam=(1.8, 2.0, 800, 760)), a=[(J, 800, "crouch", "think", 1)], fx=[T("TEST", 1050, 500, 120, 0.3)]),
 S("Here's the rule. Two inches of ice: stay off. Four inches of clear ice, about ten centimeters: one person can walk. Six: a snowmobile.", card="icefact"),
 S("And ice is never the same thickness everywhere. A foot thick here, an inch over there. Clear blue ice is the strongest.", card="icefact"),
 S("Jackson says: four inches. Maybe five. Spread out. Ten feet apart. If it cracks, lie down.", LK(cam=(1.4, 1.5, 900, 640)), a=[(J, 900, "point", "determined", 1)], fx=[T("10 FT APART", 1200, 300, 110, 0.4)]),
 S("We walk. Slowly. The ice groans under us. A long, deep sound, like a whale.", LK(cam=(1.0, 1.06)), a=[(J, (300, 700), "walk", "worried", 1), (N, (50, 450), "walk", "worried", 1), (TM, (-200, 200), "walk", "worried", 1)], fx=[T("wooooommm", 1300, 300, 100, 0.3, "#a5d8ff")]),
 S("Halfway across, I look down. And something looks up at me. A face. Under the ice.", LK(cam=(1.8, 2.0, 960, 820)), post=[("underice", 960, 840)], fx=[T("!!!", 1300, 330, 160, 0.3, "#e03131")]),
 S("A frozen zombie. Red eyes open. Frozen solid. I tell myself it can't move. It can't move. It can't.", LK(cam=(2.2, 2.4, 960, 840)), post=[("underice", 960, 840)], fx=[T("FROZEN...", 1300, 600, 110, 0.4, "#a5d8ff")]),
 S("Crack.", LK(cam=(1.6, 1.8, 960, 760)), post=[("crack", 960, 800)], shake=8, fx=[T("CRACK!", W/2, 300, 180, 0.05, "#ffffff")]),
 S("Not under me. Under Tommy. The ice opens like a mouth, and he drops straight into the black water.", LK(cam=(1.2, 1.3, 960, 760)), pre=[("holeback", 960, 820)], post=[("holefront", 960, 820)], a=[(TM, 960, "arms_up", "shock", 1, 1.0, None, 1000)], shake=12, fx=[T("SPLASH!", 1300, 300, 150, 0.2, "#a5d8ff")]),
 S("He gasps. He can't breathe. The cold hits him like a punch.", LK(cam=(2.2, 2.4, 960, 700)), pre=[("holeback", 960, 820)], post=[("holefront", 960, 820)], a=[(TM, 960, "arms_up", "shock", 1, 1.0, None, 1000)], fx=[T("GASP!", 1250, 400, 130, 0.2, "#ffffff")]),
 S("Jackson shouts: don't run to him! Get down! I drop on my belly and crawl.", LK(cam=(1.2, 1.3, 800, 760)), pre=[("holeback", 1200, 820)], post=[("holefront", 1200, 820)], a=[(TM, 1200, "arms_up", "scared", -1, 1.0, None, 1000), (N, 700, "lie", "scared", 1, 1.0, None, 820)], fx=[T("GET DOWN!", 500, 300, 120, 0.3, "#e03131")]),
 S("Jackson yells to Tommy: turn around. Face the way you came. That ice held you before. It'll hold you again.", LK(cam=(1.6, 1.8, 1200, 720)), pre=[("holeback", 1200, 820)], post=[("holefront", 1200, 820)], a=[(TM, 1200, "reach", "scared", -1, 1.0, None, 1000)], fx=[T("TURN AROUND!", 900, 300, 110, 0.3)]),
 S("Arms flat on the ice. Kick your legs like you're swimming. Get your body horizontal. Slide out on your belly. Then roll away. Don't stand up.", card="outfact"),
 S("Tommy kicks. Slips. Kicks again. I push a long branch toward him. He grabs it.", LK(cam=(1.4, 1.5, 1000, 760)), pre=[("holeback", 1200, 820)], post=[("holefront", 1200, 820), ("branch", 700, 830, 1100, 790)], a=[(TM, 1200, "reach", "determined", -1, 1.0, None, 1000), (N, 600, "lie", "determined", 1, 1.0, None, 830)], shake=4, fx=[T("GRAB IT!", 1300, 300, 120, 0.3, "#2b8a3e")]),
 S("I pull. Jackson pulls my legs. Tommy slides out like a wet seal and rolls across the ice.", LK(cam=(1.0, 1.08)), pre=[("holeback", 1200, 820)], a=[(TM, (1100, 800), "lie", "scared", -1, 1.0, None, 830), (N, 600, "lie", "determined", 1, 1.0, None, 830), (J, 380, "crouch", "determined", 1)], fx=[T("ROLL!", 900, 300, 140, 0.4, "#2b8a3e")]),
 S("Rescue teams call it the one-ten-one rule. One minute to get your breathing under control.", card="onetenone"),
 S("Then about ten minutes before your arms and legs stop working. And around one hour before the cold knocks you out.", card="onetenone"),
 S("Tommy is shaking so hard his teeth sound like a typewriter. Jackson wraps him in his own jacket.", LK(cam=(1.6, 1.8, 900, 700)), a=[(TM, 900, "hug", "scared", 1), (J, 1050, "hug", "worried", -1)], fx=[T("click-click-click", 1300, 300, 80, 0.3, "#ffffff")]),
 S("Tommy says: one shoe, two of your socks, and now I'm a popsicle. Best day ever.", LK(cam=(1.8, 2.0, 900, 640)), a=[(TM, 900, "hug", "happy", 1)], fx=[T("BEST DAY EVER", 1250, 300, 100, 0.4, "#ffe066")]),
 S("Below us, the frozen zombie still stares up through the ice. I don't look down again.", LK(cam=(2.0, 2.2, 960, 840)), post=[("underice", 960, 840)], fx=[T("DON'T LOOK", 1300, 600, 110, 0.3, "#e03131")]),
 # ================= CABIN
 S("On the far shore, a hunting cabin. Smoke from the chimney. A red snowmobile. And a white van.", CB(cam=(1.0, 1.08)), fx=[T("THE CABIN", 1500, 260, 110, 0.3)]),
 S("On the side of the van, a word. Half scratched off, but I can still read it. GenVita.", CB(cam=(2.0, 2.2, 260, 700)), fx=[T("GENVITA", 700, 360, 120, 0.4, "#e03131")]),
 S("We crawl through the snow to the window. Warm yellow light. I count to three and look inside.", CB(cam=(1.6, 1.8, 750, 640)), a=[(N, 700, "crouch", "scared", 1), (TM, 520, "crouch", "scared", 1)], fx=[T("1... 2... 3...", 1150, 330, 100, 0.3)]),
 S("A stove. A table. A radio. A map on the wall with a red circle. Pickup.", CI(cam=(1.0, 1.08)), fx=[T("PICKUP?", 1400, 330, 100, 0.5, "#e03131")]),
 S("And in the corner, in a metal cage: our dog. Alive. Ears down. Tail tucked under.", CI(cam=(1.4, 1.5, 1150, 700)), post=[DOG(1150, "scared", s=0.8), ("cage", 1150, 860), ("winframe",)], fx=[T("SHE'S ALIVE", 900, 330, 110, 0.4, "#2b8a3e")]),
 S("Tommy squeezes my arm so hard it hurts. I don't care.", CI(cam=(1.2, 1.3)), post=[DOG(1150, "scared", s=0.8), ("cage", 1150, 860), ("winframe",)]),
 S("A man in a gray coat walks in. Tall. Short gray hair. A rifle on his back. Carter.", CI(cam=(1.2, 1.3, 800, 600)), a=[(GR, (500, 750), "walk", "neutral", 1)], post=[DOG(1150, "scared", s=0.8), ("cage", 1150, 860), ("winframe",)], fx=[("tag", "CARTER", "GENVITA", 1000, 300)]),
 S("He picks up the radio. Carter here. I have the K-9. No problems. Except one guy who followed me.", CI(cam=(1.6, 1.8, 650, 560)), a=[(GR, 750, "phone", "neutral", 1)], post=[("winframe",)], fx=[T("K-9", 1000, 330, 120, 0.4, "#e03131")]),
 S("A voice crackles back. Cold. Calm. Very familiar. Good. The helicopter comes at dawn. Bring the drive too.", CI(cam=(1.8, 2.0, 600, 560)), a=[(GR, 750, "phone", "neutral", 1)], post=[("winframe",)], fx=[T("*kshhh*", 900, 330, 100, 0.2, "#ffffff"), T("DAWN", 1100, 470, 110, 0.6, "#e03131")]),
 S("Carter says: the drive is still in their tent, Colonel. Inside your Zone.", CI(cam=(1.6, 1.8, 700, 560)), a=[(GR, 750, "phone", "neutral", 1)], post=[("winframe",)], fx=[T("COLONEL?!", 1100, 330, 130, 0.5, "#e03131")]),
 S("Colonel. Colonel Brooks. The man who locked us inside. The man with the muddy boots.", CI(cam=(1.0, 1.08)), post=[("winframe",)], shake=4, fx=[T("BROOKS!", W/2, 300, 160, 0.4, "#e03131")]),
 S("And Mira is alone in that tent. With Vetrova. And the hard drive.", TE(cam=(1.4, 1.5, 1100, 640)), a=[(M, 1100, "sit", "worried", -1, 1.0, None, 780), (V, 1350, "lie", "sleepy", -1, 1.0, None, 760)], fx=[T("MIRA!", 1500, 300, 140, 0.4, "#e03131")]),
 # ================= CLIFFHANGER
 S("Then the dog sees me through the window. Her tail starts wagging. And she barks. Woof! Woof! Woof!", CI(cam=(1.4, 1.5, 1150, 700)), post=[DOG(1150, "bark", s=0.8), ("cage", 1150, 860), ("winframe",)], shake=6, fx=[T("WOOF! WOOF!", 800, 330, 120, 0.1, "#ffffff")]),
 S("Carter turns. Slowly. He looks right at the window.", CI(cam=(2.0, 2.2, 750, 520)), a=[(GR, 750, "stand", "angry", -1)], post=[("winframe",)], fx=[T("...", 1000, 330, 160, 0.3)]),
 S("I drop into the snow. Footsteps inside. Heavy boots. Coming to the door.", CB(cam=(1.6, 1.8, 1080, 700)), a=[(N, 700, "lie", "scared", 1, 1.0, None, F), (TM, 520, "crouch", "scared", 1)], fx=[T("THUD. THUD.", 1350, 330, 110, 0.2, "#ffffff")]),
 S("Jackson whispers: we have about ten seconds. Fight, run, or hide. Your call, Niko.", CB(cam=(1.6, 1.8, 600, 640)), a=[(J, 600, "crouch", "worried", 1), (N, 750, "lie", "scared", 1, 1.0, None, F)], fx=[T("10 SECONDS", 1000, 300, 110, 0.4, "#e03131")]),
 S("The door handle turns.", CB(cam=(2.4, 2.6, 1080, 700)), shake=4, fx=[T("click.", 1300, 600, 120, 0.4, "#ffffff")]),
 S("Break in and grab the dog right now? Run back to warn Mira before the helicopter comes? Or hide and wait for dawn? What would you do? Write it in the comments.", card="question12"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
