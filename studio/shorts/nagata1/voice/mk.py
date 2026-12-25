import json
L=[
("hook","This man tried to quit his job, so his bosses offered him a secret.",.12),
("tells","That's how Kazuhiko Nagata tells the story. The catch? Nobody else at work could know.",.12),
("farm","On his family's farm, he's bringing a scrapyard Mitsubishi back to life. He says he even used a forklift to help lift the engine.",.08),
("stuck","When he gets stuck, a local Toyota dealership manager helps him out.",.06),
("school","Then he drives it to school. He's too young to drive.",.15),
("end1","By his own account, that ended his time at school. Next, he's a mechanic at a Toyota dealership.",.12),
("trust","Years later, he joins Trust, the tuning company behind GReddy. And packs mufflers into boxes.",.12),
("stop","So he tunes cars after hours. Until, he says, the company puts a stop to it.",.08),
("quit","He hands in his notice.",.28),
("deal","And in his telling, two senior people cut him a deal. The deal? Finish handing over your work, keep tuning cars on your own time, and tell nobody else.",.12),
("double","So by day, he works for Trust. By night, he builds cars he can't talk about.",.12),
("dark","Only those two know. Everyone else is kept in the dark. And that, he says, is where the name came from.",.35),
("name","Top Secret.",.25),
("co","In nineteen ninety-one, the secret becomes a company.",.12),
("bridge","Seven years later, a British magazine wants his GT-R. It's already booked. So he sends a gold Supra instead.",.1),
("court","That decision takes him from his workshop to a British courtroom.",.12),
("end","And what happened on the motorway in between? That's part two.",0)]
json.dump({"en":{"voice":"am_puck","speed":1.18,"say":{"GReddy":"Greddy","Kazuhiko":"Kahzoo-heeko","GT-R":"G T R"},"lines":L}},open("s.json","w"))
print(sum(len(l[1].split()) for l in L), sum(l[2] for l in L))
