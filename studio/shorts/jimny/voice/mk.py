"""The narration of the Jimny film, line by line, for voice.py. Locked in vault/Episodes/Jimny/Jimny Script.md: nobody changes a word here first.
'say' only helps the voice to pronounce. python mk.py writes s.json where you run it."""
import json
L=[
("ditch","This man drops his own car into a ditch so this tiny thing can drag it out.",.10),
("tells","That's how a Suzuki boss tells it.",.18),
("hope","Sadayoshi Ono's company, Hope, built this little four-wheel drive.",.08),
("badly","It's selling badly.",.15),
("boss","The boss, Osamu Suzuki, is back from America with a loss.",.08),
("sit","He says he was told: no need to work, just sit still.",.18),
("every","He thought every car was four-wheel drive, he says.",.06),
("wheels","They all had four wheels.",.18),
("fuji","By his own account, he doubted Ono's car could climb high up Mount Fuji, and stayed below in a hot spring.",.12),
("film","Then, he says, he saw it on film, creeping up like a cicada on a tree.",.18),
("buy","He got his company to buy the design.",.08),
("guess","As he tells it, his engineers expected about 150 sales a year, and he expected 300.",.10),
("month","A month.",.20),
("why","Why?",.12),
("snow","Mainly that ditch, he says: snow country was full of cars stuck like that.",.18),
("jimny","Reworked, it becomes the Suzuki Jimny.",.08),
("japan","In 1970, Japan buys nearly five thousand, not the 150 he says his engineers expected.",.10),
("paid","He says the Jimny paid back that American loss.",.18),
("mitsu","But specialist histories say Hope tried Mitsubishi first.",.06),
("passed","Mitsubishi passed.",.15),
("which","Which other hit car got turned down?",0)]
SAY={"150":"a hundred and fifty","about 150":"about a hundred and fifty","300":"three hundred","1970":"nineteen seventy","Jimny":"Jimmnee","Sadayoshi":"Sah-dah-yoh-shee","Ono":"Oh-no","Osamu":"Oh-sah-moo"}
json.dump({"en":{"voice":"am_puck","speed":1.18,"say":SAY,"fix":{},"lines":L}},open("s.json","w"))
print(sum(len(l[1].split()) for l in L),"words",sum(l[2] for l in L),"s of air")
