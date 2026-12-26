"""The locked script of part 2, line by line, for voice.py. Nobody changes a word here without Ernesto's yes.
The voice reads the same words; 'say' only helps it to pronounce them. python mk.py > s.json is written next to where you run it."""
import json
L=[
("display","This Supra's dashboard read 310 kilometres an hour, Max Power magazine says.",.10),
("court1","In court, police said 130 miles an hour, it reports.",.12),
("road","About four in the morning, on a British motorway.",.05),
("aim","Smokey Nagata is aiming for 200.",.10),
("idea","He says going really fast was the magazine's idea. The magazine says a film crew asked.",.10),
("lean","Reportedly, one run gives the engine too little fuel,",.02),
("bonnet","and on another the bonnet starts lifting.",.08),
("tape","It's taped down, the magazine says, and he goes again.",.12),
("score","Another report says 197. He remembers more. We found no proof of 200.",.35),
("cops","Then three police cars surround him, Option magazine reports. He's arrested.",.12),
("drive","And he drives himself to the station, he says, with a policewoman in the passenger seat.",.12),
("cam","Option says police seized a camera tape.",.79),
("over","He says it showed over 186 miles an hour.",.13),
("other","Other reports say a tape was hidden.",.96),
("cell","In a near-freezing cell, he says, he wondered how many years he'd get.",.15),
("court2","In court, police said they stopped him at 130, Max Power reports.",.08),
("before","It says the dashboard reading came first.",1.15),
("fine","The penalty? 190 pounds, with costs. And 28 days off the road.",.15),
("wrong","He has since called that drive morally wrong.",.30),
("track","Almost ten years after the arrest, he's on a test track, chasing a bigger number.",.10),
("sorry","By one report, that attempt ends with him apologising.",.12),
("end","What for? That's part three.",0)]
json.dump({"en":{"voice":"am_puck","speed":1.18,"say":{"dashboard read ":"dashboard red ","Then three":"Then, three","He has since":"He, has since","By one report":"Buy one report","310":"three hundred and ten","130 miles":"one thirty miles","at 130":"at one thirty","190 pounds":"one hundred ninety pounds","for 200":"for two hundred","of 200":"of two hundred","197":"one ninety-seven","186":"one hundred eighty-six","28":"twenty-eight","Supra's":"Sooprah's","lifting":"lifting"},"lines":L}},open("s.json","w"))
print(sum(len(l[1].split()) for l in L),"words",sum(l[2] for l in L),"s of air")
