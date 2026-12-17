# Day 22 — THE ROOF. Owner rule 16.12: zombies in EVERY scene, chases through hordes, biggest zombie moment first.
# LOOP 1 (stairwell): stakes — Kane's helicopter takes off with Tommy in 5 minutes, the test-cage zombies are coming up the stairs behind us
#   / question — can we beat them to the roof? / twist — the roof door is chained from the other side, Kane locked us out
#   / hook — Daniels: the only other way is OUTSIDE, across the top of the dam… and the dam is full of zombies from the town.
# LOOP 2 (dam crest): stakes — 300 yards of road, two hundred zombies, fire-escape plan / question — how do we get through?
#   / twist — Jackson sets off a GenVita truck alarm, the horde turns to the noise… then he lights the leaking diesel: a wall of fire
#   / hook — the only way up is the intake tower ladder, ninety feet of ice, and something is already climbing it.
# LOOP 3 (ladder): stakes — icy ladder, zombie guard climbing below, Biscuit can't climb / question — will we make it up?
#   / twist — the zombie grabs my sneaker, I kick it off and it falls with the zombie; the top hatch is stuck, Jackson's shoulder breaks it
#   / hook — on the roof: the zombies broke the chained door, the horde is between us and the helicopter.
# LOOP 4 (roof + skid): stakes — the rotor is spinning, Tommy is banging on the window / question — can I reach him before takeoff?
#   / twist — I sprint, jump and catch the skid; the pilot is CALEB, alive, flying with a gun at his back; Vetrova is tied up inside
#   / hook — Kane: let go, or the boy gets the needle. Caleb mouths: hold on. Question for the comments.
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
ST = mk("stair22", 0.35)
CR = mk("damcrest", 0.3)
IN = mk("intake", 0.35)
RF = mk("roofpad", 0.3)
SK = mk("skyview", 0.35)
MR = mk("machroom", 0.4)

N, M, TM, J = "niko", "mira", "tema", "palych"
DN, HY = "soldier", "doctor"
GV, KN, CB, VT, Z, ZW, ZG = "gv", "kane", "caleb", "vetrova", "zombie", "zwoman", "zguard"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def TO(s):
    return ("clock22", "TAKEOFF IN: " + s)
def H_(n, y=F, s=0.8, seed=1, f=-1, x0=-200, x1=2100, sp=40, rows=2):
    return ("horde", n, y, s, seed, f, x0, x1, sp, rows)

MUSIC = [(None, "Night Attack"), ("Five minutes earlier", "Horror Suspense"), ("The crest road", "Night Attack"),
         ("The intake tower", "Dark Hallway"), ("Jackson hits the hatch", "Night Attack"), ("Then I see the pilot", "Horror Mytery")]

LINES = [
 # ================= FLASH-FORWARD
 S("I'm hanging from a helicopter. Two hundred zombies are right under my sneakers. And if I let go, I land in the middle of them.", SK(cam=(1.3, 1.45, 960, 520)), pre=[("eyesdark", 60, 3, 650, 1250)], post=[("skid", 960, 280, 900)], a=[(N, 960, "arms_up", "scared", 1, 0.95, None, 560)], shake=3, fx=[T("200 ZOMBIES", 1450, 300, 120, 0.15, "#e03131")]),
 S("Kane leans out of the door with a needle and smiles. Let go, Niko. Or the boy gets this.", SK(cam=(1.25, 1.4, 1000, 380)), pre=[("bigheli", 960, 330, 1.3)], post=[("syringe", 1150, 250)], a=[(KN, 1070, "point", "happy", -1, 0.55, None, 395)], fx=[T("LET GO?", 1450, 300, 130, 0.2, "#e03131")]),
 S("Day twenty-two.", card="title22"),
 S("Five minutes earlier. Tommy, the kid whose blood can cure all of this, is on Kane's helicopter. And I'm the only one close enough to stop it.", MR(cam=(1.0, 1.08)), post=[("redlight",), H_(6, F, 0.75, 2, -1, 1300, 2100, 20)], a=[(N, 700, "run", "determined", 1)], fx=[TO("05:00"), T("5 MINUTES", 1450, 300, 120, 0.2)]),
 S("Behind me, Kane's test cage is empty. Every zombie that was inside is now loose in the machine room. Jackson sprays the last of his extinguisher and throws it at them.", MR(cam=(1.2, 1.3, 1300, 600)), post=[("redlight",), ("snowblast",), H_(7, F, 0.8, 3, -1, 1200, 2100, 30)], a=[(J, 1100, "point", "angry", 1)], shake=3, fx=[TO("04:56"), T("RUN!", 1450, 300, 150, 0.1, "#e03131")]),
 S("Mira grabs my sleeve. Go get Tommy. Hayes and I will get the three hundred out the river door. Go!", MR(cam=(1.6, 1.8, 900, 560)), post=[("redlight",), H_(4, F, 0.6, 4, -1, 1500, 2100, 30, 1)], a=[(M, 860, "point", "determined", 1), (N, 1060, "stand", "determined", -1)], fx=[TO("04:54"), T("GO!", 1450, 300, 150, 0.1, "#c6ff3d")]),
 S("So it's me, Jackson, Daniels and Biscuit. Four of us against the stairs.", ST(cam=(1.0, 1.08)), post=[("redlight",)], a=[(N, 300, "run", "determined", 1, 0.8, None, 900), (J, 150, "run", "angry", 1, 0.85, None, 940), (DN, 30, "run", "determined", 1, 0.85, None, 960)], fx=[TO("04:52"), T("THE STAIRS", 1450, 300, 120, 0.2)]),
 S("We run. Up, up, up. My legs are burning after three floors. And below us, I hear them. Hundreds of feet. Shuffling. Groaning. Getting closer.", ST(cam=(1.2, 1.3, 600, 600)), post=[("redlight",), H_(6, 1060, 0.55, 5, 1, -300, 600, 60, 2)], a=[(N, 600, "run", "scared", 1, 0.7, None, 720)], shake=2, fx=[TO("04:40"), T("GROOOAN", 1450, 300, 120, 0.2, "#e03131")]),
 S("I look down through the gap in the railings. Green faces. Red eyes. The whole stairwell is full of zombies, and they are climbing.", ST(cam=(1.6, 1.8, 400, 900)), post=[("redlight",), H_(10, 1080, 0.6, 6, 1, -300, 900, 50, 3), ("eyesdark", 30, 8, 900, 1080)], shake=2, fx=[TO("04:35"), T("THEY CLIMB", 1450, 300, 120, 0.15, "#e03131")]),
 S("Twelve floors. Eleven. Ten. Daniels is counting out loud so he doesn't throw up. Biscuit runs ahead and barks every time she reaches a landing.", ST(cam=(1.2, 1.3, 960, 500)), post=[("redlight",), DOG(800, "happy", True, 0.55, 1, 600), H_(6, 1060, 0.55, 41, 1, -300, 500, 60, 2)], a=[(DN, 500, "run", "worried", 1, 0.7, None, 720)], fx=[TO("04:20"), T("10… 9… 8…", 1450, 300, 120, 0.3)]),
 S("A zombie in a white lab coat jumps out of the landing door right in front of Jackson. Jackson doesn't even slow down. He just body-checks it over the railing.", ST(cam=(1.4, 1.5, 900, 560)), post=[("redlight",)], a=[(J, 760, "run", "angry", 1, 0.8, None, 720), (Z, 1000, "scared", "angry", -1, 0.8, None, 690)], shake=5, fx=[TO("04:10"), T("BOOM", 1450, 300, 150, 0.1, "#ffe066")]),
 S("Top floor. There's the door. Green sign. Roof. I hit the push bar with both hands.", ST(cam=(1.6, 1.8, 1650, 400)), post=[("redlight",)], a=[(N, 1550, "reach", "determined", 1, 0.8, None, 570)], fx=[TO("04:00"), T("ROOF!", 1450, 600, 140, 0.1, "#c6ff3d")]),
 S("Clang. It moves one inch. Through the gap I see a thick chain and a padlock. On the other side. Kane locked us out.", ST(cam=(1.8, 2.0, 1650, 360)), post=[("redlight",), ("chain", 1520, 330, 260)], shake=4, fx=[TO("03:58"), T("LOCKED", 1450, 600, 140, 0.1, "#e03131")]),
 S("And below us, the groaning is two floors away. One floor. I can see their hands on the railing.", ST(cam=(1.2, 1.3, 960, 700)), post=[("redlight",), H_(8, 980, 0.7, 7, 1, -300, 900, 70, 2)], a=[(N, 1300, "scared", "scared", -1, 0.8, None, 600)], shake=3, fx=[TO("03:55"), T("ONE FLOOR", 1450, 300, 120, 0.1, "#e03131")]),
 S("Daniels grabs my shoulder and points at a window. He says: there's another way up. Outside. Across the top of the dam.", ST(cam=(1.6, 1.8, 900, 500)), post=[("redlight",)], a=[(DN, 900, "point", "determined", 1, 0.85, None, 620)], fx=[TO("03:54"), T("OUTSIDE", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("We kick out the window and jump onto the crest road. And I wish we hadn't.", CR(cam=(1.0, 1.08)), post=[H_(6, F, 0.7, 9, -1, 1600, 2300, 30)], a=[(N, 500, "crouch", "shock", 1)], shake=4, fx=[TO("03:50"), T("CRASH", 1450, 300, 140, 0.1)]),
 # ================= LOOP 2 — the dam crest
 S("The crest road is three hundred yards long. And it's full. Zombies from the whole town below came up here, drawn by the alarms and the lights.", CR(cam=(1.0, 1.08)), post=[H_(18, F, 0.65, 10, -1, -200, 2100, 25, 3)], fx=[TO("03:48"), T("300 YARDS", 1450, 200, 120, 0.2, "#ffe066")]),
 S("Two hundred of them, maybe more. Mail carriers. Construction workers. A lady still holding her shopping bag. All turning toward us at once.", CR(cam=(1.3, 1.4, 1300, 640)), post=[H_(14, F, 0.8, 11, -1, 900, 2200, 30, 3)], fx=[TO("03:46"), T("200+", 1450, 200, 150, 0.2, "#e03131")]),
 S("And at the far end, on top of the intake tower, I see red lights blinking. The helipad. The rotor is already turning.", CR(cam=(1.4, 1.55, 1500, 560)), post=[("heli", 1700, 420, 0.6), H_(8, F, 0.7, 40, -1, 900, 2200, 25)], fx=[TO("03:45"), T("THE HELIPAD", 1350, 200, 110, 0.2)]),
 S("Jackson whispers: we can't fight two hundred. Daniels whispers: we can't outrun them either. And they're both right.", CR(cam=(1.6, 1.8, 600, 600)), post=[H_(8, F, 0.8, 12, -1, 1000, 2200, 25)], a=[(J, 480, "stand", "worried", 1), (DN, 720, "stand", "worried", -1)], fx=[TO("03:43"), T("NO WAY", 1450, 200, 130, 0.2, "#e03131")]),
 S("Here's the thing about running. Your body has a fast fuel for full-speed sprinting. It lasts only about five to ten seconds.", card="sprintfact"),
 S("After that, you slow down no matter how scared you are. So you don't sprint early. You save your ten seconds for the moment that matters.", card="sprintfact"),
 S("The zombies start shuffling toward us. Then Biscuit growls at something on the left. A white GenVita truck parked against the railing.", CR(cam=(1.2, 1.3, 700, 650)), pre=[("gvtruck", 700, 860, 1.1, False)], post=[H_(10, F, 0.8, 13, -1, 1100, 2200, 40), DOG(400, "angry", False, 0.6)], fx=[TO("03:40"), T("GRRR", 1450, 200, 130, 0.2)]),
 S("Jackson smashes the window with his elbow and leans on the horn. And the truck alarm goes off. Wee-oo, wee-oo, wee-oo!", CR(cam=(1.4, 1.5, 700, 650)), pre=[("gvtruck", 700, 860, 1.1, True)], a=[(J, 900, "reach", "angry", -1)], shake=3, fx=[TO("03:38"), T("WEE-OO WEE-OO", 1400, 200, 100, 0.1, "#ffe066")]),
 S("Every zombie head turns to the noise. Zombies follow sound. And this is the loudest thing on the whole dam.", CR(cam=(1.0, 1.08)), pre=[("gvtruck", 700, 860, 1.1, True)], post=[H_(16, F, 0.65, 14, -1, 800, 2200, 70, 3)], fx=[TO("03:36"), T("NOISE", 1450, 200, 140, 0.2, "#ffe066")]),
 S("We slide behind the railing and crawl the other way. Twenty yards. Forty. Then a zombie in an orange vest looks right at me.", CR(cam=(1.4, 1.5, 1200, 660)), post=[H_(10, F, 0.7, 15, -1, 300, 900, 50)], a=[(N, 1200, "crouch", "scared", 1), (Z, 1420, "reach", "angry", -1)], fx=[TO("03:33"), T("SPOTTED", 1450, 200, 130, 0.1, "#e03131")]),
 S("It screams. The scream spreads through the horde like a wave. Half of them leave the truck and come for us.", CR(cam=(1.0, 1.08)), post=[H_(16, F, 0.7, 16, 1, -300, 1100, 90, 3)], a=[(N, 1450, "run", "scared", 1)], shake=4, fx=[TO("03:31"), T("AAARGH", 1450, 200, 140, 0.1, "#e03131")]),
 S("Then I smell it. Diesel. The truck's fuel tank is leaking, a dark puddle spreading across the road, right between us and them.", CR(cam=(1.4, 1.5, 900, 760)), pre=[("puddle", 900, 880, 420), ("gvtruck", 600, 860, 1.0, True)], post=[H_(10, F, 0.7, 17, 1, -300, 700, 60)], fx=[TO("03:29"), T("DIESEL", 1450, 200, 130, 0.2)]),
 S("Jackson pulls a red flare from his jacket. He says: stand back. He cracks it and throws.", CR(cam=(1.6, 1.8, 1200, 560)), post=[("flare", 1150, 620)], a=[(J, 1250, "arms_up", "angry", -1)], fx=[TO("03:27"), T("STAND BACK", 1450, 200, 110, 0.1, "#ffe066")]),
 S("Whoomp! A wall of fire jumps across the road. The first zombies walk straight into it, and the rest stop and stare.", CR(cam=(1.0, 1.08)), post=[("firewall", 500, 1200, 900, True), H_(12, F, 0.7, 18, 1, -300, 600, 20, 3)], shake=6, fx=[TO("03:25"), T("WHOOMP", 1450, 200, 150, 0.1, "#ff922b")]),
 S("Fire needs three things: heat, fuel and oxygen. Firefighters call it the fire triangle. Take away one of them, and the fire dies.", card="firefact"),
 S("But give it all three, a flare for heat, spilled diesel for fuel, and the open night air, and you get exactly what we needed. A wall.", card="firefact"),
 S("Behind the flames, two hundred red eyes. In front of us, the road is clear all the way to the tower. We run.", CR(cam=(1.2, 1.3, 960, 600)), post=[("firewall", 100, 800, 900, False), ("eyesdark", 40, 19, 560, 820)], a=[(N, (900, 1600), "run", "determined", 1), (J, (750, 1450), "run", "angry", 1), (DN, (600, 1300), "run", "determined", 1)], fx=[TO("03:20"), T("RUN!", 1450, 200, 150, 0.1, "#c6ff3d")]),
 # ================= LOOP 3 — the intake tower ladder
 S("The intake tower. A concrete column rising straight out of the reservoir. And one steel ladder on the outside. Ninety feet. Covered in ice.", IN(cam=(1.0, 1.08)), fx=[TO("03:10"), T("90 FEET", 1450, 300, 130, 0.2, "#ffe066")]),
 S("And something is already on it. A zombie guard in a GenVita uniform, halfway up, climbing slowly. Hand. Hand. Foot.", IN(cam=(1.4, 1.5, 960, 400)), a=[(ZG, 960, "arms_up", "angry", 1, 0.7, None, 560)], fx=[TO("03:08"), T("CLIMBING", 1450, 300, 120, 0.2, "#e03131")]),
 S("Biscuit can't climb a ladder. Daniels unzips his jacket, stuffs her inside and zips it up to her nose. She looks very offended.", IN(cam=(1.6, 1.8, 960, 860)), post=[DOG(1000, "sad", False, 0.45, 1, 900)], a=[(DN, 900, "hug", "determined", 1, 0.9, None, 1000)], fx=[TO("03:06"), T("OFFENDED", 1450, 300, 120, 0.2)]),
 S("Behind us, the fire is getting smaller. The first zombies are walking around it along the railing.", CR(cam=(1.2, 1.3, 600, 620)), post=[("firewall", 100, 700, 900, False), H_(8, F, 0.7, 20, 1, 300, 1300, 70)], fx=[TO("03:05"), T("THEY'RE COMING", 1350, 200, 110, 0.2, "#e03131")]),
 S("So we climb. Jackson first, then me, then Daniels with a dog in his jacket. The rungs are so cold they burn my fingers.", IN(cam=(1.2, 1.3, 960, 600)), a=[(J, 960, "arms_up", "determined", 1, 0.7, None, 420), (N, 960, "arms_up", "worried", 1, 0.7, None, 700), (DN, 960, "arms_up", "determined", 1, 0.7, None, 980)], fx=[TO("03:00"), T("CLIMB", 1450, 300, 140, 0.2)]),
 S("On an icy ladder there's one rule that keeps you alive. Three points of contact. Two hands and one foot, or two feet and one hand. Always.", card="ladderfact"),
 S("You move only one hand or one foot at a time. The other three hold you. If one slips, you're still on the ladder.", card="ladderfact"),
 S("Halfway up, my right foot slips on the ice. For one second I'm hanging by two hands and one foot. Three points. Just enough.", IN(cam=(1.6, 1.8, 960, 560)), a=[(N, 960, "arms_up", "scared", 1, 0.8, None, 700)], shake=4, fx=[TO("02:50"), T("SLIP!", 1450, 300, 150, 0.1, "#e03131")]),
 S("Then something grabs my left sneaker. I look down. The zombie guard. It climbed right past Daniels and it's pulling me off the ladder.", IN(cam=(1.6, 1.8, 960, 820)), a=[(N, 960, "arms_up", "scared", 1, 0.8, None, 700), (ZG, 960, "reach", "angry", 1, 0.8, None, 1020)], shake=5, fx=[TO("02:47"), T("IT'S GOT ME", 1350, 300, 120, 0.1, "#e03131")]),
 S("I kick. Once. Twice. On the third kick my sneaker comes off. And the zombie falls with it, all the way down into the black water. Splash.", IN(cam=(1.4, 1.5, 960, 900)), post=[("sneaker", 960, 900)], a=[(N, 960, "arms_up", "angry", 1, 0.8, None, 700)], shake=3, fx=[TO("02:45"), T("SPLASH", 1450, 300, 140, 0.2)]),
 S("One sneaker. One sock. Ninety feet of ice. Great.", IN(cam=(1.8, 2.0, 960, 600)), a=[(N, 960, "arms_up", "sad", 1, 0.8, None, 700)], fx=[TO("02:44"), T("GREAT", 1450, 300, 140, 0.2)]),
 S("And down on the crest road, the horde has reached the bottom of the tower. They're grabbing the ladder. Shaking it. The whole ladder rattles under my hands.", CR(cam=(1.0, 1.08)), post=[H_(16, F, 0.7, 21, 1, -300, 2100, 30, 3)], shake=5, fx=[TO("02:40"), T("RATTLE", 1450, 200, 140, 0.1, "#e03131")]),
 S("At the top, there's a steel hatch. Jackson pushes. It doesn't move. Ice has frozen it shut.", IN(cam=(1.6, 1.8, 960, 200)), post=[("hatch", 960, 120, False)], a=[(J, 960, "arms_up", "angry", 1, 0.8, None, 450)], fx=[TO("02:35"), T("FROZEN", 1450, 300, 140, 0.2, "#a5d8ff")]),
 S("Jackson hits the hatch with his shoulder. Once. Twice. Three times. On the fourth, it bursts open with a crack. Wind and noise pour in.", IN(cam=(1.4, 1.5, 960, 200)), post=[("hatch", 960, 120, True), ("wind",)], a=[(J, 960, "arms_up", "angry", 1, 0.8, None, 450)], shake=6, fx=[TO("02:30"), T("CRACK!", 1450, 300, 150, 0.1)]),
 # ================= LOOP 4 — the roof
 S("We crawl onto the roof. And there it is, fifty yards away. Kane's white helicopter. Rotor spinning. Wind blasting snow in my face.", RF(cam=(1.0, 1.08)), post=[("bigheli", 1250, 690, 0.65), ("wind",)], a=[(N, 300, "crouch", "determined", 1), (J, 160, "crouch", "angry", 1)], fx=[TO("02:20"), T("THE HELICOPTER", 1350, 200, 110, 0.2)]),
 S("In the side window, a face. Tommy. Banging on the glass with both hands. He sees me. His mouth makes one word: Niko.", RF(cam=(1.8, 2.0, 1240, 640)), post=[("bigheli", 1250, 690, 0.65), ("window", 1240, 640, "tommy")], fx=[TO("02:18"), T("TOMMY!", 1450, 300, 140, 0.1, "#ffe066")]),
 S("And then the stair door on the left bursts. The chain snaps. Kane locked us out, but she couldn't lock the zombies in.", RF(cam=(1.2, 1.3, 400, 600)), post=[("bigheli", 1250, 690, 0.65), H_(8, F, 0.75, 22, 1, -200, 600, 60, 2)], shake=6, fx=[TO("02:15"), T("SNAP!", 1450, 300, 150, 0.1, "#e03131")]),
 S("They pour out onto the roof. Twenty. Thirty. Between us and the helicopter, there's a whole crowd of them now.", RF(cam=(1.0, 1.08)), post=[("bigheli", 1250, 690, 0.65), H_(16, F, 0.7, 23, 1, -200, 1100, 50, 3)], fx=[TO("02:12"), T("30 ZOMBIES", 1450, 200, 120, 0.2, "#e03131")]),
 S("Jackson lights his last flare and holds it high. He yells: hey, ugly! Over here! And half the crowd turns toward him.", RF(cam=(1.4, 1.5, 400, 560)), post=[("flare", 420, 400), H_(10, F, 0.75, 24, -1, 500, 1100, 40)], a=[(J, 400, "arms_up", "angry", 1)], fx=[TO("02:10"), T("OVER HERE!", 1450, 200, 120, 0.1, "#ffe066")]),
 S("Daniels unzips his jacket. Biscuit shoots out like a rocket and runs circles around the zombies, barking. The other half turns to her.", RF(cam=(1.2, 1.3, 800, 640)), post=[DOG((300, 1100), "angry", True, 0.6), H_(10, F, 0.75, 25, 1, 600, 1300, 30)], fx=[TO("02:08"), T("WOOF WOOF", 1450, 200, 120, 0.1)]),
 S("There's a gap. Ten yards wide. Straight to the helicopter. This is my moment. My ten seconds.", RF(cam=(1.6, 1.8, 900, 600)), post=[("bigheli", 1250, 690, 0.65), H_(6, F, 0.75, 26, 1, -200, 500, 20), H_(6, F, 0.75, 27, -1, 1500, 2200, 20)], a=[(N, 700, "crouch", "determined", 1)], fx=[TO("02:05"), T("10 SECONDS", 1450, 200, 120, 0.1, "#c6ff3d")]),
 S("I run. One sneaker, one sock, slipping on the ice. A zombie lunges from the left. I duck. Another one from the right. Its fingers scrape my hood.", RF(cam=(1.2, 1.3, 900, 600)), post=[H_(5, F, 0.8, 28, 1, 300, 800, 30, 1)], a=[(N, (500, 1000), "run", "scared", 1), (Z, 760, "reach", "angry", 1), (ZW, 1150, "reach", "angry", -1)], shake=3, fx=[TO("02:03"), T("DUCK!", 1450, 200, 140, 0.1, "#e03131")]),
 S("And the helicopter lifts off. One foot. Two feet. Five. The skid swings right past my face.", RF(cam=(1.0, 1.08)), post=[("bigheli", 1250, 690, 0.65, 430), ("wind",)], a=[(N, 1100, "run", "determined", 1)], shake=4, fx=[TO("00:00"), T("TAKEOFF!", 1450, 200, 140, 0.1, "#e03131")]),
 S("I jump. With everything I've got. My hands hit cold metal. I'm holding the skid. And the roof drops away under my feet.", SK(cam=(1.2, 1.3, 960, 450)), post=[("skid", 960, 280, 900), ("wind",)], a=[(N, 960, "arms_up", "determined", 1, 0.95, None, 560)], shake=5, fx=[T("JUMP!", 1450, 300, 150, 0.1, "#c6ff3d")]),
 S("Down below, Jackson is waving the flare. Daniels is holding Biscuit back by the collar. She is barking at the sky. At me.", SK(cam=(1.0, 1.08)), pre=[("eyesdark", 50, 30, 650, 1250)], post=[("skid", 960, 280, 900)], a=[(N, 960, "arms_up", "scared", 1, 0.95, None, 560)], fx=[T("BISCUIT…", 1450, 300, 120, 0.2)]),
 S("And under them, the whole valley. The spillway town, every street full of zombies, all of them looking up at the helicopter.", SK(cam=(1.3, 1.4, 960, 900)), pre=[("eyesdark", 120, 31, 650, 1300)], post=[H_(12, 1250, 0.3, 32, 1, -200, 800, 10, 3), H_(12, 1250, 0.3, 33, -1, 1300, 2200, 10, 3)], fx=[T("THE WHOLE TOWN", 1350, 300, 110, 0.2, "#e03131")]),
 S("The door slides open above me. Kane. Her hair is perfect even in this wind. In one hand, a needle full of green liquid.", SK(cam=(1.25, 1.4, 1000, 380)), pre=[("bigheli", 960, 330, 1.3)], post=[("syringe", 1150, 250)], a=[(KN, 1070, "point", "happy", -1, 0.55, None, 395)], fx=[T("KANE", 1450, 300, 140, 0.2, "#e03131")]),
 S("She says: that's virus from the test cage, Niko. One drop and your friend becomes one of them. Let go, or the boy gets it.", SK(cam=(1.45, 1.6, 1000, 380)), pre=[("bigheli", 960, 330, 1.3)], post=[("syringe", 1150, 250)], a=[(KN, 1070, "point", "happy", -1, 0.55, None, 395)], fx=[T("LET GO", 1450, 300, 140, 0.1, "#e03131")]),
 S("Then I see the pilot. Gray hoodie. Beard. A bruise on his cheek. Caleb. Alive. Flying this thing with a GenVita guard holding a gun to his back.", SK(cam=(1.35, 1.5, 820, 330)), pre=[("bigheli", 960, 330, 1.3)], a=[(CB, 780, "stand", "worried", 1, 0.5, None, 390), (GV, 880, "point", "angry", -1, 0.5, None, 390)], fx=[T("CALEB?!", 1450, 300, 140, 0.1, "#ffe066")]),
 S("And behind Tommy, tied to a seat with tape over her mouth, Professor Vetrova. So that's where she went.", SK(cam=(1.8, 2.0, 960, 300)), post=[("window", 840, 260, "tommy"), ("window", 1120, 260, "vetrova")], fx=[T("VETROVA!", 1450, 300, 130, 0.2, "#a5d8ff")]),
 S("Caleb catches my eye in his mirror. He doesn't say anything. He just mouths two words. Hold on. And his hand moves on the stick, like he's about to do something crazy.", SK(cam=(1.5, 1.65, 780, 300)), pre=[("bigheli", 960, 330, 1.3)], a=[(CB, 780, "think", "determined", 1, 0.5, None, 390)], fx=[T("HOLD ON", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("My fingers are numb. Kane is counting. Three. Two. Two hundred zombies below. And Tommy is screaming my name.", SK(cam=(1.3, 1.45, 960, 520)), pre=[("eyesdark", 80, 34, 650, 1250)], post=[("skid", 960, 280, 900), ("syringe", 1150, 120)], a=[(N, 960, "arms_up", "scared", 1, 0.95, None, 560)], shake=4, fx=[T("3… 2…", 1450, 300, 150, 0.1, "#e03131")]),
 S("So what do I do? Let go and drop into the zombie town? Climb in and fight Kane for the needle? Or trust Caleb and his crazy plan? Tell me in the comments.", card="question22"),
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
