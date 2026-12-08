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
PO = mk("porch", 0.35, [("snow", 0.5)])
CB = mk("cabin", 0.3, [("snow", 0.7)])
BK = mk("cabinback", 0.3, [("snow", 0.6)])
CI = mk("cabin_in", 0.3)
SF = mk("snowforest", 0.3, [("snow", 0.8)])
RV = mk("ravine", 0.3, [("snow", 0.6)])
SL = mk("skilift", 0.3, [("snow", 0.5)])
SC = mk("snowcave", 0.3)
WO = mk("wallout", 0.3, [("snow", 0.4)])

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, GR = "guard", "carter"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [Z, ZW, ZG, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]
def RIDERS(x, f=1, dogx=None):
    a = [(J, x + 120*f, "sit", "determined", f, 0.9, None, F - 110), (N, x - 10*f, "sit", "scared", f, 0.9, None, F - 110), (TM, x - 140*f, "sit", "scared", f, 0.9, None, F - 110)]
    return a

MUSIC = [(None, "Night Attack"), ("Behind the cabin,", "Dark Hallway"), ("The snowmobile coughs.", "Night Attack"),
         ("The tracks end", "Horror Suspense"), ("The engine sputters.", "Hidden Truth"), ("At dawn,", "Horror Mytery"),
         ("The radio crackles.", "Night Attack")]

LINES = [
 # ================= STRAIGHT INTO THE PROBLEM
 S("The door handle turns. Click. And I'm lying in the snow right under the window.", CB(cam=(1.6, 1.8, 1080, 700)), a=[(N, 950, "lie", "scared", 1, 1.0, None, F)], shake=3, fx=[T("click.", 1300, 600, 110, 0.1, "#ffffff")]),
 S("Jackson grabs my hood and drags me under the porch. Tommy dives in after us. One sock, one shoe.", PO(cam=(1.0, 1.08)), a=[(J, 700, "crouch", "determined", 1, 1.0, None, 860), (N, 950, "lie", "scared", 1, 1.0, None, 900), (TM, 1200, "crouch", "scared", 1, 1.0, None, 860)], fx=[T("UNDER!", 1500, 360, 120, 0.2, "#ffffff")]),
 S("Boots. Right above my face.", card="title13"),
 S("The boots stop at the edge of the porch. Carter, the GenVita guard. A rifle on his back.", PO(cam=(1.4, 1.5, 960, 500)), post=[("boots", 900, 980, 520)], fx=[T("THUD.", 1300, 330, 120, 0.1, "#ffffff")]),
 S("He's looking at the snow. At our footprints. Three sets of them, leading straight to the porch.", PO(cam=(1.6, 1.8, 960, 700)), post=[("boots", 980, 980, 520), ("prints",)], fx=[T("OUR TRACKS!", 1300, 330, 110, 0.4, "#e03131")]),
 S("He crouches. I can see his knees. In one second, I'll see his eyes.", PO(cam=(2.0, 2.2, 960, 560)), post=[("boots", 980, 980, 620)], shake=3, fx=[T("1...", 1300, 360, 140, 0.3, "#e03131")]),
 S("Jackson packs a snowball. Quiet. Fast. He throws it out the side, far into the trees.", PO(cam=(1.2, 1.3, 700, 700)), post=[("snowball", 700, 750, 1900, 500)], a=[(J, 700, "point", "determined", 1, 1.0, None, 860)], fx=[T("THROW", 1300, 330, 120, 0.3)]),
 S("Thump. Carter's boots turn toward the sound. He walks off the porch, toward the forest.", PO(cam=(1.0, 1.08)), post=[("boots", 980, 1900, 520)], fx=[T("THUMP", 1600, 330, 120, 0.1, "#ffffff")]),
 S("And then the forest answers. A groan. Then another. Then ten.", CB(cam=(1.0, 1.08)), a=HORDE([1700, 1800, 1900, 2000], f=-1), fx=[T("GROAN...", 1400, 260, 120, 0.3, "#8ce99a")]),
 S("The barking from the cabin called them. Zombies are coming out of the pines. Hunters in orange vests. A ranger. A man in pajamas.", CB(cam=(1.2, 1.3, 1400, 640)), a=HORDE([1300, 1500, 1700, 1850], f=-1), shake=4, fx=[T("HORDE!", 1000, 260, 140, 0.3, "#e03131")]),
 S("Carter runs back. He jumps on the snowmobile and pulls the cord. Nothing. Pulls again. Nothing.", CB(cam=(1.6, 1.8, 1600, 700)), a=[(GR, 1600, "reach", "scared", -1, 1.0, None, F - 60)], fx=[T("rrr... rrr...", 1250, 330, 100, 0.3, "#ffffff")]),
 S("He climbs onto the roof of the van. The zombies surround it. He's stuck up there like a cat in a tree.", CB(cam=(1.0, 1.08)), a=[(GR, 270, "freeze", "scared", 1, 0.9, None, 600)] + HORDE([150, 330, 480], walk=False, f=1), fx=[T("STUCK!", 800, 260, 130, 0.4, "#ffe066")]),
 S("That's our chance. The cabin is empty. And the dog is inside.", PO(cam=(1.4, 1.5, 960, 700)), a=[(N, 960, "crouch", "determined", 1, 1.0, None, 860)], fx=[T("GO!", 1300, 330, 150, 0.2, "#2b8a3e")]),
 # ================= THE CABIN
 S("Behind the cabin, a back door. Locked. A window. Not locked. I climb through it head first.", BK(cam=(1.2, 1.3, 1200, 600)), a=[(N, 1330, "reach", "determined", -1, 1.0, None, 640), (TM, 1100, "stand", "scared", 1)], fx=[T("IN!", 1600, 330, 130, 0.3)]),
 S("I land on the floor with my face in Carter's boots. Old, wet, and they smell like soup.", CI(cam=(1.6, 1.8, 900, 800)), a=[(N, 900, "lie", "shock", 1, 1.0, None, F)], fx=[T("EWW", 1200, 500, 120, 0.3, "#8ce99a")]),
 S("The dog sees me. Her tail goes crazy. She licks my hand through the bars.", CI(cam=(1.4, 1.5, 1150, 700)), post=[DOG(1150, "happy", s=0.8), ("cage", 1150, 860)], a=[(N, 900, "reach", "happy", 1)], fx=[T("LICK!", 1400, 400, 120, 0.3, "#ffe066")]),
 S("But the cage has a padlock. A big one. And the key is on Carter's belt, on the roof of a van, in a crowd of zombies.", CI(cam=(2.0, 2.2, 1150, 700)), post=[DOG(1150, "scared", s=0.8), ("cage", 1150, 860), ("padlock", 1300, 760)], fx=[T("LOCKED", 900, 400, 120, 0.3, "#e03131")]),
 S("Then I see them on the table. Bolt cutters. The same ones Carter used to cut the drain grate.", CI(cam=(1.6, 1.8, 680, 620)), post=[("cutters", 680, 630)], fx=[T("BOLT CUTTERS", 1000, 400, 100, 0.4, "#2b8a3e")]),
 S("I squeeze the handles with my whole body. My face goes red. Snap.", CI(cam=(1.8, 2.0, 1250, 740)), post=[DOG(1150, "scared", s=0.8), ("cage", 1150, 860), ("padlock", 1300, 760)], a=[(N, 1000, "reach", "angry", 1)], shake=8, fx=[T("SNAP!", 1450, 450, 160, 0.5, "#ffffff")]),
 S("The door swings open. She jumps on me and knocks me flat on my back.", CI(cam=(1.2, 1.3, 1000, 700)), post=[("cageopen", 1150, 860), DOG(900, "happy", run=True, s=0.8)], a=[(N, 800, "lie", "happy", 1, 1.0, None, F)], fx=[T("FREE!", 1300, 330, 150, 0.3, "#2b8a3e")]),
 S("Tommy grabs Carter's radio from the table. Jackson rips the map off the wall. The one with the red circle.", CI(cam=(1.0, 1.08)), post=[("radio", 600, 520)], a=[(TM, 520, "reach", "determined", 1), (J, 1000, "reach", "determined", 1)], fx=[T("RADIO + MAP", 1300, 260, 100, 0.4)]),
 S("Crash. A zombie hand comes through the front window. Glass everywhere.", CI(cam=(1.4, 1.5, 1600, 500)), a=[(Z, 1650, "reach", "neutral", -1, 1.0, None, 760)], shake=12, fx=[("flash", 0.1), T("CRASH!", 1200, 300, 150, 0.1, "#ffffff")]),
 S("The hand finds the door handle from outside. The front door starts to open.", CI(cam=(1.6, 1.8, 1500, 600)), a=[(Z, 1600, "reach", "neutral", -1, 1.0, None, 860)], shake=4, fx=[T("CREAK...", 1200, 330, 110, 0.2, "#ffffff")]),
 S("Jackson kicks the table across the room and jams it under the handle. Bang. The door holds. For now.", CI(cam=(1.2, 1.3, 1300, 640)), a=[(J, 1300, "run", "angry", 1)], shake=8, fx=[T("BANG!", 900, 330, 150, 0.1, "#ffffff")]),
 S("Behind the door, more fists. Then the whole wall shakes.", CI(cam=(1.6, 1.8, 1500, 600)), shake=10, fx=[T("BOOM! BOOM!", 1100, 330, 120, 0.1, "#e03131")]),
 S("Out the back. All of us. Out the window we came in.", BK(cam=(1.0, 1.08)), post=[DOG(1000, "happy", run=True, s=0.7)], a=[(N, (1300, 700), "run", "scared", -1), (TM, (1450, 850), "run", "scared", -1), (J, (1550, 950), "run", "determined", -1)], fx=[T("RUN!", 600, 300, 160, 0.2, "#e03131")]),
 # ================= THE SNOWMOBILE
 S("The snowmobile coughs. Jackson pulls the cord. Nothing. Carter flooded the engine.", CB(cam=(1.6, 1.8, 1600, 700)), a=[(J, 1550, "reach", "angry", 1, 1.0, None, F - 60)], fx=[T("FLOODED", 1200, 330, 110, 0.3, "#e03131")]),
 S("Jackson flips a little switch. The choke. Pulls once more. Vroom!", CB(cam=(1.8, 2.0, 1620, 720)), a=[(J, 1550, "reach", "happy", 1, 1.0, None, F - 60)], shake=6, fx=[T("VROOM!", 1300, 330, 150, 0.2, "#ffe066")]),
 S("Three people and a dog on one snowmobile. Tommy on the back. The dog on my lap.", CB(cam=(1.2, 1.3, 1500, 700)), post=[("sled", 1560, F, 1.0, 1), DOG(1560, "happy", s=0.5, y=F - 170)], a=RIDERS(1560), fx=[T("GO GO GO", 1100, 300, 110, 0.3)]),
 S("From the van roof, Carter screams: that dog is GenVita property!", CB(cam=(1.8, 2.0, 270, 560)), a=[(GR, 270, "point", "angry", 1, 0.9, None, 600)], fx=[T("PROPERTY?!", 700, 300, 120, 0.3, "#e03131")]),
 S("Tommy yells back: she's not property, she's family! And we're gone.", SF(cam=(1.0, 1.06)), post=[("speed",), ("sledmove", -400, 2300, F, 1.0, 1)], shake=4, fx=[T("FAMILY!", W/2, 260, 150, 0.2, "#2b8a3e")]),
 S("Pine branches slap my face. Snow in my mouth. Zombies run behind us, but they can't keep up.", SF(cam=(1.2, 1.3)), post=[("speed",), ("sled", 960, F, 1.0, 1), DOG(960, "happy", s=0.5, y=F - 170)], a=RIDERS(960) + HORDE([200, 40], f=1), shake=6, fx=[T("SLAP!", 1500, 300, 120, 0.2, "#ffffff")]),
 S("A fallen tree across the trail. Jackson yells: heads down! We duck. The trunk flies over our caps.", SF(cam=(1.2, 1.3)), post=[("speed",), ("sled", 960, F, 1.0, 1), ("branch", 600, 560, 1400, 600)], a=RIDERS(960), shake=8, fx=[T("DUCK!", 1500, 300, 140, 0.1, "#e03131")]),
 S("Then a hand grabs Tommy's leg. A hunter zombie jumped on the back of the snowmobile.", SF(cam=(1.6, 1.8, 760, 700)), post=[("sled", 960, F, 1.0, 1)], a=RIDERS(960) + [(ZG, 640, "reach", "neutral", 1, 0.9, None, F - 40)], shake=10, fx=[T("GRAB!", 400, 300, 140, 0.1, "#e03131")]),
 S("Tommy kicks with the socked foot. Kick. Kick. The zombie hangs on. The dog bites its sleeve and pulls.", SF(cam=(1.6, 1.8, 760, 700)), post=[("sled", 960, F, 1.0, 1), DOG(760, "bark", s=0.5, y=F - 170)], a=RIDERS(960) + [(ZG, 640, "reach", "neutral", 1, 0.9, None, F - 40)], shake=8, fx=[T("KICK!", 400, 300, 130, 0.1, "#ffffff"), T("GRRR!", 1100, 420, 110, 0.5, "#e03131")]),
 S("Rrrip. The sleeve tears. The zombie rolls into the snow behind us like a bowling ball.", SF(cam=(1.0, 1.08)), post=[("speed",), ("sled", 1200, F, 1.0, 1)], a=RIDERS(1200) + [(ZG, 300, "lie", "neutral", 1, 0.9, None, F)], fx=[T("STRIKE!", 400, 300, 140, 0.3, "#ffe066")]),
 S("Then the dog's ears go up. Both of them. She's staring at the sky. I hear nothing.", SF(cam=(1.8, 2.0, 960, 640)), post=[("sled", 960, F, 1.0, 1), DOG(960, "scared", s=0.5, y=F - 170)], a=RIDERS(960), fx=[T("?", 1250, 330, 160, 0.3)]),
 S("Dogs hear much higher sounds than we do. Humans top out around twenty thousand hertz. Dogs go up to about forty-five thousand.", card="dogear"),
 S("A whole minute later, I hear it too. A helicopter. Far away. Flying toward the North Zone.", SF(cam=(1.0, 1.08)), post=[("heli", 1600, 200, 0.6)], fx=[T("chop-chop-chop", 1100, 380, 90, 0.2, "#ffffff")]),
 S("Tommy turns on Carter's radio. And we hear a voice we know.", SF(cam=(1.4, 1.5, 900, 640)), post=[("radio", 960, 520)], a=[(TM, 820, "stand", "scared", 1)], fx=[T("*kshhh*", 1300, 330, 100, 0.2, "#ffffff")]),
 S("Colonel Brooks. He says: the dog is loose. Weld the drain pipe shut. And bring me the girl from the tent.", SF(cam=(1.8, 2.0, 960, 560)), post=[("radio", 960, 520)], fx=[T("THE GIRL?!", 1350, 300, 120, 0.4, "#e03131")]),
 S("The girl from the tent. Mira.", SF(cam=(2.2, 2.4, 960, 520)), post=[("radio", 960, 520)], shake=3, fx=[T("MIRA", 1350, 360, 150, 0.3, "#e03131")]),
 S("Jackson's jaw goes tight. He says: Brooks knew everything. The leash, the pipe, Carter. All of it.", SF(cam=(1.6, 1.8, 960, 600)), a=[(J, 960, "stand", "angry", 1)], fx=[T("ALL OF IT", 1300, 300, 110, 0.4, "#e03131")]),
 S("Tommy says: then we go back. Right now. Jackson says: then hold on tight.", SF(cam=(1.2, 1.3)), post=[("speed",), ("sled", 960, F, 1.0, 1)], a=RIDERS(960), shake=4, fx=[T("HOLD ON!", 1400, 300, 130, 0.2)]),
 # ================= RAVINE
 S("The tracks end at a ravine. A steep slope, white and smooth, all the way down. The fast way home is straight across it.", RV(cam=(1.0, 1.08)), post=[("sled", 500, 640, 0.8, 1)], a=[(J, 650, "point", "worried", 1, 0.85, None, 640)], fx=[T("SHORTCUT?", 1300, 300, 110, 0.4)]),
 S("Jackson kills the engine. He says: that slope is loaded. One wrong move and the whole thing comes down.", RV(cam=(1.6, 1.8, 600, 520)), a=[(J, 650, "stand", "worried", 1, 0.85, None, 640)], fx=[T("LOADED", 900, 260, 110, 0.3, "#e03131")]),
 S("And most avalanches that catch people are not started by nature. About nine out of ten are triggered by the victims themselves, or someone in their group.", card="avalfact"),
 S("A big one can move at around eighty miles an hour. You can't outrun that. Not even on a snowmobile.", card="avalfact"),
 S("So we go around. Slow. Along the trees. It takes forever.", RV(cam=(1.0, 1.08)), post=[("sledmove", 300, 900, 680, 0.8, 1)], fx=[T("SLOW...", 1300, 300, 110, 0.3)]),
 S("Halfway, the zombies catch up. A whole line of them, walking straight down the middle of the slope.", RV(cam=(1.2, 1.3, 1300, 400)), a=HORDE([1200, 1400, 1600, 1800], f=-1, y=500), fx=[T("NO NO NO", 800, 300, 120, 0.3, "#e03131")]),
 S("Whumpf. A deep sound under the snow. A crack shoots across the slope like lightning.", RV(cam=(1.4, 1.5, 1300, 400)), post=[("crack", 1300, 420)], shake=8, fx=[T("WHUMPF", 900, 300, 140, 0.1, "#ffffff")]),
 S("The whole slope slides. A white wave swallows the zombies, one, two, ten. Then silence.", RV(cam=(1.0, 1.08)), post=[("aval", 0.1)], shake=14, fx=[T("AVALANCHE!", W/2, 200, 140, 0.1, "#e03131")]),
 S("We're in the trees. We're fine. The dog shakes snow off her back, right into Tommy's face.", RV(cam=(1.6, 1.8, 500, 620)), post=[DOG(560, "happy", s=0.6, y=660)], a=[(TM, 400, "stand", "angry", 1, 0.85, None, 660)], fx=[T("THANKS.", 800, 300, 110, 0.4)]),
 S("Then the snow moves. One hand. One arm. A zombie digs itself out of the avalanche and starts crawling toward us.", RV(cam=(1.6, 1.8, 1100, 760)), a=[(Z, 1100, "lie", "neutral", -1, 0.85, None, 820)], fx=[T("STILL ALIVE?!", 700, 330, 110, 0.4, "#e03131")]),
 S("It's slow. Very slow. We are faster. Jackson starts the engine and we leave it behind.", RV(cam=(1.0, 1.08)), post=[("sledmove", 300, 1400, 680, 0.8, 1)], fx=[T("BYE!", 1500, 300, 130, 0.3, "#2b8a3e")]),
 # ================= OUT OF FUEL / SNOW CAVE
 S("The engine sputters. Cough. Cough. Out of fuel. Right next to an old ski lift.", SL(cam=(1.0, 1.08)), post=[("sled", 1300, F, 0.9, -1)], a=[(J, 1100, "stand", "angry", 1)], fx=[T("EMPTY", 1550, 330, 120, 0.3, "#e03131")]),
 S("The sun goes down. The cold comes fast. Tommy can't feel his foot. The one with only socks.", SL(cam=(1.6, 1.8, 800, 640)), a=[(TM, 800, "sit", "scared", 1)], fx=[T("NUMB", 1150, 330, 120, 0.4, "#a5d8ff")]),
 S("I take off my hoodie and wrap it around his foot. Now I'm cold too. Great plan, Niko.", SL(cam=(1.6, 1.8, 900, 640)), a=[(N, 1000, "reach", "worried", -1), (TM, 800, "sit", "scared", 1)], fx=[T("BRRR", 1300, 330, 120, 0.3, "#a5d8ff")]),
 S("That's how frostbite works. In the cold, your body squeezes the blood vessels near the skin to keep your heart and lungs warm.", card="frostfact"),
 S("So toes, fingers, ears and nose get the least warm blood. They freeze first.", card="frostfact"),
 S("The lift hut is locked and full of ice. So Jackson starts digging. Into a snowdrift. With his hands.", SL(cam=(1.4, 1.5, 1300, 700)), a=[(J, 1300, "crouch", "determined", 1), (N, 1050, "crouch", "determined", 1)], fx=[T("DIG", 1600, 330, 140, 0.2)]),
 S("A snow cave. Low door, little room inside. We crawl in, all three of us and the dog.", SC(cam=(1.0, 1.08)), post=[DOG(1000, "happy", s=0.6)], a=[(J, 700, "sit", "neutral", 1), (N, 1250, "sit", "worried", -1), (TM, 1450, "sit", "scared", -1)], fx=[T("HOME SWEET HOLE", W/2, 260, 100, 0.4)]),
 S("And here's the crazy part. A good snow cave can stay around zero Celsius inside, even when it's forty below outside.", card="cavefact"),
 S("Snow is full of tiny pockets of trapped air. That air is the insulation. Like a blanket made of winter.", card="cavefact"),
 S("The dog curls up on Tommy's frozen foot. She doesn't move all night. In the morning, his toes are pink again.", SC(cam=(1.6, 1.8, 1350, 760)), post=[DOG(1350, "happy", s=0.6)], a=[(TM, 1450, "lie", "happy", -1, 1.0, None, 820)], fx=[T("GOOD GIRL", 1000, 330, 120, 0.4, "#2b8a3e")]),
 S("Tommy whispers to her: when we find your real name, I'm giving you a medal.", SC(cam=(2.0, 2.2, 1350, 700)), post=[DOG(1350, "happy", s=0.6)], a=[(TM, 1450, "lie", "happy", -1, 1.0, None, 820)], fx=[T("A MEDAL", 1000, 330, 110, 0.4, "#ffe066")]),
 S("At midnight, the dog growls. Something is scratching at the entrance. Scratch. Scratch.", SC(cam=(1.6, 1.8, 1650, 760)), post=[DOG(1350, "bark", s=0.6)], fx=[T("SCRATCH...", 1250, 400, 110, 0.3, "#ffffff")]),
 S("A green hand pokes into the cave. Jackson slams a block of hard snow into the door hole. The hand pulls back.", SC(cam=(1.6, 1.8, 1600, 760)), a=[(J, 1450, "reach", "angry", 1)], shake=8, fx=[T("SLAM!", 1250, 400, 140, 0.1, "#ffffff")]),
 S("We hear it walk around the cave for an hour. Crunch. Crunch. Then it gives up and leaves.", SC(cam=(1.2, 1.3)), post=[DOG(1000, "scared", s=0.6)], a=[(J, 700, "sit", "worried", 1), (N, 1250, "sit", "scared", -1), (TM, 1450, "sit", "scared", -1)], fx=[T("crunch... crunch...", W/2, 300, 90, 0.3, "#ffffff")]),
 # ================= THE WALL AT DAWN
 S("At dawn, we walk the last mile on foot. Back to the North Zone wall.", WO(cam=(1.0, 1.08)), post=[DOG(400, "happy", run=True, s=0.6)], a=[(N, (100, 500), "walk", "determined", 1), (TM, (-50, 350), "walk", "determined", 1), (J, (-200, 200), "walk", "determined", 1)], fx=[T("THE WALL", 1300, 280, 110, 0.4)]),
 S("The drain pipe is welded shut. Fresh metal, still warm. Brooks did it overnight.", WO(cam=(1.8, 2.0, 700, 760)), fx=[T("WELDED", 1000, 520, 120, 0.3, "#e03131")]),
 S("Flashlights on top of the wall. Soldiers. We drop behind a snowdrift. The dog lies flat like she knows.", WO(cam=(1.2, 1.3, 800, 600)), post=[DOG(700, "scared", s=0.6)], a=[(B, 600, "stand", "neutral", 1, 0.7, None, 320), (B, 1100, "stand", "neutral", -1, 0.7, None, 320), (N, 900, "lie", "scared", 1, 1.0, None, F)], fx=[T("DOWN!", 1400, 330, 130, 0.2, "#e03131")]),
 S("A soldier looks straight at our snowdrift. Then he yawns, and turns away.", WO(cam=(1.6, 1.8, 600, 260)), a=[(B, 600, "stand", "sleepy", 1, 0.7, None, 320)], fx=[T("*YAWN*", 900, 330, 110, 0.4)]),
 S("Behind the wall, the helicopter. Landed. Blades still spinning.", WO(cam=(1.0, 1.08)), post=[("heli", 960, 90, 0.7)], shake=3, fx=[T("chop-chop", 1400, 330, 100, 0.2, "#ffffff")]),
 S("The radio crackles. Brooks again. But this time he's talking to me.", WO(cam=(1.6, 1.8, 600, 640)), post=[("radio", 760, 560)], a=[(N, 560, "stand", "scared", 1)], fx=[T("*kshhh*", 1000, 330, 100, 0.2, "#ffffff")]),
 S("He says: Niko. I know you have Carter's radio. You have something of mine. I have something of yours.", WO(cam=(1.8, 2.0, 760, 560)), post=[("radio", 760, 560)], fx=[T("SOMETHING OF YOURS", 1250, 300, 90, 0.4, "#e03131")]),
 S("Then another voice. Mira. Niko, don't do it, he's lying! The signal cuts off.", WO(cam=(2.0, 2.2, 760, 560)), post=[("radio", 760, 560)], shake=5, fx=[T("MIRA!", 1250, 330, 150, 0.2, "#e03131")]),
 S("Brooks comes back. Calm. The dog for the girl. Main gate. Ten minutes.", WO(cam=(1.2, 1.3, 1480, 600)), fx=[T("10 MIN", 1100, 300, 140, 0.4, "#e03131")]),
 S("Tommy hugs the dog. Jackson looks at the gate. And they both look at me.", WO(cam=(1.4, 1.5, 700, 640)), post=[DOG(560, "scared", s=0.6)], a=[(TM, 450, "hug", "sad", 1), (J, 900, "stand", "worried", -1), (N, 720, "stand", "worried", 1)], fx=[T("...", 1150, 330, 160, 0.3)]),
 S("If I give her up, we lose the password forever. If I don't, Mira pays for it. And the clock is already running.", WO(cam=(1.6, 1.8, 720, 600)), post=[DOG(560, "scared", s=0.6)], a=[(N, 720, "think", "worried", 1)], fx=[T("9:59", 1150, 330, 150, 0.2, "#e03131")]),
 S("Somewhere behind the wall, the helicopter blades keep spinning. Faster now.", WO(cam=(1.0, 1.08)), post=[("heli", 960, 90, 0.7)], shake=3, fx=[T("chop-chop-chop", 1400, 330, 100, 0.2, "#ffffff")]),
 S("Give him the dog and get Mira back? Find another way inside? Or call his bluff and make Brooks come to us? What would you do? Write it in the comments.", card="question13"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
