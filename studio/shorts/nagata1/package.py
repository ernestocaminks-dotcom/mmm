"""Writes the production package of part 1 (nine parts) from the real timing, captions and stamps: python package.py -> out/package.docx, out/part1_prompts.md"""
import make as M
from docx import Document
from docx.shared import Pt
T=M.T;s1=lambda x:f"{x:.2f}"
# ---------------------------------------------------------------- the building blocks every prompt is made of
STYLE="Stylised 3D cartoon animation, premium animated mini-documentary. Flat-shaded characters with one dark ink outline, large egg-shaped heads, small bodies, thin black arms and legs, real 3D sets and vehicles, blue shadows, warm light, no blur."
FORMAT="Vertical 9:16, 1080x1920, 30 fps. Keep the band from 62 to 78 percent of the height free of faces and hands (captions go there)."
NEVER="Must not appear: any logo, badge, brand name, company sign, number plate, readable document, watermark or caption text; any real person's likeness; lip-synced speech; photorealism; archive-film look; extra fingers or duplicate characters."
CH={
"NF":"Nagata, farm age: teenage boy, thick black hair combed up and to the side, round cartoon face, small smear of oil on one cheek, padded green work jacket with the collar up, cream jumper, brown trousers",
"NS":"Nagata, school age: the same boy, same hair and oil smear, black stand-collar school uniform with gold buttons",
"NM":"Nagata, dealership mechanic: the same young man, same hair and oil smear, plain blue one-piece overalls with a belt, nothing written on them",
"NT":"Nagata at Trust by day: the same man as a young adult, same hair and oil smear, plain grey work jacket over a white T-shirt, dark blue trousers, no name tag",
"NN":"Nagata after hours: the same man, same hair and oil smear, dark red oily T-shirt, dark blue trousers",
"N9":"Nagata in 1998: the same man, older, same hair and oil smear, black zip jacket with gold stripes over a red T-shirt, no logo",
"SA":"Senior person A: tall, navy suit, dark red tie, grey parted hair, upper half of the face hidden in shadow",
"SB":"Senior person B: shorter, brown suit, teal tie, dark parted hair, upper half of the face hidden in shadow",
"DM":"Toyota dealership manager: middle-aged, round glasses, white shirt, green tie, pen in the pocket, friendly, no badge",
"PU":"two pupils in plain school uniform",
"WK":"workmates in plain work clothes, no names"}
CHREF=[("Nagata, all ages","NF NS NM NT NN N9","One face through every year. The hair and the smear of oil are the two marks that never change; only the clothes and the age change. This is a cartoon character, not a portrait of the real man. Expressions: calm, focused, a small grin. Never a villain and never a clown."),
("The two senior people","SA SB","Unnamed in every source we have, so the face stays in shadow and the film gives no names or job titles beyond \u201csenior people\u201d. They look at each other; they never speak on screen."),
("The dealership manager","DM","Helps with his hands. Same build and clothes in the farm shot and in the background of the dealership shot."),
("Pupils and workmates","PU WK","Background people. Surprised or busy, never mocking and never confronting him.")]
EN={
"OFF":"Private office at night: dark violet panelled walls, two half-closed blinds, a wide wooden desk, one green desk lamp, a small stack of closed folders",
"FARM":"Family farm in northern Japan at golden hour: red barn with a broken roof line, silo, hay bales, tyres, wooden fence, blue mountains far away",
"SCH":"Japanese school front: cream three-storey building with a clock, brick gateposts, green trees, a quiet road",
"DEA":"Clean dealership service bay by day: pale walls, blue lower band, a yellow two-post lift with a plain white car on it, a green car behind, nothing written on the walls",
"TRD":"Tuning-company workshop by day: cream walls, teal lower band, long packing table, brown cartons, plain silver mufflers, bright even light",
"TRN":"The same workshop after hours: blue night light, one warm work lamp, covered cars, tools on a trolley",
"HQ":"His own small workshop, 1998: cream walls, red lower band, bench, shelves, window, warm lamps",
"SHUT":"Brick front of a small workshop at night with a closed steel roller shutter",
"MAP":"Paper world map lying on a wooden workshop table, teal sea, sand-coloured land",
"CRT":"Simplified British courtroom: dark oak panelling, raised bench with three empty red chairs, tall windows, a wooden dock with a brass rail",
"VOID":"Dark empty floor with a soft reflection, warm light from the left, blue light from the right"}
ENREF=[("Family farm","FARM","Drawn from the account that he grew up on a farm in Hokkaido. The buildings are our design; no photograph of the real farm was used."),
("School","SCH","A generic Japanese school. No name on the gate."),
("Toyota dealership","DEA","A dealership workshop, never a factory line. The narration says Toyota; the picture carries no sign or badge."),
("Trust, by day","TRD","Must look like an ordinary, decent workplace. Nothing on the walls names the company."),
("Secret workshop, by night","TRN","The same room and layout as by day, changed only by light, so the viewer understands it is one place with two lives. Sources do not say exactly where every night job was done: this is a reenactment."),
("Private office","OFF","Where the deal is shown. No papers with readable text except the closed envelope that says RESIGNATION."),
("Later workshop, 1991 and 1998","HQ","Bright and open, the opposite of the secret room.")]
VE={
"MIT":"old boxy two-door 1970s-style coupe, weathered orange paint with patches of rust, chrome bumpers, round lamps, no badge, no plate",
"SUP":"gold 1990s Japanese sports coupe with a long bonnet, rounded body, large hoop rear wing, round lamps in smoked clusters, no badge, no plate, no stickers",
"COV":"sports car completely hidden under a grey-blue cloth cover"}
VEREF=[("Scrapyard Mitsubishi","MIT","The sources name a Mitsubishi and disagree on the details. No source gives its colour. The orange and the rust are our choice, and the shape is a stylised old coupe, not a claim about an exact model or year."),
("Gold Supra","SUP","Gold is documented. The shape is a stylised A80. No engine, power or speed is shown or said in part 1."),
("The GT-R","COV","Stays under a cover. We found no source for its colour in 1998, so the film does not show one.")]
# ---------------------------------------------------------------- the 25 shots
# name, scene, characters, vehicles, action, camera, light, way out, sound, extra "must not"
S=[
("open","OFF","NT SA SB","","Nagata slides a closed envelope marked RESIGNATION across the desk and lets go. The two senior people turn their heads and look at each other. On the word \u201csecret\u201d the gold letters SECRET light up on the wall behind them, dead centre between the heads, then fade. Nagata turns to us, one eyebrow up.","Close-up on the letter, flies up and back to the two men in about one second, holds on their look, then moves in one unbroken take to Nagata's face.","Warm desk lamp, blue night through the blinds.","Cut on Nagata's look to a shut door with light under it.","Paper slide, soft thud, low note exactly on SECRET, quiet air move.","dialogue, a contract, smiling villains"),
("catch","TRD","NT WK","","Two workmates walk past chatting. Nagata stands in front of a shut steel door with light under it, follows them with his eyes and says nothing.","Slow push from full figure to chest height.","Even daylight, warm strip of light under the door.","Clean cut to open sky: closed room to wide field.","Footsteps, one small click.","anyone shouting or being caught"),
("farm","FARM","NF","MIT","The boy works under the open bonnet with a spanner. The headlamp flickers twice and stays on. He steps back, hands on hips, happy.","Wide shot of the farm, then a low travelling move down to the car and the boy.","Low golden sun.","Cut on the lamp coming on.","Birds and wind, ratchet, lamp click, clunk.","an adult doing the work for him, a modern car"),
("fork","FARM","NF","MIT","The boy sits on a yellow forklift and raises the forks. An engine hangs from four chains and rises out of the car's open front, swaying slightly. He grins when it is clear of the body.","Starts low at the engine bay, rises with the engine and widens until engine, chains, forks and boy are all in the picture.","Low golden sun, engine bright against the barn.","Cut on the clunk when the engine settles.","Idling motor, hydraulic whine, chain clang, clunk.","an accident, a crane, an engine floating without chains"),
("dealer","FARM","NF DM","MIT","The boy stands stuck over the engine bay. The manager walks in with a red toolbox, puts it down, leans in and turns the spanner. The boy looks at him and smiles.","Two-shot over the car, small push-in while they work.","Low golden sun.","Cut on the look between them to the moving car.","Footsteps on earth, toolbox clunk, ratchet.","a dealership building, a company sign, money changing hands"),
("school","SCH","NS PU","MIT","The orange car rolls up to the school gate and stops. The boy is at the wheel, pleased with himself. Two pupils turn and stare. Our age point is made by the uniform and the wheel in one picture.","Tracks beside the car, brakes with it, settles on boy and pupils.","Clear day.","Hard cut from noise to silence.","Small engine, short tyre sound, idle.","a teacher, police, an argument, reckless driving"),
("gate","SCH","NS","","The two halves of the school gate close behind him. He stands outside with his bag, looks down, then to the side. Nothing explains why he left, because the sources do not agree.","Almost still, very slow push. The closed gate ends exactly behind his head.","Dusk.","Match cut: same position, same size, same look; uniform becomes overalls.","Hinge, one gate clang, then a short pause.","a teacher pointing, a letter of expulsion, tears"),
("dealership","DEA","NM DM","","He stands where he stood in the last shot, now in blue overalls. He catches a spinning spanner, looks up at a car on the lift and starts work. The manager passes behind him.","Match cut on the face, then a slow pull back that reveals the workshop.","Bright daylight.","Whip of air into the next workplace.","Air move, two ratchet clicks.","a factory line, a brand sign"),
("trust","TRD","NT WK","","He walks into the tuning company, looks at the row of silver mufflers on the table and the car behind, and is delighted. Two workmates look up.","Tracks in with him, stops at the table.","Bright daylight.","Cut to a close top view of the same table.","Air move, footsteps, workshop hum.","a company name on the wall, GReddy or Trust lettering"),
("boxes","TRD","NT","","One muffler after another drops into a carton, the lid closes, the row moves on. His face gets a little tired. Funny through repetition, not through insult.","High close view of the table and his hands, slow push.","Bright daylight.","Same rhythm carries over: box, box, box, then the first ratchet of the night.","Four dry cardboard hits on the beat, tape.","labels or brand names on the boxes"),
("after","TRN","NN","","Same place at night. He tunes a blue car under one hanging lamp, sparks at the spanner, and grins.","Chest height, slow push.","Warm lamp in a blue room.","The next shot begins with the same lamps.","Ratchet on the beat, engine rising.","street racing, a crowd"),
("stop","TRN","NN","COV","Three ceiling lamps go out one after another: left, right, middle. He turns to each one. He puts the spanner down. Nobody else is in the picture, because we only have his word for this.","Slow push, low, so the lamps are in the picture.","Goes from warm to almost dark in three steps.","Dark to the desk lamp of the office.","Three relay clunks. The music stops.","a boss, a policy notice, the word BANNED, a confrontation"),
("notice","OFF","NT","","His hand puts the closed envelope on the desk and lets go.","From his chest down to a close-up of the envelope.","Desk lamp.","The envelope stays on the desk and joins the next shot.","Paper, soft thud.","a readable letter, slamming"),
("office","OFF","NT SA SB","","Three people around the desk. The two senior people look at each other, then lean in towards him together. He is surprised, then cautious. No mouths move.","Still three-shot with a very slow push: all three faces readable.","Warm lamp, blue window light behind the two.","Cut on the lean into beat one of the deal.","Low note, one soft tap on the desk.","speech bubbles, lip movement, a contract, a handshake, threatening posture"),
("handover","TRD","NT WK","","Beat one, finish handing over your work: he slides a stack of coloured folders to a workmate and gives them a ring of keys.","Two-shot across the table, small push.","Daylight.","Cut on the keys.","Folders sliding, keys.","readable papers, a sad farewell"),
("own","TRN","NN","","Beat two, cars on your own time: the hands of a wall clock race from half past five to half past ten while he keeps working underneath.","Holds clock and face in one picture.","Warm lamp, blue room.","Cut on the last tick.","Fast ticking, ratchet.","an exact time claimed as fact in text"),
("blind","OFF","NT SA SB","","Beat three, tell nobody else: seen from outside through the window, one senior person pulls the blind down over all three of them.","Outside the window, slow push.","Warm window in a dark blue wall.","The closed blind ends the scene.","Blind running down, clunk.","fingers on lips, a threat"),
("double","TRN","NT NN WK","COV","One wall is cut open like a doll's house. Left, by day: he packs a muffler in the grey jacket. The camera slides through the wall. Right, by night: the same man in the red T-shirt builds an engine beside a covered car.","One sideways move through the wall in 0.7 seconds, exactly between \u201cTrust\u201d and \u201cBy night\u201d.","Left bright and even, right blue with one warm lamp.","Cut on his small smile.","Cardboard, one air move, ratchet, beat of the music doubles.","a split-screen line, two of him in one room"),
("know","TRN","SA SB WK","","Upstairs in a lit window the two senior people look at each other. Downstairs three workmates talk. The lights go out over the three; the window stays lit. They look around and shrug.","Starts on the window, tilts down to the people below.","Upstairs warm, downstairs drops into blue.","The darkness carries into the next shot.","Switch clunk, low note.","anyone else in the window"),
("name","SHUT","N9","","A dark roller shutter. A pause. On the words, TOP SECRET lights up on it in gold. The shutter rolls up, light pours out, 1991 glows on the back wall of a real workshop with two cars, and he walks out into the light.","Slow push to the shutter, small shake on the hit, then a push through the open door.","Almost black, then gold, then full light.","Clean cut to the bright workshop seven years later.","Riser, one deep hit, shutter, bell.","the real Top Secret logo or its lettering, a year other than 1991"),
("gtr","HQ","N9","COV","He holds a magazine that only says BRITISH MAGAZINE 1998. He looks at a covered car. A red and cream sign drops in front of it: BOOKED. He thinks.","Close on him and the magazine, pulls back to include the car, holds.","Warm daylight.","His sideways look leads to the gold car.","Paper, air move, one thud on BOOKED.","the title of the real magazine, the colour of the GT-R, a phone call"),
("supra","HQ","N9","SUP","The cover flies off and the gold Supra is there. The headlamps come on. He spreads his arms, then stands beside it with a grin.","Low arc around the front corner of the car.","Bright, warm, gold reflections.","The car's movement continues on the map.","Cloth, lamp click, engine start.","badges, plates, speed figures, engine details"),
("map","MAP","","SUP","A gold dashed line runs from a red pin marked JAPAN to a blue pin marked BRITAIN with a small gold car on it. The arrival pin bounces.","Flies above the car the whole way.","Warm lamp on paper.","The bounce of the pin becomes the thud in court.","Air move, small thud.","a claimed shipping route: the line only means from Japan to Britain"),
("court","CRT","N9","","He stands in the dock, hands on the rail, and looks from side to side. The bench is empty.","Full view, short push.","Dusty window light.","Cut to black floor.","Low thud with a little echo.","judge, police, handcuffs, evidence, sentence, speed, the motorway"),
("teaser","VOID","","SUP","The gold Supra waits in the dark, seen from the front. On the last words its headlamps come on and PART 2 lights up above it.","Very slow push towards the car.","Warm from the left, blue from the right, then the headlamps.","Ends on the last word. No outro.","Lamp clunk, low idle.","road, police lights, crash, a speedometer")]
S={x[0]:x for x in S};assert list(S)==list(M.K)
def said(a,b):
    r=[]
    for x in M.W:
        if a-.04<=x[0]<b-.04: r.append(x[1])
    return " ".join(r)
def prompt(n):
    _,e,c,v,act,cam,light,_,_,no=S[n];p=[STYLE,FORMAT,"Place: "+EN[e]+"."]
    if n=="double": p[2]="Place: a cutaway set of two rooms side by side. Left: "+EN["TRD"]+". Right: "+EN["TRN"]+"."
    if c: p.append("Characters: "+"; ".join(CH[k] for k in c.split())+".")
    if v: p.append("Vehicle: "+VE[v]+".")
    p+=["Action, "+s1(M.dur(n))+" seconds: "+act,"Camera: "+cam,"Light: "+light,"Continuity: same face, hair, oil smear, clothes and room as in the reference images; movement continuous from first to last frame, nobody frozen.",NEVER+" Also not: "+no+"."]
    if n in TEXT: p.append("Leave clean space for the words "+TEXT[n]+"; add them in the edit, never let the generator write them.")
    return " ".join(p)
TEXT={"open":"SECRET and RESIGNATION","name":"TOP SECRET and 1991","gtr":"BOOKED and BRITISH MAGAZINE 1998","map":"JAPAN and BRITAIN","teaser":"PART 2"}
CAPS=M.captions();shotcap=lambda n:" / ".join(c[2] or "(in the picture)" for c in CAPS if M.K[n][0]/30-.04<=c[0]<M.K[n][1]/30-.04)
stampsin=lambda n:", ".join(s for s,a,b in M.STAMPS if min(b,M.K[n][1]/30)-max(a,M.K[n][0]/30)>.25) or "none"
def build(final):
    d=Document();d.styles["Normal"].font.size=Pt(10.5);h=d.add_heading;p=lambda t,st=None:d.add_paragraph(t,style=st)
    def table(head,rows):
        t=d.add_table(rows=1,cols=len(head));t.style="Table Grid"
        for c,x in zip(t.rows[0].cells,head): c.text="";c.paragraphs[0].add_run(x).bold=True
        for r in rows:
            for c,x in zip(t.add_row().cells,r): c.text=str(x)
        d.add_paragraph()
    h("Part 1 production package: The Secret Two Men Kept",1)
    p(f"Final version, 25 December 2026. Running time {T:.1f} seconds, {len(' '.join(x[1] for x in M.W).split())} spoken words, 25 shots. This package describes the film as it was rendered; times come from the edit itself.")
    h("1. Final corrected narration",2)
    LINES=M.LINES;g=lambda *k:" ".join(" ".join(w for _,w in l["words"]) for l in LINES if l["shot"] in k).replace("nineteen ninety-one","1991")
    for k in [("hook","tells"),("farm","stuck"),("school","end1"),("trust","stop"),("quit","deal"),("double","dark"),("name","co"),("bridge","court"),("end",)]: p(g(*k))
    h("What changed since the version you approved",3)
    for x in ["Forklift: \u201cHe says he even used a forklift to help lift the engine.\u201d","Help: \u201ca local Toyota dealership manager helps him out.\u201d","The deal is a summary, not a quoted conversation: \u201cThe deal? Finish handing over your work, keep tuning cars on your own time, and tell nobody else.\u201d","Attribution in the opening: \u201cThat's how Kazuhiko Nagata tells the story. The catch? Nobody else at work could know.\u201d"]: p(x,"List Bullet")
    p(f"Nothing else in the narration was changed. The added words make the film about two seconds longer than before.")
    h("2. Synchronization transcript",2)
    rows=[]
    import re
    i=0;W=M.W
    while i<len(W):
        j=i
        while j+1<len(W) and not re.search(r"[.?:]$",W[j][1]) and W[j+1][2]==W[j][2]: j+=1
        end=W[j+1][0] if j+1<len(W) and W[j+1][2]==W[j][2] else W[j][2];rows.append((s1(W[i][0]),s1(end)," ".join(x[1] for x in W[i:j+1]).replace("nineteen ninety-one","1991")));i=j+1
    table(["Start (s)","End (s)","Words"],rows);p("The subtitle file delivered with the film holds the same timing in shorter lines.")
    h("3. Shot-by-shot storyboard",2)
    for i,n in enumerate(M.K):
        a,b=M.K[n][0]/30,M.K[n][1]/30;_,e,c,v,act,cam,light,out,snd,no=S[n];h(f"Shot {i+1:02d}, {n}: {s1(a)} to {s1(b)} s",3)
        table(["What","Detail"],[("Narration",said(a,b).replace("nineteen ninety-one","1991") or "(pause)"),("Scene",EN[e] if n!="double" else "The workshop by day and the same workshop by night, side by side"),("Action",act),("Camera",cam),("Transition out",out),("Captions",shotcap(n) or "none"),("Stamp",stampsin(n)),("Sound",snd)])
    h("4. Character reference prompts",2);p("Make these first, on a plain background, front, three-quarter and side view, and use them as reference images for every scene. The character sheet delivered with the film shows the designs already used.")
    for t,k,note in CHREF:
        h(t,3);p(note)
        for q in k.split(): p(STYLE+" Character sheet, full figure, front, three-quarter and side view, neutral pose, plain light background: "+CH[q]+". "+NEVER,"List Bullet")
    h("5. Environment and vehicle reference prompts",2)
    for t,k,note in ENREF: h(t,3);p(note);p(STYLE+" Empty set, no people, eye-level view, vertical 9:16: "+EN[k]+". "+NEVER,"List Bullet")
    p("The Mitsubishi and the gold Supra:")
    for t,k,note in VEREF: h(t,3);p(note);p(STYLE+" Vehicle sheet, front three-quarter, side and rear view, plain light background: "+VE[k]+". "+NEVER,"List Bullet")
    h("6. Scene-generation prompts, one per shot",2);p("Each prompt is complete and can be pasted on its own. The film delivered here was not made with a video generator: it was built and rendered shot by shot in our own 3D cartoon engine. These prompts are for remaking or extending any shot elsewhere.")
    for i,n in enumerate(M.K): h(f"Prompt {i+1:02d}, {n}",3);p(prompt(n))
    h("7. Motion plan",2)
    for x in ["The first six seconds are one unbroken take: letter, the two men, SECRET, Nagata. No cut before the viewer knows what the story is about.","Every camera move has a reason: it follows an object (letter, engine, car), a look, or a reveal. When somebody acts, the camera only creeps.","Three transitions carry the story. Gate to dealership is a match cut: same place in the picture, same size, new uniform. Day to night is one move through a wall. TOP SECRET to 1991 is one shot in which the shutter opens.","Every character has a new small action about every second: eyes first, then the head, then the hands. No mouth is synced to words, because nobody's real words are being quoted.","Lamps tell the emotional story: they come on when he is allowed to build (farm, night, 1991) and go off when he is not (stop, know).","Changing the picture: 25 shots in "+f"{T:.1f} seconds, about {25/T*60:.0f} cuts a minute, never two in the first six seconds."]: p(x,"List Bullet")
    h("8. Editing blueprint",2);table(["Section","Time (s)","Pace","Music"],[(a,f"{s1(M.at(b))} to {s1(M.at(c) if c else T)}",q,m) for a,b,c,q,m in [("The secret","open","farm","One long take, one follow-up","Low and sparse, a tick like a clock"),("Farm and first car","farm","school","Three shots of 3 to 4 s","Light plucked melody"),("School, dealership","school","trust","Fast, one pause at the gate","Melody, then the beat starts"),("Trust, day and night","trust","notice","Boxes on the beat, then lamps out","Machine beat, then silence at the third lamp"),("The deal","notice","double","Slow three-shot, then three quick beats","Low, then tense pulse"),("Double life and the name","double","gtr","Slide through the wall, dark, big reveal","Beat, dark, silence before TOP SECRET, then wide"),("Britain","gtr","teaser","Four short shots","Light, then wide, then silence for the court"),("Part 2","teaser",None,"One slow push","A single low chord")]])
    for x in ["Captions: one or two words at a time, white with a dark outline, at 70 percent of the height. Gold and larger for FORKLIFT, TRUST, BY DAY, BY NIGHT, 1991 and GOLD SUPRA. SECRET, TOP SECRET and PART 2 are not captions: they light up inside the picture.","Stamps, top left: "+"; ".join(f"{s} {a:.1f} to {b:.1f} s" for s,a,b in M.STAMPS)+".","Sound: "+final["mix"]+" Both step back a little more under every word. Effects sit on visible events only.","The gold Supra has a real engine recording: a Nissan Skyline GT-R R34, the same type of engine (RB26) as the 1998 car, not Nagata's own. It is by Matteo Torrisi Officina Del Pilota, listed as CC BY on Wikimedia Commons, and the credit in the description must stay. Music, the other cars and all other effects are synthesised.","The film ends on the last word. No outro, no request to subscribe."]: p(x,"List Bullet")
    h("9. Final quality-control checklist",2);p("Checked on the finished file.");table(["Check","Result"],final["qc"])
    h("Choices of ours you should know about",3)
    for x in ["The colour and exact shape of the Mitsubishi are ours. The sources disagree on the car's details and none gives a colour.","The clothes, rooms and faces are reenactment. The two senior people are unnamed in the sources, so their faces stay in shadow.","The magazine on screen says only BRITISH MAGAZINE 1998. We do not show its real cover.","The line on the map means from Japan to Britain. It is not a shipping route.","Still open: we have not found Trust's own version of the story, a British court record or a newspaper from November 1998. Part 1 does not depend on them. Part 2 will."]: p(x,"List Bullet")
    d.save(M.OUT/"package.docx");(M.OUT/"part1_prompts.md").write_text("# Part 1: scene prompts\n\n"+"\n\n".join(f"## {i+1:02d} {n} ({s1(M.K[n][0]/30)} to {s1(M.K[n][1]/30)} s)\n\n{prompt(n)}" for i,n in enumerate(M.K))+"\n")
if __name__=="__main__":
    import json,pathlib;f=M.OUT/"final.json";build(json.load(open(f)) if f.exists() else {"mix":"(measured after the render)","qc":[("Pending","")]})
