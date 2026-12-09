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
WO = mk("wallout", 0.3, [("snow", 0.4)])
TY = mk("trashyard", 0.3, [("snow", 0.4)])
TI = mk("truckin", 0.45)
MP = mk("motorpool", 0.3)
MS = mk("mess", 0.25)
FZ = mk("freezer", 0.3, [("snow", 0.2)])
TE = mk("tent", 0.3)
RT = mk("radiotower", 0.3, [("snow", 0.5)])
TT = mk("towertop", 0.3, [("snow", 0.5)])
HP = mk("helipad", 0.3, [("snow", 0.4)])

N, M, TM, V, J = "niko", "mira", "tema", "vetrova", "palych"
B, DN, CK, HY = "guard", "soldier", "cook", "doctor"
Z, ZW, ZG, ZD = "zombie", "zwoman", "zguard", "zigor"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def HORDE(xs, walk=True, f=-1, y=None):
    ks = [Z, ZW, ZG, ZD]
    return [(ks[i % 4], x, "zwalk" if walk else "zstand", "neutral", f, 1.0, None, y) for i, x in enumerate(xs)]

MUSIC = [(None, "Night Attack"), ("The garbage truck", "Dark Hallway"), ("The truck stops.", "Horror Suspense"),
         ("The motor pool", "Hidden Truth"), ("Boots in the hall.", "Night Attack"), ("The radio tower", "Horror Mytery"),
         ("The helipad", "Night Attack")]

LINES = [
 # ================= STRAIGHT INTO THE PROBLEM
 S("Nine minutes. Brooks wants the dog. And Mira just screamed that he's lying.", WO(cam=(1.6, 1.8, 760, 560)), post=[("radio", 760, 560)], a=[(N, 560, "stand", "scared", 1)], shake=3, fx=[T("9:00", 1250, 330, 150, 0.2, "#e03131")]),
 S("Tommy holds the dog so tight she squeaks. He says: if Brooks gets her, he gets the password. Then he doesn't need any of us.", WO(cam=(1.4, 1.5, 600, 660)), post=[DOG(560, "scared", s=0.6)], a=[(TM, 450, "hug", "sad", 1)], fx=[T("SQUEAK", 1000, 330, 110, 0.2, "#ffffff")]),
 S("Eight minutes.", card="title14"),
 S("Jackson grabs my arm. He says: we don't go through the main gate. We go through the garbage.", WO(cam=(1.4, 1.5, 900, 640)), a=[(J, 900, "point", "determined", -1), (N, 700, "stand", "shock", 1)], fx=[T("THE WHAT?", 1300, 300, 120, 0.3)]),
 S("Every morning at eight, a garbage truck leaves the base, dumps the trash in the woods, and comes right back in.", WO(cam=(1.0, 1.08)), post=[("truckmove", 2300, 1500, F, 0.7, -1)], fx=[T("8:00 AM", 600, 300, 130, 0.3)]),
 S("I press the radio button. I tell Brooks: we're coming. Give us ten minutes.", WO(cam=(1.8, 2.0, 760, 560)), post=[("radio", 760, 560)], a=[(N, 560, "stand", "determined", 1)], fx=[T("*click*", 1150, 330, 110, 0.2, "#ffffff")]),
 S("Brooks laughs. He says: you have seven.", WO(cam=(2.0, 2.2, 760, 560)), post=[("radio", 760, 560)], shake=3, fx=[T("7:00", 1150, 330, 150, 0.2, "#e03131")]),
 S("So we run. Along the wall, in the snow, bent over so the soldiers on top can't see us.", WO(cam=(1.0, 1.08)), post=[DOG(400, "happy", run=True, s=0.6)], a=[(N, (100, 600), "run", "scared", 1), (TM, (-50, 450), "run", "scared", 1), (J, (-200, 300), "run", "determined", 1)], fx=[T("RUN", 1300, 300, 140, 0.2)]),
 # ================= THE TRASH YARD
 S("The garbage truck is already there. Behind the base. Backing up to a giant pile of trash bags.", TY(cam=(1.0, 1.08)), post=[("truck", 1500, F, 0.8, -1)], fx=[T("BEEP BEEP BEEP", 800, 280, 100, 0.2, "#ffe066")]),
 S("And the pile is moving. Two zombies are digging in the bags. Looking for breakfast.", TY(cam=(1.4, 1.5, 1150, 700)), a=[(ZW, 1050, "crouch", "neutral", 1, 0.9, None, 760), (Z, 1250, "zstand", "neutral", -1, 0.9, None, 740)], fx=[T("MUNCH", 700, 300, 120, 0.2, "#8ce99a")]),
 S("The driver doesn't see them. He climbs out of the cab and walks to the back with a cigarette.", TY(cam=(1.2, 1.3, 1500, 700)), post=[("truck", 1500, F, 0.8, -1)], a=[(DN, 1300, "walk", "sleepy", -1)], fx=[T("yawn...", 1650, 300, 100, 0.3, "#ffffff")]),
 S("It's Private Daniels. The kid from the checkpoint. The one who let us in on day eleven.", TY(cam=(1.8, 2.0, 1300, 640)), a=[(DN, 1300, "stand", "sleepy", -1)], fx=[T("DANIELS!", 900, 300, 130, 0.3, "#2b8a3e")]),
 S("One zombie stands up behind him. Daniels doesn't hear it. His headphones are in.", TY(cam=(1.4, 1.5, 1250, 640)), a=[(DN, 1350, "stand", "neutral", -1), (Z, 1150, "reach", "neutral", 1)], shake=3, fx=[T("BEHIND YOU!", 1350, 300, 100, 0.3, "#e03131")]),
 S("I can't yell. The wall soldiers would hear. So I point at the zombie, and look at the dog.", TY(cam=(1.6, 1.8, 600, 700)), post=[DOG(520, "happy", s=0.6)], a=[(N, 650, "point", "determined", 1)], fx=[T("GO!", 900, 330, 150, 0.2)]),
 S("She goes. Like a rocket. Straight where my finger points.", TY(cam=(1.0, 1.08)), post=[DOG(1000, "bark", run=True, s=0.6)], shake=4, fx=[T("ZOOM", 1300, 300, 140, 0.1, "#ffe066")]),
 S("That's not luck. Dogs really understand human pointing. In one study, puppies just six weeks old followed a pointing finger to find hidden food.", card="pointfact"),
 S("Wolves, their closest relatives, are much worse at it. Thousands of years living with people taught dogs to read our hands.", card="pointfact"),
 S("She bites the zombie's coat and pulls. It falls face first into the trash. Daniels finally turns around.", TY(cam=(1.4, 1.5, 1200, 720)), post=[DOG(1100, "bark", s=0.6)], a=[(Z, 1250, "lie", "neutral", 1, 1.0, None, 820), (DN, 1450, "scared", "shock", -1)], shake=8, fx=[T("SPLAT!", 900, 300, 140, 0.1, "#ffffff")]),
 S("He sees the zombie. He sees the dog. Then he sees me, and his hand goes to his rifle.", TY(cam=(1.8, 2.0, 1450, 600)), a=[(DN, 1450, "point", "shock", -1)], fx=[T("FREEZE!", 1000, 300, 130, 0.3, "#e03131")]),
 S("I put my hands up. I tell him: Brooks has Mira. He's working with GenVita. He wants to sell the cure.", TY(cam=(1.4, 1.5, 900, 640)), a=[(N, 800, "arms_up", "scared", 1), (DN, 1200, "point", "neutral", -1)], fx=[T("THE TRUTH", 1400, 300, 110, 0.4)]),
 S("Daniels is quiet for a long second. Then he lowers the rifle.", TY(cam=(1.8, 2.0, 1200, 600)), a=[(DN, 1200, "stand", "worried", -1)], fx=[T("...", 900, 300, 160, 0.4)]),
 S("He says: I knew it. Last night I saw a GenVita helicopter land. Brooks told us it was the army. The army doesn't paint its choppers white.", TY(cam=(1.6, 1.8, 1200, 620)), a=[(DN, 1200, "think", "angry", -1)], fx=[T("WHITE CHOPPER", 800, 300, 100, 0.4, "#e03131")]),
 S("He opens the back of the truck. In. Under the bags. And don't let the dog bark.", TY(cam=(1.2, 1.3, 1500, 700)), post=[("truck", 1500, F, 0.8, -1)], a=[(DN, 1250, "point", "determined", 1)], fx=[T("GET IN", 800, 300, 130, 0.3, "#2b8a3e")]),
 # ================= IN THE TRUCK
 S("The garbage truck smells like a hundred old sandwiches. Tommy gags. The dog is having the best day of her life.", TI(cam=(1.0, 1.08)), post=[DOG(1000, "happy", s=0.6, y=820), ("bags", 1020)], a=[(TM, 700, "crouch", "worried", 1, 1.0, None, 820), (N, 1300, "crouch", "worried", -1, 1.0, None, 820)], fx=[T("EWWW", 1500, 300, 140, 0.3, "#8ce99a")]),
 S("Jackson pulls a bag over his head like a hat. Four minutes.", TI(cam=(1.4, 1.5, 1600, 700)), post=[("bags", 1020)], a=[(J, 1600, "crouch", "neutral", -1, 1.0, None, 820)], fx=[T("4:00", 1000, 300, 150, 0.3, "#e03131")]),
 S("The truck stops. Voices outside. The service gate.", TI(cam=(1.2, 1.3, 1500, 500)), post=[("bags", 1020)], shake=3, fx=[T("STOP.", 900, 300, 140, 0.2, "#ffffff")]),
 S("A guard says: open it up. Colonel's orders. We check everything today.", TI(cam=(1.6, 1.8, 1500, 400)), post=[("bags", 1020)], fx=[T("OPEN IT", 900, 300, 130, 0.3, "#e03131")]),
 S("The back door creaks. Light pours in. A flashlight beam slides over the bags. Over my shoe.", TI(cam=(1.2, 1.3, 1200, 700)), post=[("beam", 1550, 100, 2.4, 1.8), ("bags", 1020)], fx=[T("CREAK", 700, 300, 120, 0.2, "#ffffff")]),
 S("The dog's nose twitches. She's going to sneeze. Tommy closes her mouth with both hands.", TI(cam=(2.0, 2.2, 1000, 760)), post=[DOG(1000, "scared", s=0.6, y=820), ("bags", 1060)], a=[(TM, 820, "reach", "scared", 1, 1.0, None, 820)], fx=[T("DON'T...", 1350, 330, 120, 0.3, "#e03131")]),
 S("The guard pokes the bags with his rifle. Once. Twice. The third time, he hits my knee.", TI(cam=(1.6, 1.8, 1300, 760)), post=[("bags", 1020)], shake=6, fx=[T("POKE!", 900, 300, 130, 0.1, "#ffffff")]),
 S("I don't move. I don't breathe. I am a bag of trash.", TI(cam=(2.2, 2.4, 1300, 820)), post=[("bags", 1020)], fx=[T("I AM TRASH", 900, 300, 110, 0.4)]),
 S("Daniels says: man, that bag has old fish in it. The guard steps back, slams the door, and waves us through.", TI(cam=(1.0, 1.08)), post=[("bags", 1020)], shake=8, fx=[T("SLAM!", W/2, 300, 150, 0.1, "#ffffff")]),
 S("The dog sneezes. Exactly one second too late to get us caught. Good girl.", TI(cam=(1.8, 2.0, 1000, 760)), post=[DOG(1000, "happy", s=0.6, y=820), ("bags", 1060)], fx=[T("ACHOO!", 1350, 330, 130, 0.2, "#ffe066")]),
 # ================= MOTOR POOL
 S("The motor pool. A big cold garage with army trucks and one jeep. Daniels parks and opens the back.", MP(cam=(1.0, 1.08)), post=[("truck", 500, F, 0.8, 1)], a=[(DN, 950, "point", "determined", -1)], fx=[T("NO HEAT", 1300, 400, 100, 0.4, "#a5d8ff")]),
 S("We fall out of the truck covered in noodles and coffee grounds.", MP(cam=(1.2, 1.3, 800, 700)), post=[DOG(950, "happy", s=0.6)], a=[(N, 700, "lie", "shock", 1, 1.0, None, F), (TM, 850, "sit", "worried", 1)], fx=[T("NOODLES", 1300, 300, 120, 0.3, "#ffe066")]),
 S("Daniels says: Mira is locked in the helicopter. The professor is in your old tent. Brooks has ten men at the main gate, waiting for you.", MP(cam=(1.4, 1.5, 1000, 640)), a=[(DN, 1000, "think", "worried", -1)], fx=[T("10 MEN", 1400, 300, 120, 0.3, "#e03131")]),
 S("Jackson says: then we take the jeep, grab the professor, and drive to the helicopter before they notice.", MP(cam=(1.4, 1.5, 1300, 640)), a=[(J, 1100, "point", "determined", 1)], fx=[T("THE JEEP", 800, 300, 120, 0.3)]),
 S("Jackson turns the key. Click. Click. Nothing.", MP(cam=(1.8, 2.0, 1420, 600)), post=[("battery", 600, 400, 0.4)], fx=[T("click... click...", 1300, 300, 100, 0.2, "#ffffff")]),
 S("The battery is dead. Frozen. The garage is not heated, and it's way below zero.", MP(cam=(1.2, 1.3, 900, 500)), post=[("battery", 600, 400, 0.4)], fx=[T("DEAD", 1300, 300, 140, 0.3, "#e03131")]),
 S("This is real. At thirty-two degrees Fahrenheit, zero Celsius, a car battery loses about thirty-five percent of its strength.", card="batteryfact"),
 S("At zero Fahrenheit, about sixty percent. And a cold engine needs even more power to start. So in winter, cars just die.", card="batteryfact"),
 S("No jeep. Three minutes. We have to go on foot, across the whole base.", MP(cam=(1.2, 1.3)), a=[(N, 700, "stand", "worried", 1), (TM, 550, "stand", "scared", 1), (J, 900, "stand", "angry", -1)], fx=[T("3:00", 1300, 300, 150, 0.3, "#e03131")]),
 S("Daniels points at a side door. Through the mess hall. Nobody checks the kitchen.", MP(cam=(1.6, 1.8, 1000, 640)), a=[(DN, 1000, "point", "determined", -1)], fx=[T("KITCHEN", 700, 300, 120, 0.3)]),
 # ================= MESS HALL
 S("The kitchen smells like pancakes. A tall woman in a white apron turns around with a frying pan.", MS(cam=(1.0, 1.08)), a=[(CK, 1000, "stand", "angry", -1), (N, 500, "freeze", "scared", 1)], fx=[T("UH-OH", 1400, 300, 130, 0.3, "#e03131")]),
 S("That's Sergeant Ortiz, the cook. She raises the pan. Tommy raises the dog. Like a shield.", MS(cam=(1.4, 1.5, 800, 640)), post=[DOG(600, "scared", s=0.5, y=640)], a=[(CK, 1000, "arms_up", "angry", -1), (TM, 600, "arms_up", "scared", 1)], fx=[T("SHIELD!", 1350, 300, 120, 0.3)]),
 S("Ortiz looks at the dog. The dog looks at the pancakes. Ortiz lowers the pan.", MS(cam=(1.6, 1.8, 800, 600)), post=[DOG(600, "happy", s=0.5, y=640)], a=[(CK, 1000, "stand", "neutral", -1)], fx=[T("...", 1350, 300, 160, 0.4)]),
 S("She says: you're the kids Brooks is looking for. Then she throws me a pancake. Eat. You look terrible.", MS(cam=(1.4, 1.5, 800, 640)), a=[(CK, 1000, "reach", "happy", -1), (N, 600, "reach", "happy", 1)], fx=[T("PANCAKE!", 1350, 300, 120, 0.3, "#ffe066")]),
 S("Boots in the hall. Brooks's men. Coming to the kitchen.", MS(cam=(1.2, 1.3, 400, 600)), shake=3, fx=[T("STOMP STOMP", 1200, 300, 110, 0.2, "#e03131")]),
 S("Ortiz opens the walk-in freezer and pushes all of us inside. Even the dog. Bang. Dark.", MS(cam=(1.4, 1.5, 1500, 600)), a=[(CK, 1200, "point", "determined", 1)], shake=6, fx=[T("IN THERE!", 900, 300, 130, 0.2)]),
 S("Frozen chickens hang over our heads. My breath turns white. Again. Why is everything in my life frozen?", FZ(cam=(1.0, 1.08)), post=[DOG(950, "scared", s=0.6)], a=[(N, 700, "hug", "sad", 1), (TM, 1200, "hug", "scared", -1), (J, 1450, "stand", "worried", -1)], fx=[T("BRRR!", W/2, 300, 140, 0.3, "#a5d8ff")]),
 S("Through the door, a soldier asks: seen any kids? With a dog?", FZ(cam=(1.6, 1.8, 960, 500)), fx=[T("muffled voices", W/2, 300, 90, 0.3, "#ffffff")]),
 S("Ortiz says: the only thing I've seen is your dirty plates. Out of my kitchen. The boots leave.", FZ(cam=(1.2, 1.3)), post=[DOG(950, "happy", s=0.6)], fx=[T("OUT!", W/2, 300, 150, 0.2, "#ffe066")]),
 S("She opens the door. Our eyebrows have ice on them. Two minutes.", MS(cam=(1.6, 1.8, 1500, 600)), a=[(N, 1350, "stand", "sad", -1), (CK, 1100, "stand", "happy", 1)], fx=[T("2:00", 900, 300, 150, 0.3, "#e03131")]),
 # ================= THE TENT
 S("We crawl under the tent wall into our old quarantine tent. The professor's cot is empty.", TE(cam=(1.0, 1.08)), a=[(N, 700, "crouch", "shock", 1), (TM, 500, "crouch", "scared", 1)], fx=[T("EMPTY", 1300, 300, 140, 0.3, "#e03131")]),
 S("Her blanket is gone. The blanket where Mira hid the hard drive.", TE(cam=(1.6, 1.8, 1100, 760)), fx=[T("THE DRIVE?!", 1300, 300, 120, 0.3, "#e03131")]),
 S("Doctor Hayes is sitting on the floor, holding his head. Brooks hit him with the rifle.", TE(cam=(1.4, 1.5, 1200, 700)), a=[(HY, 1200, "sit", "sad", -1)], fx=[T("DR. HAYES", 800, 300, 110, 0.3)]),
 S("He says: they took the professor and the drive to the helicopter. Brooks knows she's the only one who knows the password.", TE(cam=(1.6, 1.8, 1200, 640)), a=[(HY, 1200, "sit", "worried", -1)], fx=[T("THE PROFESSOR", 800, 300, 100, 0.4, "#e03131")]),
 S("So the dog for Mira was never the real deal. Brooks wants both. The dog and the professor. Mira was right. He's lying.", TE(cam=(1.4, 1.5, 800, 640)), post=[DOG(600, "scared", s=0.6)], a=[(N, 800, "think", "angry", 1)], fx=[T("LIAR", 1300, 300, 150, 0.3, "#e03131")]),
 S("Ten men at the gate. Two at the helicopter. And us: three people, one doctor with a headache, and a dog full of trash.", TE(cam=(1.0, 1.08)), post=[DOG(600, "happy", s=0.6)], a=[(N, 800, "stand", "worried", 1), (TM, 450, "stand", "scared", 1), (J, 1050, "stand", "angry", -1), (HY, 1300, "sit", "sad", -1)], fx=[T("US", 1500, 300, 130, 0.3)]),
 S("Then I look at Carter's radio. And I get an idea.", TE(cam=(1.8, 2.0, 900, 600)), post=[("radio", 1000, 560)], a=[(N, 800, "think", "happy", 1)], fx=[T("IDEA!", 1300, 300, 140, 0.3, "#ffe066")]),
 S("Brooks controls the soldiers with orders. What if every soldier on this base hears the truth at the same time?", TE(cam=(1.6, 1.8, 900, 600)), a=[(N, 800, "point", "determined", 1)], fx=[T("EVERYONE", 1300, 300, 120, 0.3)]),
 # ================= THE RADIO TOWER
 S("The radio tower stands in the middle of the base. Forty meters of ice and rusty metal. The ladder goes straight up.", RT(cam=(1.0, 1.08)), a=[(N, 960, "stand", "scared", 1, 0.8, None, 1000)], fx=[T("40 METERS", 1450, 300, 120, 0.3)]),
 S("Why the tower? Because Carter's radio can't reach the speakers from down here. The buildings are in the way.", RT(cam=(1.2, 1.3, 960, 700)), post=[("radio", 600, 650)], fx=[T("NO SIGNAL", 1400, 300, 110, 0.3, "#e03131")]),
 S("Walkie-talkies need line of sight. Hills, walls and buildings block the signal. That big number on the box, like thirty miles, only works with nothing in the way.", card="radiofact"),
 S("The best trick is simple. Go higher. The higher your radio, the farther it can see, and the farther it can talk.", card="radiofact"),
 S("I start climbing. The rungs are frozen. My fingers stick to them. Jackson and Tommy watch the ground. The dog watches me.", RT(cam=(1.6, 1.8, 960, 600)), a=[(N, 960, "reach", "determined", 1, 0.7, None, 650)], fx=[T("CLIMB", 1400, 300, 130, 0.3)]),
 S("Halfway up, the wind hits. The whole tower sways. I hug the ladder like it's my mom.", RT(cam=(2.0, 2.2, 960, 450)), a=[(N, 960, "hug", "scared", 1, 0.7, None, 500)], shake=10, fx=[T("WOOOSH", 1400, 300, 130, 0.1, "#ffffff")]),
 S("Below me, a soldier runs to the tower. Tommy throws a snowball. It hits him right in the ear.", RT(cam=(1.0, 1.08)), post=[("snowball", 400, 900, 1350, 820)], a=[(B, 1400, "run", "angry", -1, 0.8, None, 1000), (TM, 400, "point", "angry", 1, 0.8, None, 1000)], fx=[T("BONK!", 1600, 700, 120, 0.1, "#ffffff")]),
 S("I reach the top. A little metal platform. And two huge loudspeakers pointing at the whole base.", TT(cam=(1.0, 1.08)), a=[(N, 960, "stand", "determined", 1)], fx=[T("THE TOP", W/2, 260, 130, 0.3)]),
 S("And there's someone up here already. A zombie sentry. Still wearing his helmet. He was guarding this tower when he turned.", TT(cam=(1.4, 1.5, 1300, 640)), a=[(ZG, 1300, "zwalk", "neutral", -1), (N, 800, "freeze", "scared", 1)], shake=4, fx=[T("HELLO?!", 700, 300, 130, 0.3, "#e03131")]),
 S("He lunges. I duck. He hits the railing. The railing bends. One more push and we both fall forty meters.", TT(cam=(1.2, 1.3, 1100, 700)), a=[(ZG, 1200, "reach", "neutral", -1), (N, 900, "crouch", "scared", 1)], shake=10, fx=[T("CRUNCH!", 1500, 300, 130, 0.1, "#ffffff")]),
 S("I swing Carter's radio like a hammer. Bonk. His helmet spins. He stumbles back, over the railing, and he's gone.", TT(cam=(1.4, 1.5, 1100, 640)), a=[(N, 900, "reach", "angry", 1), (ZG, 1350, "freeze", "neutral", -1)], shake=8, fx=[T("BONK!", 1500, 300, 150, 0.1, "#ffe066")]),
 S("I plug the radio into the speaker box. A red light. I press the button. My voice is shaking.", TT(cam=(1.8, 2.0, 400, 600)), post=[("mic", 600, 600)], a=[(N, 800, "reach", "scared", -1)], fx=[T("ON AIR", 1200, 300, 130, 0.3, "#e03131")]),
 S("I say: soldiers of the North Zone. Colonel Brooks works for GenVita. The company that started all of this.", TT(cam=(1.2, 1.3, 600, 500)), post=[("mic", 600, 600)], a=[(N, 800, "point", "determined", -1)], fx=[T("THE TRUTH", 1300, 300, 120, 0.3)]),
 S("He kidnapped a scientist and a sick old woman. He's putting the cure on a white helicopter. To sell it. While your families wait outside the wall.", TT(cam=(1.0, 1.08)), post=[("mic", 600, 600)], a=[(N, 800, "point", "angry", -1)], shake=3, fx=[T("TO SELL IT", 1300, 300, 120, 0.3, "#e03131")]),
 S("My voice booms across the whole base. Every soldier stops. Every head turns to the helipad.", TT(cam=(1.2, 1.3, 1500, 760)), shake=4, fx=[T("BOOOM", 900, 300, 140, 0.2, "#ffffff")]),
 # ================= THE HELIPAD
 S("The helipad. Brooks is already pushing the professor into the helicopter. The hard drive in his other hand.", HP(cam=(1.0, 1.08)), post=[("heli", 1300, 600, 1.0)], a=[(B, 900, "carry", "angry", 1), (V, 1050, "walk", "sad", 1)], fx=[T("BROOKS!", 500, 300, 140, 0.3, "#e03131")]),
 S("Two of his own soldiers step in front of him. Daniels is one of them. Rifles down. Not moving.", HP(cam=(1.4, 1.5, 800, 640)), a=[(DN, 650, "stand", "determined", 1), (DN, 500, "stand", "determined", 1), (B, 900, "point", "angry", -1)], fx=[T("NO, SIR", 1300, 300, 130, 0.3)]),
 S("Brooks pulls a flare and fires it at their feet. Pssshh. Red smoke everywhere.", HP(cam=(1.2, 1.3, 800, 700)), a=[(B, 900, "point", "angry", -1)], shake=8, fx=[("flash", 0.1), T("PSSSHH!", 1300, 300, 140, 0.1, "#e03131")]),
 S("Out of the smoke, Mira jumps from the helicopter door. Her hands are tied, but her legs aren't.", HP(cam=(1.4, 1.5, 1100, 640)), post=[("heli", 1300, 600, 1.0)], a=[(M, (1200, 900), "run", "determined", -1)], fx=[T("MIRA!", 600, 300, 150, 0.2, "#2b8a3e")]),
 S("Brooks grabs her collar. The dog hits him like a cannonball. Teeth in his sleeve. He screams and lets go.", HP(cam=(1.4, 1.5, 1000, 700)), post=[DOG(950, "bark", run=True, s=0.7)], a=[(B, 1100, "scared", "shock", -1), (M, 800, "run", "scared", -1)], shake=10, fx=[T("CHOMP!", 1400, 300, 150, 0.1, "#ffe066")]),
 S("I slide down the tower ladder so fast my palms burn, and run. Mira falls into my arms. Tommy cuts the rope with Carter's bolt cutters.", HP(cam=(1.2, 1.3, 700, 700)), a=[(N, 700, "hug", "happy", 1), (M, 820, "hug", "happy", -1), (TM, 550, "reach", "happy", 1)], fx=[T("GOT YOU", 1300, 300, 130, 0.3, "#2b8a3e")]),
 S("But the rotor is spinning. Brooks jumps inside. With the professor. And with the drive.", HP(cam=(1.0, 1.08)), post=[("heli", 1300, 600, 1.0), ("wind",)], shake=6, fx=[T("CHOP-CHOP-CHOP", 700, 260, 100, 0.2, "#ffffff")]),
 S("The wind from the blades knocks me flat. Snow in my eyes. I can't see. I can only hear the engine getting louder.", HP(cam=(1.6, 1.8, 700, 760)), post=[("wind",)], a=[(N, 700, "lie", "scared", 1, 1.0, None, F)], shake=10, fx=[T("WHOOOM", 1300, 300, 140, 0.1, "#ffffff")]),
 S("The helicopter lifts off. Slowly. Then fast. Over the wall. Toward the north.", HP(cam=(1.0, 1.08)), post=[("liftoff", 1300, 600, -300, 1.0), ("wind",)], shake=5, fx=[T("NO!", 500, 300, 160, 0.2, "#e03131")]),
 S("Something falls from the window. A piece of paper. It spins in the wind and lands right in front of my face.", HP(cam=(1.2, 1.3, 900, 700)), post=[("paper", 1300, 100, 900, 820)], a=[(N, 700, "lie", "shock", 1, 1.0, None, F)], fx=[T("?", 1300, 300, 160, 0.3)]),
 S("It's the professor's handwriting. Shaky. Three words, then two more.", HP(cam=(1.0, 1.0)), post=[("note", "He can't open it", "without her.")], fx=[]),
 S("Without her. Without the dog. The dog is the key. And Brooks will come back for her.", HP(cam=(1.4, 1.5, 900, 700)), post=[DOG(900, "scared", s=0.7)], a=[(TM, 700, "hug", "worried", 1), (N, 1100, "stand", "worried", -1)], fx=[T("THE KEY", 1400, 300, 130, 0.3, "#e03131")]),
 S("Daniels walks up to us. He says: the white helicopter always flies to the same place. The GenVita island lab. Two hundred miles north.", HP(cam=(1.4, 1.5, 1100, 640)), a=[(DN, 1100, "point", "determined", -1), (N, 850, "stand", "shock", 1)], fx=[T("200 MILES", 600, 300, 130, 0.3, "#e03131")]),
 S("Mira looks at Tommy's arm. At the bite scar. She says: or we don't chase anybody. Tommy's blood is the cure too. We can make a vaccine right here.", HP(cam=(1.6, 1.8, 800, 640)), a=[(M, 900, "point", "worried", -1), (TM, 700, "stand", "scared", 1)], fx=[T("TOMMY'S BLOOD", 1300, 300, 110, 0.4)]),
 S("Chase the helicopter to the island and save the professor? Make a vaccine from Tommy's blood right here? Or hide the dog and wait for Brooks to come back? What would you do? Write it in the comments.", card="question14"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
