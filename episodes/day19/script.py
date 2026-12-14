# Day 19 — THE DAM. Dopamine loops ("с крючками"):
# LOOP 1 (lab radio): stakes — Kane's 44-hour clock, the only radio / question — will the North Zone send help in time? / twist — Lopez says 40 soldiers in 30 hours (works!), but Kane is listening on the channel and cuts the deadline to 24 hours / hook — four parachutes coming down on the lab.
# LOOP 2 (boathouse): stakes — soldiers land in 2 minutes, island in a frozen lake, no vehicle / question — how do 8 people and a dog get off the island? / twist — the airboat won't start (cold engine), primer bulb, propeller wash blinds the soldiers / hook — the lake ends: river ice.
# LOOP 3 (canyon river): stakes — river ice eaten by current, the clock / question — will the ice hold? / twist — the ice doesn't matter (airboat floats), a zombie on the broken bridge pulls a cable into the propeller — airboat dead, 18 miles left at sunset, -20 / hook — Biscuit smells smoke: a town.
# LOOP 4 (sawmill town): stakes — freezing night, shotgun in Niko's face, $10,000 reward poster for Biscuit / question — will Ruth sell the dog? / twist — her son is one of the 300 at the dam; her husband's blueprints show secret inspection tunnels inside the dam / hook — snowmobile headlights: GenVita patrol with a heat camera.
# LOOP 5 (icehouse + ridge): stakes — the camera sees body heat / question — where do 9 warm bodies hide? / twist — buried in sawdust between ice blocks, the camera sees only cold; then at 4 a.m. Tommy is gone — he went to give himself up / hook — question for comments.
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
SV = mk("server", 0.35)
LC = mk("lab_corr", 0.35)
IS = mk("island", 0.2)
BH = mk("boathouse", 0.3)
SI = mk("sunice", 0.2)
CY = mk("canyon", 0.25)
BR = mk("bridge", 0.3)
ST = mk("sawtown", 0.35, [("snow", 0.6)])
CI = mk("cabin_in", 0.35)
IH = mk("icehouse", 0.4)
DV = mk("damview", 0.35)

N, M, TM, J = "niko", "mira", "tema", "palych"
DN, CK, HY, GR = "soldier", "cook", "doctor", "igor"
RU, GV = "ruth", "gv"
Z, ZW, ZD, ZG = "zombie", "zwoman", "zigor", "zguard"
F = 880
def DOG(x, mood="happy", run=False, s=0.7, f=1, y=F):
    return ("dog", x, y, s, f, mood, run)
def BOAT(x, y=900, s=1.0, f=1, broken=False):
    return ("airboat", x, y, s, f, broken)
def C(s):
    return ("clock19", "STATION ZERO: " + s)

MUSIC = [(None, "Night Attack"), ("Two minutes until", "Horror Suspense"), ("Rivers don't freeze", "Dark Hallway"),
         ("The sign says", "Hidden Truth"), ("Ruth looks out", "Horror Suspense"), ("I wake up at four", "Horror Mytery")]

LINES = [
 # ================= LOOP 1 — the radio
 S("Forty-four hours. That's what's left on Kane's clock. And the only thing that can get us help is a radio.", SV(cam=(1.4, 1.5, 960, 600)), a=[(N, 960, "phone", "worried", 1)], fx=[C("44:00"), T("44 HOURS", 1450, 300, 130, 0.2, "#ff6b6b")]),
 S("Day nineteen.", card="title19"),
 S("Daniels finds a dusty army radio in the server room and spins the dial to the North Zone channel.", SV(cam=(1.0, 1.08)), a=[(DN, 800, "phone", "determined", 1), (N, 1150, "stand", "worried", -1)], fx=[C("44:00"), T("NORTH ZONE?", 1450, 300, 110, 0.3, "#74c0fc")]),
 S("North Zone, this is Private Daniels. Anyone. Static. Nothing. He tries again. Static. Mira bites her nails.", SV(cam=(1.2, 1.3, 900, 600)), a=[(DN, 800, "phone", "worried", 1), (M, 1150, "think", "worried", -1)], fx=[C("43:58"), T("SHHHH...", 1450, 300, 120, 0.3)]),
 S("Then a crackle. A tired voice. This is Corporal Lopez. Daniels? We thought you were dead!", SV(cam=(1.6, 1.8, 800, 560)), a=[(DN, 800, "phone", "shock", 1)], fx=[C("43:57"), T("LOPEZ!", 1450, 300, 140, 0.2, "#c6ff3d")]),
 S("Daniels tells him everything. The dam. Three hundred prisoners. Tommy.", SV(cam=(1.2, 1.3, 900, 600)), a=[(DN, 800, "phone", "determined", 1), (TM, 1150, "stand", "worried", -1)], fx=[C("43:56"), T("300 PEOPLE", 1450, 300, 120, 0.3, "#e03131")]),
 S("Lopez says: we have three trucks and forty soldiers. We can be at the dam in thirty hours.", SV(cam=(1.4, 1.5, 900, 600)), a=[(DN, 900, "phone", "happy", 1)], fx=[C("43:55"), T("40 SOLDIERS", 1450, 300, 120, 0.3, "#c6ff3d")]),
 S("Thirty hours. Kane's deadline is forty-four. It works! Mira hugs Hayes. Ortiz starts banging pots to celebrate.", SV(cam=(1.0, 1.08)), a=[(M, 700, "hug", "happy", 1), (HY, 860, "hug", "happy", -1), (CK, 1200, "arms_up", "happy", -1)], fx=[C("43:54"), T("IT WORKS!", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("And then a new voice cuts into the channel. Calm. Cold. Thirty hours, Private? That's sweet.", SV(cam=(1.8, 2.0, 800, 520)), a=[(DN, 800, "phone", "shock", 1)], shake=3, fx=[C("43:54"), T("KANE", 1450, 300, 150, 0.2, "#e03131")]),
 S("Doctor Kane. She heard everything. The trucks. And exactly where we are.", SV(cam=(1.2, 1.3, 960, 600)), a=[(N, 960, "freeze", "shock", 1)], fx=[C("43:54"), T("SHE HEARD", 1450, 300, 120, 0.3, "#e03131")]),
 S("She says: new deal. My clock just got shorter. Twenty-four hours. And I'm sending someone to pick you up.", SV(cam=(1.6, 1.8, 960, 560)), shake=4, fx=[C("24:00"), T("24 HOURS", 1450, 300, 140, 0.1, "#ff6b6b")]),
 S("Click. Static. Twenty hours of our time, gone. Just like that.", SV(cam=(1.2, 1.3, 960, 600)), a=[(N, 960, "sit", "sad", 1)], fx=[C("24:00"), T("GONE", 1450, 300, 140, 0.3)]),
 S("Then Biscuit runs to the window and barks. A gray plane. Falcon. Flying low over the island.", IS(cam=(1.0, 1.08)), post=[("plane", -200, 2100, 200, 0.7, 1)], fx=[C("23:59"), T("FALCON", 600, 300, 140, 0.2, "#ff6b6b")]),
 S("Its back door opens. One. Two. Three. Four parachutes. Soldiers in white. Coming straight down at the lab.", IS(cam=(1.0, 1.08)), post=[("chutes", 4)], fx=[C("23:58"), T("4 SOLDIERS", 1450, 300, 120, 0.3, "#e03131")]),
 # ================= LOOP 2 — the airboat
 S("Two minutes until they land. Eight people, one dog, an island in a frozen lake. And nothing to escape in.", LC(cam=(1.0, 1.08)), a=[(N, 700, "scared", "worried", 1), (M, 950, "stand", "scared", -1), (J, 1200, "stand", "worried", -1)], fx=[C("23:58"), T("2 MINUTES", 1450, 300, 120, 0.3, "#ff6b6b")]),
 S("Then Doctor Greene, the scientist we turned back from a zombie, snaps his fingers. The boathouse! We have an airboat for water samples!", LC(cam=(1.4, 1.5, 900, 600)), a=[(GR, 900, "point", "shock", 1)], fx=[C("23:57"), T("AIRBOAT!", 1450, 300, 130, 0.2, "#c6ff3d")]),
 S("We run out the back door. Behind us, the first white suit hits the snow and rolls.", IS(cam=(1.0, 1.08)), a=[(N, (500, 1500), "run", "scared", 1), (TM, (350, 1350), "run", "scared", 1), (GV, 300, "crouch", "angry", 1)], post=[DOG((600, 1650), run=True)], fx=[C("23:57"), T("RUN!", 1450, 300, 140, 0.1)]),
 S("The boathouse. And there it is. A flat metal boat with a giant propeller in a cage on the back. Covered in ice.", BH(cam=(1.0, 1.08)), post=[BOAT(1100, 880, 1.0, 1, True)], fx=[C("23:56"), T("ICED UP", 600, 300, 120, 0.3, "#74c0fc")]),
 S("Daniels jumps into the driver's seat. Key. Turn. The engine coughs. Dies. Coughs again. Dies.", BH(cam=(1.4, 1.5, 1000, 700)), post=[BOAT(1100, 880, 1.0, 1, True)], a=[(DN, 700, "reach", "worried", 1)], fx=[C("23:56"), T("COUGH...", 1450, 300, 120, 0.2)]),
 S("Through the window I see white suits running toward us. Fifty yards. Forty.", BH(cam=(1.8, 2.0, 1530, 310)), a=[(N, 1350, "freeze", "scared", 1)], fx=[C("23:56"), T("40 YARDS", 600, 300, 120, 0.2, "#e03131")]),
 S("Daniels squeezes a little rubber bulb on the fuel line. Squish, squish, squish. He says: cold engine. It needs fuel in its throat.", BH(cam=(1.6, 1.8, 900, 700)), post=[BOAT(1100, 880, 1.0, 1, True)], a=[(DN, 800, "crouch", "determined", 1)], fx=[C("23:55"), T("SQUISH", 1450, 300, 130, 0.2)]),
 S("Thirty yards. Jackson jams a broom through the door handles. The door shakes. Bang! Bang!", BH(cam=(1.4, 1.5, 400, 520)), a=[(J, 450, "reach", "angry", 1)], shake=6, fx=[C("23:55"), T("BANG BANG", 1450, 300, 130, 0.1, "#ffffff")]),
 S("Key again. And the engine roars! The propeller spins so fast it turns into a gray blur.", BH(cam=(1.2, 1.3, 1000, 700)), post=[BOAT(1100, 880, 1.0, 1)], shake=5, fx=[C("23:55"), T("VROOOM!", 1450, 300, 140, 0.1, "#c6ff3d")]),
 S("Daniels swings the boat around. The propeller blasts a wall of snow into the soldiers' faces. They can't see a thing.", BH(cam=(1.0, 1.08)), post=[BOAT(1100, 880, 1.0, 1), ("propblast", 800, 700)], a=[(GV, 350, "scared", "angry", 1)], fx=[C("23:54"), T("BLINDED", 1450, 300, 120, 0.2)]),
 S("We slide out of the boathouse, onto the lake, faster and faster. Thirty miles an hour. Forty.", SI(cam=(1.0, 1.08)), post=[BOAT((300, 1500), 900, 1.0, 1), ("speed",)], fx=[C("23:54"), T("40 MPH", 1450, 300, 130, 0.2)]),
 S("Here's why this works. An airboat has nothing under the water. A big fan on the back pushes air, and the flat bottom slides on top of everything.", card="airfact"),
 S("Water, ice, snow, even mud. That's why fire departments use airboats for ice rescues. They go where boats and cars can't.", card="airfact"),
 S("We fly over the black crack where the zombies sank last night. The boat skims across the water and lands on ice again.", SI(cam=(1.0, 1.08)), post=[BOAT((400, 1600), 900, 1.0, 1)], fx=[C("23:40"), T("WHOOSH", 600, 300, 130, 0.2, "#74c0fc")]),
 S("Tommy is screaming with joy. Biscuit's ears are flapping like flags. Behind us, four white suits get smaller and smaller.", SI(cam=(1.3, 1.4, 900, 760)), post=[BOAT((600, 1100), 900, 1.0, 1), ("speed",)], fx=[C("23:35"), T("WOOHOO!", 1450, 300, 130, 0.2, "#ffe066")]),
 S("And then the lake ends. Ahead of us, the river that runs from the dam. Jackson stops smiling. He says: river ice. I hate river ice.", CY(cam=(1.0, 1.08)), post=[BOAT((300, 800), 960, 0.9, 1)], fx=[C("23:20"), T("RIVER ICE", 1450, 300, 120, 0.3, "#e03131")]),
 # ================= LOOP 3 — the river and the bridge
 S("Rivers don't freeze like lakes. The water keeps moving under the ice, and moving water eats it from below.", CY(cam=(1.2, 1.3, 960, 800)), post=[BOAT((500, 1000), 960, 0.9, 1)], fx=[C("23:00"), T("EATEN FROM BELOW", 1450, 300, 90, 0.3)]),
 S("Ice over flowing water is dangerous, especially near streams, bridges and culverts. On a river bend, the outside of the curve is weaker, because the current is faster there.", card="riverfact"),
 S("The ice can be a foot thick in one place and just an inch a few steps away. That's why rescuers say there's no such thing as safe ice.", card="riverfact"),
 S("Daniels says: good thing we're in an airboat. If the ice breaks, we float. Twice we crash through. Twice we keep going.", CY(cam=(1.0, 1.08)), post=[BOAT((300, 1500), 960, 0.9, 1), ("splash", 900, 990)], fx=[C("22:30"), T("SPLASH!", 1450, 300, 130, 0.2, "#74c0fc")]),
 S("The river cuts into a canyon. Rock walls on both sides. The sun is getting low.", CY(cam=(1.0, 1.1)), post=[BOAT((700, 1200), 960, 0.9, 1)], fx=[C("22:00"), T("CANYON", 1450, 300, 130, 0.3)]),
 S("Then Tommy points ahead. An old railway bridge. Half collapsed. Rusty cables hanging down to the ice like ropes.", BR(cam=(1.0, 1.08)), fx=[C("21:50"), T("THE BRIDGE", 600, 300, 120, 0.3, "#ffe066")]),
 S("Under the bridge, the ice is black. Open water. Steaming in the cold air.", BR(cam=(1.3, 1.4, 960, 760)), post=[("steamwater", 960, 780)], fx=[C("21:50"), T("OPEN WATER", 1450, 300, 110, 0.3, "#1c7ed6")]),
 S("Daniels says: hold on tight. I'll go right through the middle. There's room between the cables.", BR(cam=(1.0, 1.08)), post=[BOAT((100, 500), 960, 0.9, 1)], fx=[C("21:49"), T("HOLD ON", 1450, 300, 130, 0.2)]),
 S("We get closer. Closer. And something moves on the bridge. A zombie in an orange railroad vest. Hanging from a cable.", BR(cam=(1.8, 2.0, 820, 420)), a=[(Z, 820, "reach", "angry", 1, 0.8, None, 560)], fx=[C("21:49"), T("ZOMBIE!", 600, 300, 130, 0.1, "#e03131")]),
 S("It sees us. And it lets go. It drops, arms wide open… right toward the boat.", BR(cam=(1.2, 1.3, 900, 700)), a=[(Z, 900, "arms_up", "angry", 1, 0.9, None, 700)], post=[BOAT(700, 960, 0.9, 1)], shake=5, fx=[C("21:49"), T("INCOMING!", 1450, 300, 120, 0.1)]),
 S("Jackson swings a boat hook. Whack! The zombie flies sideways into the black water. Splash.", BR(cam=(1.2, 1.3, 960, 760)), post=[("splash", 1000, 800)], a=[(J, 700, "reach", "angry", 1)], fx=[C("21:49"), T("WHACK!", 1450, 300, 140, 0.1, "#ffe066")]),
 S("But the cable it was holding swings down too. Straight into the propeller.", BR(cam=(1.6, 1.8, 760, 760)), post=[BOAT(900, 960, 0.9, 1)], fx=[C("21:49"), T("NO NO NO", 1450, 300, 120, 0.1, "#e03131")]),
 S("Crack! A sound like a gunshot. Wood flies everywhere. The propeller explodes into pieces.", BR(cam=(1.4, 1.5, 700, 760)), post=[BOAT(900, 960, 0.9, 1, True), ("debris", 640, 820)], shake=10, fx=[C("21:49"), T("CRACK!", 1450, 300, 160, 0.1)]),
 S("The engine screams. Daniels kills it. Silence. We slide to a stop on the ice, just past the bridge.", BR(cam=(1.0, 1.08)), post=[BOAT((900, 1300), 960, 0.9, 1, True)], fx=[C("21:48"), T("SILENCE", 1450, 300, 130, 0.4)]),
 S("Everyone's okay. But the airboat is dead. And the dam is still eighteen miles away.", CY(cam=(1.0, 1.08)), post=[BOAT(1300, 960, 0.9, 1, True)], a=[(N, 600, "stand", "sad", 1), (J, 800, "stand", "angry", 1)], fx=[C("21:45"), T("18 MILES", 1450, 300, 130, 0.3, "#ff6b6b")]),
 S("The sun goes down. Minus twenty. And Hayes says what nobody wants to hear: we can't walk eighteen miles tonight. We'll freeze.", BR(cam=(1.2, 1.3, 960, 700)), a=[(HY, 800, "stand", "worried", 1), (M, 1100, "breathe", "sad", -1)], fx=[C("21:30"), T("-20°", 1450, 300, 140, 0.2, "#74c0fc")]),
 S("Then Biscuit lifts her nose. Sniffs. Sniffs again. And runs up the riverbank.", CY(cam=(1.4, 1.5, 900, 800)), post=[DOG((800, 1500), run=True)], fx=[C("21:29"), T("SNIFF SNIFF", 1450, 300, 110, 0.2)]),
 S("At the top of the bank there's a little town. Log piles. A wooden mill. And one chimney with smoke.", ST(cam=(1.0, 1.08)), a=[(N, 300, "walk", "worried", 1)], post=[DOG(450, s=0.6)], fx=[C("21:20"), T("SMOKE", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Somebody is alive here.", ST(cam=(1.6, 1.8, 700, 450)), fx=[C("21:20"), T("ALIVE?", 1450, 300, 140, 0.3)]),
 # ================= LOOP 4 — Ruth
 S("The sign says Pine Creek Sawmill. The streets are empty. Snow up to the windows. Every house is dark except one.", ST(cam=(1.2, 1.3, 1100, 500)), fx=[C("21:15"), T("PINE CREEK", 600, 300, 120, 0.3)]),
 S("I knock. Nothing. I knock again. The door opens a crack, and a shotgun barrel slides out. Right under my nose.", ST(cam=(1.8, 2.0, 640, 560)), a=[(N, 640, "freeze", "shock", 1)], shake=3, fx=[C("21:14"), T("DON'T MOVE", 1450, 300, 120, 0.1, "#e03131")]),
 S("A woman's voice says: that dog. Where did you get that dog?", ST(cam=(1.6, 1.8, 640, 560)), a=[(N, 640, "freeze", "scared", 1)], post=[DOG(820, "sad", s=0.6)], fx=[C("21:14"), T("THE DOG?", 1450, 300, 130, 0.2)]),
 S("She's old, with big boots, and she's staring at Biscuit like she's seen her before. On a poster.", ST(cam=(1.4, 1.5, 760, 600)), a=[(RU, 700, "stand", "angry", 1)], post=[DOG(950, "sad", s=0.6)], fx=[C("21:13"), T("A POSTER?", 1450, 300, 120, 0.3)]),
 S("She says: GenVita trucks drove through here last week. Posters on every wall. A reward for a white lab dog. Ten thousand dollars.", ST(cam=(1.0, 1.08)), post=[("poster", 1450, 520)], a=[(RU, 600, "point", "angry", 1)], fx=[C("21:13")]),
 S("My heart stops. Ten thousand dollars. In a town where there's nothing left to eat.", ST(cam=(1.6, 1.8, 1450, 520)), post=[("poster", 1450, 520)], fx=[C("21:12"), T("$10,000", 600, 300, 140, 0.2, "#2b8a3e")]),
 S("Mira says quickly: they want her blood. With it, they'll make a cure and keep it for themselves.", ST(cam=(1.4, 1.5, 900, 600)), a=[(M, 900, "point", "worried", 1), (RU, 600, "stand", "angry", 1)], fx=[C("21:12"), T("HER BLOOD", 1450, 300, 120, 0.3, "#e03131")]),
 S("The woman doesn't move. Then Tommy steps in front of the gun and says: they want me too. My blood. Please. We're trying to save the people at the dam.", ST(cam=(1.6, 1.8, 760, 560)), a=[(TM, 800, "stand", "determined", -1), (RU, 600, "stand", "shock", 1)], fx=[C("21:11"), T("PLEASE", 1450, 300, 130, 0.3)]),
 S("The barrel slowly goes down. She whispers: the dam? My son is at the dam.", ST(cam=(1.8, 2.0, 640, 520)), a=[(RU, 640, "stand", "sad", 1)], fx=[C("21:11"), T("HER SON", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Her name is Ruth. Three weeks ago GenVita told her son Caleb there was a safe camp at the dam. He went. He never called again.", CI(cam=(1.0, 1.08)), a=[(RU, 800, "sit", "sad", 1)], fx=[C("21:00"), T("CALEB", 1450, 300, 130, 0.3)]),
 S("She lets us in. A wood stove. Hot potato soup. Ortiz says it's the best soup he's ever had, and Ortiz is a cook.", CI(cam=(1.0, 1.08)), post=[("fire", 1500, 800, 0.8)], a=[(CK, 700, "sit", "happy", 1), (TM, 950, "sit", "happy", 1), (RU, 1200, "stand", "happy", -1)], fx=[C("20:40"), T("SOUP!", 1450, 300, 140, 0.2, "#ffe066")]),
 S("Then Ruth pulls a cardboard tube from under her bed. Inside, big blue sheets of paper. Blueprints.", CI(cam=(1.4, 1.5, 900, 640)), a=[(RU, 900, "carry", "determined", 1)], fx=[C("20:30"), T("BLUEPRINTS", 1450, 300, 120, 0.3, "#74c0fc")]),
 S("She says: my husband was an engineer. He helped build that dam forty years ago. He kept everything.", CI(cam=(1.2, 1.3, 900, 600)), a=[(RU, 900, "stand", "sad", 1)], fx=[C("20:30"), T("40 YEARS", 1450, 300, 130, 0.3)]),
 S("On the blueprint, the dam isn't solid. It's full of little tunnels. Hallways, right inside the concrete.", CI(cam=(1.0, 1.08)), post=[("blueprint", 960, 520)], fx=[C("20:29")]),
 S("Ruth says: inspection galleries. Workers walk inside to check for cracks. Nobody guards them.", CI(cam=(1.2, 1.3, 960, 520)), post=[("blueprint", 960, 520)], fx=[C("20:28")]),
 S("Big dams hide a lot inside. When Hoover Dam was built, engineers calculated that if they poured it all at once, the concrete would get so hot it would take about a hundred and twenty-five years to cool.", card="damfact"),
 S("So they poured it in blocks with steel pipes inside and pumped cold water through them. Over five hundred and eighty miles of pipe are still in there.", card="damfact"),
 S("Mira traces one tunnel with her finger. It starts at the bottom of the dam, by the river. And it ends right under the machine room.", CI(cam=(1.5, 1.6, 1100, 420)), post=[("blueprint", 960, 520)], fx=[C("20:25"), T("A WAY IN", 600, 300, 130, 0.2, "#c6ff3d")]),
 S("A way in. A real way in. For the first time all day, I feel like we can actually win.", CI(cam=(1.4, 1.5, 960, 600)), a=[(N, 960, "stand", "happy", 1)], fx=[C("20:24"), T("WE CAN WIN", 1450, 300, 120, 0.3, "#c6ff3d")]),
 S("And that's when the window lights up. Headlights. Two snowmobiles. Coming down the main street.", ST(cam=(1.0, 1.08)), post=[("headlights", 2100, 900, 800), ("sledmove", 2200, 1000, 860, 0.8, -1)], fx=[C("20:23"), T("HEADLIGHTS", 600, 300, 120, 0.2, "#e03131")]),
 # ================= LOOP 5 — the icehouse, and Tommy
 S("Ruth looks out. A GenVita patrol. They stop at every house with smoke. And one of them is holding a camera that sees heat.", ST(cam=(1.2, 1.3, 1100, 700)), post=[("sled", 1000, 860, 0.8, -1)], a=[(GV, 1300, "phone", "angry", -1)], fx=[C("20:22"), T("HEAT CAMERA", 600, 300, 110, 0.3, "#e03131")]),
 S("A thermal camera sees body heat in the dark. Nine warm bodies in one small house… we'd glow like a Christmas tree.", ST(cam=(1.0, 1.08)), post=[("thermal",)], fx=[C("20:22"), T("WE GLOW", 1450, 300, 120, 0.3, "#ff8787")]),
 S("Ruth says: out the back. To the icehouse. Move.", CI(cam=(1.4, 1.5, 900, 600)), a=[(RU, 900, "point", "determined", 1)], fx=[C("20:21"), T("MOVE!", 1450, 300, 140, 0.1)]),
 S("Behind the house there's a wooden shed. Inside, huge blocks of lake ice stacked to the ceiling. And mountains of sawdust.", IH(cam=(1.0, 1.08)), a=[(N, 700, "stand", "shock", 1)], fx=[C("20:21"), T("ICEHOUSE", 1450, 300, 120, 0.3, "#74c0fc")]),
 S("Ruth says: get between the ice and cover yourselves. All the way. Even the dog.", IH(cam=(1.2, 1.3, 900, 640)), a=[(RU, 900, "point", "determined", 1)], post=[DOG(1200, "sad", s=0.6)], fx=[C("20:20"), T("DIG IN", 1450, 300, 130, 0.2)]),
 S("We dig in. Sawdust in my ears, in my nose. Tommy gently holds Biscuit's mouth shut.", IH(cam=(1.6, 1.8, 900, 840)), post=[("sawdust",)], a=[(N, 900, "lie", "scared", 1, 1.0, None, 960)], fx=[C("20:20"), T("SHHH", 1450, 300, 130, 0.3)]),
 S("Before refrigerators, people cut ice from lakes in winter and kept it in icehouses like this one, packed in sawdust.", card="sawfact"),
 S("The air trapped between the tiny bits of sawdust blocks heat, so the ice lasted all summer. And sawdust was free. Sawmills made tons of it.", card="sawfact"),
 S("Footsteps. The door creaks. A flashlight beam crawls over the ice. Then a soft beep. The thermal camera.", IH(cam=(1.2, 1.3, 960, 600)), a=[(GV, 300, "phone", "angry", 1)], post=[("beam", 400, 450, -0.3, 0.3)], fx=[C("20:19"), T("BEEP", 1450, 300, 140, 0.2)]),
 S("Through a tiny gap I see the screen glow. Blue. Blue. Blue. Everything is cold. Ice, sawdust… and nine people buried under it.", IH(cam=(1.0, 1.08)), post=[("thermal",)], fx=[C("20:19"), T("ALL BLUE", 1450, 300, 120, 0.3, "#74c0fc")]),
 S("Then Biscuit's nose twitches. Sawdust. She's going to sneeze. Tommy pinches her nose. Please. Please. Please.", IH(cam=(1.8, 2.0, 1100, 860)), post=[DOG(1100, "sad", s=0.6, y=940), ("sawdust",)], fx=[C("20:19"), T("DON'T SNEEZE", 600, 300, 110, 0.2, "#e03131")]),
 S("The soldier says into his radio: icehouse clear. Nothing alive in here. And the door closes.", IH(cam=(1.2, 1.3, 400, 600)), a=[(GV, 400, "phone", "neutral", -1)], fx=[C("20:18"), T("CLEAR", 1450, 300, 140, 0.3, "#c6ff3d")]),
 S("When the snowmobiles are gone, we crawl out covered in sawdust like breaded chicken. Ortiz says it out loud, of course.", IH(cam=(1.0, 1.08)), a=[(CK, 700, "arms_up", "happy", 1), (N, 1000, "stand", "happy", -1), (TM, 1250, "stand", "happy", -1)], post=[("sawdust",)], fx=[C("20:10"), T("CHICKEN", 1450, 300, 130, 0.3, "#ffe066")]),
 S("The plan: at dawn, Ruth drives us to the dam in her logging truck. We go in through the tunnel while Lopez's trucks hit the gate.", CI(cam=(1.0, 1.08)), post=[("blueprint", 960, 520)], fx=[C("19:30"), T("THE PLAN", 600, 300, 130, 0.3, "#c6ff3d")]),
 S("I fall asleep for the first time in two days. Tommy is next to me. Biscuit between us, warm and snoring.", CI(cam=(1.4, 1.5, 960, 760)), a=[(N, 800, "lie", "happy", 1, 1.0, None, 900), (TM, 1150, "lie", "happy", -1, 1.0, None, 900)], post=[DOG(980, "happy", s=0.55, y=900), ("fire", 1600, 800, 0.6)], fx=[C("19:00"), T("ZZZ", 1450, 300, 130, 0.4)]),
 S("I wake up at four in the morning. Cold. Too cold. The space next to me is empty.", CI(cam=(1.6, 1.8, 1150, 800)), a=[(N, 800, "sit", "shock", 1)], post=[DOG(980, "sad", s=0.55, y=900)], fx=[C("14:00"), T("4:00 AM", 1450, 300, 130, 0.3)]),
 S("Tommy's jacket is gone. His boots are gone. And on my chest there's a folded piece of paper.", CI(cam=(1.4, 1.5, 900, 640)), a=[(N, 900, "think", "scared", 1)], fx=[C("14:00"), T("A NOTE", 1450, 300, 130, 0.3, "#ffe066")]),
 S("Niko. Kane only wants me. If I go now, she has no reason to hurt the three hundred. Use the tunnel. Save them. Don't follow me. Tommy.", CI(cam=(1.0, 1.04)), post=[("note", "KANE ONLY WANTS ME. USE THE TUNNEL.", "DON'T FOLLOW ME.  - TOMMY")], fx=[C("14:00")]),
 S("I run outside barefoot. Footprints in the snow. Small ones. Going up the hill.", ST(cam=(1.2, 1.3, 960, 800)), post=[("prints",)], a=[(N, (500, 900), "run", "scared", 1)], fx=[C("13:59"), T("TOMMY!", 1450, 300, 140, 0.1, "#e03131")]),
 S("From the top of the ridge, I finally see it. Station Zero. A giant concrete wall across the valley, lit up like a stadium.", DV(cam=(1.0, 1.08)), a=[(N, 300, "breathe", "shock", 1, 1.1, None, 1040)], fx=[C("13:55"), T("STATION ZERO", 1450, 160, 100, 0.3, "#ff6b6b")]),
 S("And far below, on the white road to the gate, there's a tiny light moving. A flashlight. One small figure. Walking alone.", DV(cam=(1.3, 1.5, 760, 880)), post=[("tinylight",)], fx=[C("13:55"), T("ALONE", 1450, 300, 130, 0.3)]),
 S("Kane's clock says fourteen hours. Lopez's trucks are twenty hours away. And Tommy will be at that gate in less than one.", DV(cam=(1.0, 1.08)), post=[("tinylight",)], a=[(N, 300, "stand", "worried", 1, 1.1, None, 1040)], fx=[C("13:54"), T("LESS THAN 1 HOUR", 1350, 300, 90, 0.3, "#e03131")]),
 S("So what do I do? Run after Tommy right now? Go in through the secret tunnel, like we planned? Or wait for the army trucks? Tell me in the comments.", card="question19"),
 S("Subscribe to Niko's Diary and turn on notifications.", card="sub7"),
]
