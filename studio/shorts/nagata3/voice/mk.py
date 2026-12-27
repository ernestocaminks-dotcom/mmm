"""The script of part 3, line by line, for voice.py. Nobody changes a word here without Ernesto's yes.
The voice reads the same words; 'say' only helps it to pronounce them. python mk.py > s.json is written next to where you run it."""
import json
L=[
("hits","This man hits 222 miles an hour in a V12 Supra.",.10),
("sorry","Then, Option magazine reports, he tells his crew sorry, again and again.",.15),
("who","This is Smokey Nagata, once arrested after a British motorway run.",.08),
("italy","This time, he's on a test track in Italy.",.12),
("century","That V12 comes from a Toyota limousine, the Century.",.06),
("turbos","Plus two turbos.",.12),
("rad","Option says heat is already a worry, so they add a second radiator.",.12),
("heat","Past 217 miles an hour, Option reports, the engine overheats.",.10),
("water","He says the water jumps to 107 Celsius.",.10),
("five","He keeps trying. Option lists five runs, every one past 217.",.22),
("what","So what's he sorry for?",.35),
("target","Missing his target: 236, Option reports.",.18),
("more","He says he suspects more than heat. And he promises to try again.",.15),
("gtr","In 2013, his company returns with a GT-R. Option calls it his revenge match.",.10),
("hits2","It hits 234. Faster than the Supra. Still under that old target.",.22),
("wants","In 2020, Top Gear reported he wants 249 miles an hour.",.15),
("none","We found no verified record of Nagata reaching it in his own GT-R.",.12),
("end","If he does, we'll check it, then tell it here.",.20),
("will","So, will he?",0)]
SAY={"222":"two hundred twenty-two","V12":"V twelve","217":"two seventeen","107 Celsius":"one hundred and seven Celsius","236":"two thirty-six","234":"two thirty-four","249":"two forty-nine","2013":"twenty thirteen","2020":"twenty twenty","GT-R":"G T R","Supra":"Sooprah","Option lists":"Option, lists","It hits 234":"It, hits 234","track in Italy":"track, in Italy"}
FIX={"ˈɪɾəli":"ˈɪtəli"}   # a clear t: with the soft one "Italy" was heard as "early"
json.dump({"en":{"voice":"am_puck","speed":1.18,"say":SAY,"fix":FIX,"lines":L}},open("s.json","w"))
print(sum(len(l[1].split()) for l in L),"words",sum(l[2] for l in L),"s of air")
