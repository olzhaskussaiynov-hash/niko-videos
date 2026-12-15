# Day 20 — THE TUNNEL. Dopamine loops ("с крючками"):
# LOOP 1 (ridge → gate): stakes — Tommy's flashlight is less than an hour from the gate / question — can Niko catch him? / twist — Niko gets within 50 yards, Tommy is taken, he secretly points DOWN (= the tunnel); Kane on the loudspeaker moves the machine start to NOON (6 hours) / hook — searchlight sweeps toward Niko.
# LOOP 2 (snowbank + logging truck): stakes — searchlight, then a GenVita checkpoint with everyone hidden under logs / question — will the guard find them? / twist — Biscuit's tail sticks out, Ruth says she brought firewood for the camp, the guard is called away: "the doctor wants everyone in the turbine hall" / hook — the spillway below the dam is roaring open.
# LOOP 3 (spillway door G-1): stakes — the steel door is behind freezing spray, lock frozen / question — how do we get in? / twist — Ruth's husband's brass key + hot tea from her thermos thaws the lock; Ruth stays outside with the truck / hook — inside the dark gallery, footsteps that are not ours.
# LOOP 4 (gallery): stakes — 5 hours, a stranger in the dark / question — who is it? / twist — it's Caleb, Ruth's son, who escaped a week ago and lives in the galleries; Kane will infect the 300 to test the doses made from Tommy's blood; there's an old elevator shaft he knows / hook — a valve opens: Kane is flooding the lower gallery — she knows we're inside.
# LOOP 5 (stairs → grate): stakes — water rising behind us, 300 steps / question — will we reach the top? / twist — through the grate: Tommy strapped in a chair, Vetrova at the machine, Kane looks straight up: "Hello, Niko. Come up." / question for comments.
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
DV = mk("damview", 0.35)
GY = mk("gateyard", 0.35)
LR = mk("logroad", 0.2)
SW = mk("spillway", 0.25, [("spray",)])
GA = mk("gallery", 0.45)
SS = mk("stairshaft", 0.4)
MR = mk("machroom", 0.4)
CI = mk("cabin_in", 0.35)

N, M, TM, J = "niko", "mira", "tema", "palych"
DN, CK, HY, GR = "soldier", "cook", "doctor", "igor"
RU, GV, KN, CB, VT = "ruth", "gv", "kane", "caleb", "vetrova"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def C(s):
    return ("clock20", "STATION ZERO: " + s)
def MC(s):
    return ("clock20", "MACHINE STARTS: " + s)

MUSIC = [(None, "Night Attack"), ("Then the floodlight", "Horror Suspense"), ("The spillway", "Dark Hallway"),
         ("Something moves", "Hidden Truth"), ("Then the floor", "Horror Suspense"), ("Through the grate", "Horror Mytery")]

LINES = [
 # ================= LOOP 1 — the chase
 S("Tommy's flashlight is a tiny dot on the road to the gate. He'll be there in less than an hour. And I'm standing on a hill, barefoot, in the snow.", DV(cam=(1.3, 1.5, 760, 880)), post=[("tinylight",)], fx=[C("13:54"), T("LESS THAN 1 HOUR", 1350, 300, 90, 0.2, "#e03131")]),
 S("Day twenty.", card="title20"),
 S("I don't think. I run back, grab my boots, and scream: Tommy is gone! Mira jumps up. Jackson grabs his rifle. Biscuit is already at the door.", CI(cam=(1.0, 1.08)), a=[(N, 600, "run", "scared", 1), (M, 900, "freeze", "shock", -1), (J, 1150, "stand", "angry", -1)], post=[DOG(1450, run=True)], fx=[C("13:53"), T("TOMMY'S GONE!", 1450, 300, 110, 0.1, "#e03131")]),
 S("Jackson says: you're faster than me. Go. We'll bring the truck. I'm already sliding down the hill on my back like a sled.", DV(cam=(1.0, 1.08)), a=[(N, (200, 700), "lie", "scared", 1, 1.0, None, 1000)], fx=[C("13:50"), T("WHOOSH", 1450, 300, 130, 0.2, "#74c0fc")]),
 S("Snow in my collar. Snow in my eyes. The light on the road gets closer. Half a mile. A quarter.", DV(cam=(1.4, 1.6, 760, 900)), post=[("tinylight",)], shake=3, fx=[C("13:45"), T("1/4 MILE", 1450, 300, 120, 0.2)]),
 S("I hit the road and sprint. My lungs burn like I swallowed fire. Tommy! Tommy, stop!", GY(cam=(1.0, 1.08)), a=[(N, (200, 600), "run", "scared", 1), (TM, 960, "walk", "determined", 1, 0.7)], fx=[C("13:40"), T("TOMMY, STOP!", 1450, 300, 110, 0.1, "#ffe066")]),
 S("He hears me. He turns around. For one second, I think he's coming back.", GY(cam=(1.6, 1.8, 960, 700)), a=[(TM, 960, "stand", "sad", -1, 0.7)], fx=[C("13:40"), T("50 YARDS", 1450, 300, 120, 0.3)]),
 S("Then the floodlights explode on. The whole road turns white. The gate starts to rise. And four soldiers in white step out.", GY(cam=(1.0, 1.08)), a=[(GV, 820, "point", "angry", 1, 0.7), (GV, 1100, "point", "angry", -1, 0.7), (TM, 960, "freeze", "scared", 1, 0.7)], post=[("searchlight", 960, 200)], shake=3, fx=[C("13:39"), T("FLOODLIGHTS", 1450, 300, 110, 0.1, "#ffffff")]),
 S("They grab Tommy by the arms. He doesn't fight. He just looks at me… and points down at the ground. Twice.", GY(cam=(1.6, 1.8, 960, 700)), a=[(TM, 960, "point", "determined", -1, 0.8), (GV, 840, "reach", "angry", 1, 0.8)], fx=[C("13:39"), T("DOWN?", 1450, 300, 140, 0.2, "#ffe066")]),
 S("Down. The tunnel. He's telling me: don't follow me through the gate. Use the tunnel.", GY(cam=(1.3, 1.4, 960, 600)), a=[(N, 400, "stand", "shock", 1)], fx=[C("13:39"), T("THE TUNNEL", 1450, 300, 120, 0.3, "#c6ff3d")]),
 S("The gate slams shut. Boom. And a loudspeaker crackles. Kane's voice rolls over the valley like thunder.", GY(cam=(1.0, 1.08)), post=[("gateclose",), ("speaker", 960, 330)], shake=6, fx=[C("13:38"), T("BOOM", 1450, 300, 150, 0.1)]),
 S("She says: the boy came early. How sweet. So I'll start early too. The machine starts at noon.", GY(cam=(1.4, 1.5, 960, 450)), post=[("speaker", 960, 330)], fx=[MC("06:00"), T("NOON", 1450, 300, 150, 0.1, "#e03131")]),
 S("Noon. Six hours. Not fourteen. And the army trucks are still twenty hours away.", GY(cam=(1.2, 1.3, 500, 700)), a=[(N, 500, "breathe", "sad", 1)], fx=[MC("06:00"), T("6 HOURS", 1450, 300, 130, 0.2, "#ff6b6b")]),
 S("Mira catches up, out of breath. Jackson and the others are behind her. I tell them everything. Jackson punches the snow. Mira just says: then we go in. Now.", GY(cam=(1.0, 1.08)), a=[(M, 700, "breathe", "angry", 1), (J, 950, "crouch", "angry", -1), (N, 500, "stand", "sad", 1)], fx=[MC("05:59"), T("WE GO IN", 1450, 300, 120, 0.2, "#c6ff3d")]),
 # ================= LOOP 2 — snowbank + truck
 S("Then the floodlight starts to swing. Left. Right. Across the snow. Straight toward me.", GY(cam=(1.0, 1.08)), post=[("searchlight", 960, 200)], a=[(N, 400, "scared", "scared", 1)], fx=[MC("05:59"), T("RUN OR HIDE?", 1450, 300, 110, 0.2)]),
 S("I can't outrun light. So I dive into the snowbank by the road and dig in, like a dog. Head first.", GY(cam=(1.4, 1.5, 400, 800)), a=[(N, 400, "crouch", "scared", 1)], post=[("snowblast",)], fx=[MC("05:59"), T("DIG!", 1450, 300, 140, 0.1)]),
 S("Here's why that works. Fresh snow is ninety to ninety-five percent air. All that trapped air is a blanket. It blocks the wind and keeps body heat in.", card="snowfact"),
 S("That's why animals sleep under snow all winter. And why a person in a snowbank looks like… a snowbank.", card="snowfact"),
 S("The light slides over me. Stops. My heart is a drum. Then the light moves on.", GY(cam=(1.6, 1.8, 400, 820)), post=[("searchlight", 960, 200)], fx=[MC("05:58"), T("THUMP THUMP", 1450, 300, 110, 0.2, "#e03131")]),
 S("Twenty minutes later, an engine. Ruth's old red logging truck comes around the bend, loaded with logs. She stops right next to my snowbank.", LR(cam=(1.0, 1.08)), post=[("logtruck", (2300, 1100), 900, 1.0, -1)], fx=[MC("05:35"), T("THE TRUCK", 600, 300, 120, 0.3, "#c92a2a")]),
 S("The logs are fake. Well, half fake. Ruth hollowed out a hiding space under them last night. Everyone is inside. I squeeze in next to Mira and Biscuit.", LR(cam=(1.4, 1.5, 1000, 700)), post=[("logtruck", 1100, 900, 1.0, -1)], a=[(N, 700, "crouch", "worried", 1)], fx=[MC("05:34"), T("SQUEEZE IN", 1450, 300, 110, 0.2)]),
 S("The plan: Ruth drives past the GenVita checkpoint to the river below the dam. Firewood delivery. She's done it before. They know her truck.", LR(cam=(1.0, 1.08)), post=[("logtruck", (1100, 500), 900, 1.0, -1)], fx=[MC("05:30"), T("FIREWOOD", 1450, 300, 120, 0.3)]),
 S("The checkpoint. A soldier in white raises his hand. Stop. He walks around the truck. Slowly.", LR(cam=(1.2, 1.3, 1300, 750)), post=[("logtruck", 900, 900, 1.0, -1)], a=[(GV, 1450, "stand", "angry", -1)], fx=[MC("05:20"), T("STOP.", 1450, 300, 140, 0.1, "#e03131")]),
 S("Through a crack between the logs I see his boots. One step. Two. He stops right at our hiding hole.", LR(cam=(1.8, 2.0, 700, 850)), a=[(GV, 700, "stand", "angry", 1)], fx=[MC("05:20"), T("DON'T BREATHE", 1450, 300, 110, 0.2)]),
 S("And then I see it. Biscuit's tail. Sticking out between two logs. Wagging. Wag. Wag. Wag.", LR(cam=(1.8, 2.0, 900, 800)), post=[DOG(900, "happy", s=0.6, y=860)], fx=[MC("05:19"), T("WAG WAG WAG", 1450, 300, 120, 0.1, "#ffe066")]),
 S("Mira grabs the tail and pulls it in. The soldier frowns. He leans closer to the logs…", LR(cam=(1.6, 1.8, 800, 800)), a=[(GV, 760, "reach", "angry", 1)], shake=2, fx=[MC("05:19"), T("...", 1450, 300, 150, 0.4)]),
 S("And his radio squawks: all units to the turbine hall. The doctor wants everyone for the test. Now.", LR(cam=(1.2, 1.3, 1300, 700)), a=[(GV, 1300, "phone", "neutral", -1)], fx=[MC("05:18"), T("ALL UNITS", 1450, 300, 120, 0.2)]),
 S("He waves us through without looking back. Ruth drives on, whistling. I didn't know grandmas could whistle that badly.", LR(cam=(1.0, 1.08)), post=[("logtruck", (900, -400), 900, 1.0, -1)], fx=[MC("05:17"), T("WE'RE IN", 1450, 300, 130, 0.2, "#c6ff3d")]),
 # ================= LOOP 3 — spillway door
 S("The spillway. A huge white wall of water pours down the side of the dam with a roar so loud I can feel it in my teeth.", SW(cam=(1.0, 1.08)), shake=2, fx=[MC("05:00"), T("ROAAAR", 1450, 300, 130, 0.2, "#ffffff")]),
 S("A spillway is a dam's safety valve. When the lake gets too high, extra water goes down the spillway instead of over the top.", card="spillfact"),
 S("Because water pouring over the top is how dams die. Overtopping causes about one in three dam failures in the United States.", card="spillfact"),
 S("Right next to the roaring water, there's a small rusty steel door. Painted on it: G-1. Gallery number one. Our way in.", SW(cam=(1.4, 1.5, 620, 560)), fx=[MC("04:55"), T("G-1", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("We run through the freezing spray. In ten seconds, our jackets are covered in ice. Hayes's eyebrows are white.", SW(cam=(1.0, 1.08)), a=[(N, 500, "run", "scared", 1), (HY, 800, "run", "worried", 1), (M, 300, "run", "scared", 1)], fx=[MC("04:54"), T("ICE!", 1450, 300, 140, 0.1, "#74c0fc")]),
 S("Ruth gives me something small and heavy. A brass key, from the blueprint tube. She says: my husband's. Forty years old. Let's hope the lock is too.", SW(cam=(1.6, 1.8, 700, 600)), post=[("key", 1250, 520)], a=[(RU, 700, "reach", "determined", 1)], fx=[MC("04:53")]),
 S("The key goes in. But it won't turn. The lock is frozen solid.", SW(cam=(1.8, 2.0, 690, 570)), a=[(N, 640, "reach", "angry", 1)], fx=[MC("04:52"), T("FROZEN", 1450, 300, 130, 0.2, "#74c0fc")]),
 S("Ruth pulls out her thermos and pours hot tea straight onto the lock. Steam. A crack. The key turns. Click.", SW(cam=(1.8, 2.0, 690, 570)), post=[("steamcup", 690, 570)], fx=[MC("04:51"), T("CLICK", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Ruth says: I stay with the truck. Bring me my son. Then she hugs Biscuit. Not me. Biscuit.", SW(cam=(1.4, 1.5, 700, 650)), a=[(RU, 700, "hug", "sad", 1)], post=[DOG(880, "happy", s=0.6)], fx=[MC("04:50"), T("BRING HIM BACK", 1450, 300, 100, 0.3)]),
 S("The door opens into darkness. A long concrete tunnel. Wet walls. Old lamps that flicker. And the sound of dripping water. Drip. Drip. Drip.", GA(cam=(1.0, 1.1)), fx=[MC("04:48"), T("DRIP... DRIP...", 1450, 300, 100, 0.3, "#74c0fc")]),
 S("Wait. Why is a dam leaking on the inside?", GA(cam=(1.3, 1.4, 960, 600)), a=[(N, 960, "think", "worried", 1)], fx=[MC("04:48"), T("LEAKING?", 1450, 300, 120, 0.2)]),
 S("Because all dams leak a little, on purpose. Water slowly seeps through concrete and rock. If it gets trapped, it pushes up on the dam from below.", card="drainfact"),
 S("So engineers drill drains and build tunnels like this one to catch the water and carry it away. Less water pushing means a safer dam.", card="drainfact"),
 S("We walk in a line. Daniels first, then me, Mira with the blueprint, Jackson last. Our flashlights shake.", GA(cam=(1.0, 1.08)), a=[(DN, 600, "walk", "determined", 1, 0.9), (N, 820, "walk", "worried", 1, 0.9), (M, 1040, "walk", "worried", 1, 0.9), (J, 1260, "walk", "angry", 1, 0.9)], post=[("beam", 600, 520, -0.3, 0.2)], fx=[MC("04:40")]),
 S("Something moves in the dark ahead. Footsteps. Not ours. Coming closer.", GA(cam=(1.6, 1.8, 960, 470)), post=[("eyes", 960, 470)], shake=2, fx=[MC("04:39"), T("FOOTSTEPS", 1450, 300, 120, 0.1, "#e03131")]),
 # ================= LOOP 4 — Caleb
 S("Jackson raises his rifle. Daniels raises his flashlight. And a voice in the dark says: please don't shoot. I'm not one of them.", GA(cam=(1.2, 1.3, 960, 600)), a=[(J, 600, "point", "angry", 1), (CB, 1200, "arms_up", "scared", -1, 0.8)], fx=[MC("04:38"), T("DON'T SHOOT!", 1450, 300, 110, 0.1)]),
 S("A skinny guy with a big beard steps into the light. Gray hoodie. Eyes like he hasn't slept in a week.", GA(cam=(1.6, 1.8, 1100, 600)), a=[(CB, 1100, "stand", "scared", -1)], fx=[MC("04:37"), T("WHO?", 1450, 300, 140, 0.2)]),
 S("He says: my name is Caleb. I escaped from the camp a week ago. I've been living down here ever since.", GA(cam=(1.4, 1.5, 1100, 600)), a=[(CB, 1100, "stand", "sad", -1)], fx=[MC("04:36"), T("CALEB!", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Caleb. Ruth's son. He's alive. I tell him his mom is outside, in the truck. He sits down on the wet floor and cries.", GA(cam=(1.4, 1.5, 1000, 700)), a=[(CB, 1000, "sit", "sad", 1), (N, 750, "stand", "happy", 1)], fx=[MC("04:35"), T("ALIVE", 1450, 300, 140, 0.3, "#c6ff3d")]),
 S("Then he tells us what he saw. Kane doesn't want to free the three hundred. She wants to test on them.", GA(cam=(1.6, 1.8, 1000, 600)), a=[(CB, 1000, "sit", "angry", 1)], fx=[MC("04:34"), T("TEST ON THEM", 1450, 300, 100, 0.2, "#e03131")]),
 S("She'll make a thousand doses from Tommy's blood. Then infect the prisoners, one cage at a time, to see if the doses work. And whatever works… she sells.", MR(cam=(1.0, 1.08)), fx=[MC("04:33"), T("1,000 DOSES", 1450, 300, 110, 0.2, "#ffd43b")]),
 S("Mira goes pale. Professor Vetrova? Caleb nods. Alive. They make her run the machine.", GA(cam=(1.4, 1.5, 700, 600)), a=[(M, 700, "freeze", "shock", 1)], fx=[MC("04:32"), T("VETROVA", 1450, 300, 120, 0.2)]),
 S("Caleb points up. There's an old elevator shaft at the end of this gallery. Three hundred steps. It comes out under a grate, right below the machine room.", GA(cam=(1.0, 1.08)), a=[(CB, 1000, "point", "determined", 1)], fx=[MC("04:30"), T("300 STEPS", 1450, 300, 120, 0.3)]),
 S("Then the floor starts to shake. A deep metal groan somewhere above. And a sound like a giant bathtub filling up.", GA(cam=(1.2, 1.3, 960, 600)), shake=6, fx=[MC("04:29"), T("GROOOAN", 1450, 300, 120, 0.1)]),
 S("Caleb goes white. That's the gallery valve. Somebody just opened it.", GA(cam=(1.6, 1.8, 1000, 600)), a=[(CB, 1000, "scared", "shock", 1)], fx=[MC("04:29"), T("THE VALVE", 1450, 300, 120, 0.2, "#e03131")]),
 S("Water bursts out of the tunnel behind us. Black, freezing, fast. Kane knows we're inside. She's flooding the gallery.", GA(cam=(1.0, 1.08)), post=[("waterrise", 1080, 800)], shake=5, fx=[MC("04:28"), T("FLOOD!", 1450, 300, 150, 0.1, "#1c7ed6")]),
 # ================= LOOP 5 — stairs and the grate
 S("Run! We splash to the end of the gallery. The water is at my ankles. Then my knees.", GA(cam=(1.0, 1.08)), post=[("waterrise", 900, 760)], a=[(N, (400, 1300), "run", "scared", 1, 0.9), (M, (300, 1200), "run", "scared", 1, 0.9)], fx=[MC("04:27"), T("RUN!", 1450, 300, 140, 0.1)]),
 S("The shaft. A rusty staircase going up into darkness. Daniels pushes Caleb first, then Mira, then me with Biscuit under my arm.", SS(cam=(1.0, 1.08)), a=[(N, 900, "carry", "scared", 1)], post=[DOG(960, "sad", s=0.5, y=820)], fx=[MC("04:26"), T("UP!", 1450, 300, 140, 0.1)]),
 S("Fifty steps. A hundred. The water climbs after us like it's alive. Every time I look down, it's closer.", SS(cam=(1.2, 1.3, 960, 700)), post=[("waterrise", 1080, 700)], fx=[MC("04:24"), T("100 STEPS", 1450, 300, 120, 0.2)]),
 S("Two hundred steps. My legs are jelly. Biscuit licks my ear like: you can do it, human.", SS(cam=(1.4, 1.5, 960, 500)), a=[(N, 960, "carry", "worried", 1)], post=[("waterrise", 1080, 600)], fx=[MC("04:22"), T("200", 1450, 300, 140, 0.2)]),
 S("Jackson is last. The water touches his boots. He yells: don't wait for me! Nobody listens. Daniels grabs his collar and pulls him up three steps at a time.", SS(cam=(1.2, 1.3, 960, 800)), a=[(J, 900, "reach", "scared", 1), (DN, 1100, "reach", "determined", -1)], post=[("waterrise", 1000, 900)], fx=[MC("04:22"), T("PULL!", 1450, 300, 140, 0.1)]),
 S("Two hundred ninety. Ninety-nine. Three hundred. A metal grate over our heads. Warm yellow light coming through it.", SS(cam=(1.8, 2.0, 960, 80)), fx=[MC("04:21"), T("300!", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Through the grate I see the machine room. A machine as big as a house, with three glass tanks.", MR(cam=(1.0, 1.08)), post=[("grate",)], fx=[MC("04:20"), T("THE MACHINE", 1450, 300, 110, 0.3)]),
 S("On both sides, cages. People inside. Hundreds of hands holding the bars.", MR(cam=(1.4, 1.5, 300, 600)), post=[("grate",)], fx=[MC("04:20"), T("300 PEOPLE", 1450, 300, 120, 0.3, "#e03131")]),
 S("And in the middle, Tommy. Strapped into a black chair. A needle in his arm. A tube full of red going straight into the machine.", MR(cam=(1.6, 1.8, 960, 660)), pre=[("chair", 960, 760)], post=[("grate",)], a=[(TM, 960, "sit", "scared", 1, 0.8, None, 760)], fx=[MC("04:19"), T("TOMMY", 1450, 300, 140, 0.2, "#ffe066")]),
 S("Professor Vetrova stands at the control panel. Her hands are shaking. And next to her, in a white coat, Doctor Kane.", MR(cam=(1.2, 1.3, 960, 600)), a=[(VT, 760, "stand", "sad", 1), (KN, 1180, "stand", "angry", -1)], post=[("grate",)], fx=[MC("04:19"), T("KANE", 1450, 300, 140, 0.2, "#e03131")]),
 S("Vetrova bends down and whispers something to Tommy. He nods. Just a tiny nod. Like he knows something we don't.", MR(cam=(1.6, 1.8, 860, 650)), a=[(VT, 800, "crouch", "worried", 1), (TM, 960, "sit", "determined", 1, 0.8, None, 760)], pre=[("chair", 960, 760)], post=[("grate",)], fx=[MC("04:18"), T("A SECRET?", 1450, 300, 120, 0.2)]),
 S("I don't breathe. I don't move. And Kane slowly lifts her head… and looks straight up. At the grate. At me.", MR(cam=(1.8, 2.0, 1180, 560)), a=[(KN, 1180, "point", "angry", -1)], post=[("grate",)], shake=2, fx=[MC("04:18"), T("SHE SEES ME", 1450, 300, 110, 0.1)]),
 S("She smiles and says: hello, Niko. I was wondering when you'd come up. Come in. You're just in time.", MR(cam=(1.4, 1.5, 1180, 560)), a=[(KN, 1180, "wave", "happy", -1)], post=[("grate",)], fx=[MC("04:18"), T("COME IN", 1450, 300, 130, 0.2)]),
 S("Below us, the water is still rising. Above us, Kane and her soldiers. And Caleb whispers: there's one more way. An old maintenance shaft. But it's tiny, and I don't know where it ends.", SS(cam=(1.1, 1.2, 960, 560)), post=[("waterrise", 1080, 980)], a=[(CB, 960, "stand", "scared", 1)], fx=[MC("04:17"), T("ONE MORE WAY", 1450, 300, 110, 0.3)]),
 S("So what do we do? Go up and face Kane? Crawl into Caleb's tiny shaft? Or dive back into the flooding tunnel? Tell me in the comments.", card="question20"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
