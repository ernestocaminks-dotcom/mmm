"""Part 2, script package (draft, nothing animated): python package.py -> out/part2.docx"""
import pathlib
from docx import Document
from docx.shared import Pt
H=pathlib.Path(__file__).resolve().parent
MF="motor-fan.jp/article/157447";MP="Max Power, forum transcription";TG="Top Gear, 20 Aug 2020"
# narration, picture, camera, text on screen (stamp), sound
R=[
("This Supra's own display showed 192 miles an hour. The court heard 130.","Dashboard display in the dark, the recall button is pressed, 310 km/h lights up. The number rolls over into 130 on a sheet of court paper.","Macro on the display, one move into the paper","192 MPH / 130 MPH. Stamp: REPORTED","Button click, hum, one paper hit"),
("November 1998. A British magazine called Max Power has Smokey Nagata and his gold Supra in England. He says going really fast was their idea.","Gold Supra under show lights, photographers. Then the same car alone on a wet black road.","Orbit, then cut to low front","NOVEMBER 1998. Stamp: HIS WORDS","Crowd, then silence"),
("The road is the A1(M). This stretch had opened only the month before.","Map line from London north, four empty lanes roll out like a carpet.","Flies up the road","A1(M). Stamp: ON RECORD","Tarmac hiss"),
("It's about four in the morning, close to freezing. The target is 200.","Breath in the cold, frost on a sign with no name, a needle gauge with 200 marked in gold.","Push on the gauge","TARGET: 200","Wind, idle"),
("On one run, the engine runs too lean. On another, the bonnet starts lifting. So they tape it down, and he goes again.","The engine coughs. The bonnet shakes at the edge. Hands stretch silver tape over gold paint. Taillights shrink.","Three fast close shots, then a long lens","TAPE. Stamp: REPORTED","Misfire, rattle, tape rip, engine pulling away"),
("How fast? Reports say 192, 194, 197. He remembers more. Nobody can prove 200.","Three numbers flip like a scoreboard, the 200 stays dark.","Locked, slow push","192 / 194 / 197 / 200? Stamp: DISPUTED","Flip board, music stops"),
("Then, blue lights. Three police cars. He's arrested, and he says he drove to the station with a policewoman in the passenger seat.","Mirror fills with blue. Three cars close in. Gold Supra at walking pace, officer in the passenger seat, both looking straight ahead.","Mirror close-up, high shot, two-shot through the windscreen","THREE POLICE CARS. Stamp: HIS WORDS on the drive","Sirens far off, then a very quiet car"),
("In a freezing cell, waiting for an interpreter, he pictures years in prison.","Small concrete room, one window, he sits in his jacket. A tiny workshop sign on the wall fades from view: his own picture of losing the company.","Slow pull back","Stamp: HIS WORDS","Door, silence"),
("Police have the tape from the car. He says it recorded more than 300 kilometres an hour, but the Japanese format wouldn't easily play in Britain.","A tape is held in front of a machine it doesn't suit. Snow on the screen.","From tape to screen","THE TAPE. Stamp: HIS WORDS","Tape click, static"),
("That afternoon, the magazine reports, the court hears 130. A hundred and ninety pounds, and 28 days off the road.","Courtroom from part 1. The paper from the opening lands on the rail: 130. A calendar tears 28 pages.","The same angle as the end of part 1, then push","\u00a3190 / 28 DAYS. Stamp: REPORTED","Paper hit from the opening, page flutter"),
("You may have heard ten years. He once said that too. The court report says 28 days.","10 YEARS is stamped, then crossed out by hand. 28 DAYS stays.","Locked","Stamp: DISPUTED","Pen stroke"),
("Today he calls it morally wrong.","He looks at the dark car, does not smile.","Slow push","Stamp: HIS WORDS","Music out"),
("Ten years later, he goes after a bigger number, on a test track. It ends with an apology. That's part three.","A V12-shaped shadow under a cover, a huge ring of tarmac from above, a temperature needle climbing.","Rise to a top view of the ring","PART 3","Low engine note, stops on the last word")]
WORDS=sum(len(r[0].split()) for r in R)
def main():
    d=Document();d.styles["Normal"].font.size=Pt(10.5);h=d.add_heading;p=lambda t,s=None:d.add_paragraph(t,style=s)
    def table(head,rows):
        t=d.add_table(rows=1,cols=len(head));t.style="Table Grid"
        for c,x in zip(t.rows[0].cells,head): c.text="";c.paragraphs[0].add_run(x).bold=True
        for r in rows:
            for c,x in zip(t.add_row().cells,r): c.text=str(x)
        d.add_paragraph()
    h("Part 2 draft: What the Court Never Heard",1);p(f"Script draft, 25 December 2026. Nothing is recorded or animated. It waits for your reaction to part 1. {WORDS} words, about {WORDS/3.55:.0f} seconds at the pace of part 1.")
    h("Narration",2)
    for r in R: p(r[0])
    h("Animation and editing blueprint",2);t=0;rows=[]
    for n,v,c,x,s in R: u=len(n.split())/3.55;rows.append((f"{t:.1f} to {t+u:.1f}",n,v,c,x,s));t+=u
    table(["Time (s)","Narration","Animated visual","Camera","On-screen text and stamp","Sound"],rows)
    p("New stamp: REPORTED, for what only the magazine's own report says. Max Power helped arrange the night, so its report is not neutral and should not carry ON RECORD.")
    h("Three titles",2)
    for x in ["His Supra Said 192. The Court Heard 130.","The Gold Supra and the Tape Police Couldn't Easily Play","Smokey Nagata's Night on the A1(M), Without the Myths"]: p(x,"List Number")
    p("First choice: number 1. It is the real contradiction in the story and it is short.")
    h("Description",2);p("November 1998: Japanese tuner Kazuhiko \u201cSmokey\u201d Nagata drives a gold Supra on a new stretch of the A1(M) in England. Three police cars, one seized tape and a court that heard a very different number. Part 2 of 3. Speeds differ between sources, and the often repeated ten-year ban does not match the magazine's court report. Animated reenactment.")
    p("#SmokeyNagata #Supra #JDM #TopSecret #CarHistory")
    h("Fact check",2)
    table(["Claim","Source","Standing"],[
    ("Display recall showed 310 km/h, which is 192.6 mph",MP,"Reported by the magazine; its own article turns it into 194"),
    ("Police told the court 130 mph",MP,"Reported. Top Gear gives 120 as the speed he admitted"),
    ("\u201cIt was Max Power's idea to go really fast\u201d",TG,"His words"),
    ("Road opened October 1998","UK Motorway Archive","On record; the exact day is not given"),
    ("About 4 am, close to freezing",f"{TG}; {MF}","Agree. Rain or frost is disputed, so the script says neither"),
    ("Lean engine on one run, bonnet lifting on another",TG,"Bonnet also in Max Power; the tape only there"),
    ("192, 194, 197",f"{MP}; {TG}; CAR, 18 Aug 2009; company history","Disputed. In the Option interview he remembers about 330 km/h, which is 205 mph"),
    ("Three police cars",f"{MF}; {MP}","Two sources agree"),
    ("Policewoman in the passenger seat, cold cell, fear of years in prison",MF,"His words. Top Gear also has him expecting prison"),
    ("Tape seized; format not easy to play",f"{MP}; {MF}","Seizure in both, format only his words"),
    ("\u00a3155 fine plus \u00a335 costs, 28 days",f"{MP}; {TG}; CAR","Money agrees in all three. 28 days: Max Power, CAR and Nagata in the Option interview"),
    ("Ten-year ban",TG,"Only there. In the Option interview he says 28 days himself"),
    ("Calls it morally wrong",TG,"His words"),
    ("Test track 2008, target 380, best 358.22 km/h, \u201cgomen nasai\u201d","Option report on the Top Secret site","Reported by the magazine")])
    h("What the extra search found",2)
    for x in ["No newspaper from November 1998, no police document and no court document. Three searches in English and one in Japanese on 25 December 2026 only led back to the sources we already have or to pages that repeat them.",
    "One useful gain from reading the full Japanese interview again: he says himself that the sentence was 28 days. That makes 28 days much safer than ten years, because it no longer rests on the magazine and one former employee alone.",
    "The best remaining places are paid or offline: the British Newspaper Archive, the Daily Mirror archive for 5 to 7 November 1998, the Peterborough Evening Telegraph, and a scan of the Max Power issue. If you or a viewer owns that issue, the court page is the one we need."]: p(x,"List Bullet")
    h("Open before we record",2)
    for x in ["The opening rests on a fan's transcription of the magazine. The word REPORTED keeps it honest, but a scan would be better.","The 130 and the 120 do not match. The script uses 130 because that is what the magazine says the police told the court.","The published Supra Short and its pinned comment repeat the ten-year ban. Part 2 corrects it aloud. I recommend changing the pinned comment as well."]: p(x,"List Bullet")
    h("Self-check",2)
    for x in ["No invented dialogue, thoughts or speed. What he thought in the cell is from his own interview.","Order kept: motorway, arrest, cell, court. The opening shows the contradiction first and then tells it in order.","The speed is not celebrated: nobody can prove 200, and his own words on it are included.","No one's English is used as a joke.","Weakest point: seven facts in the middle twenty seconds. If it feels crowded when read aloud, the line about the lean engine goes first."]: p(x,"List Bullet")
    d.save(H/"out/part2.docx");print(WORDS,WORDS/3.55)
main()
