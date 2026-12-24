"""Finish the channel pictures: python brand.py <avatar.png> <banner.png> <out folder>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter
A,B,O=sys.argv[1:4];O=Path(O);O.mkdir(parents=True,exist_ok=True);F=str(Path(__file__).parents[2]/"assets/ArchivoBlack-Regular.ttf")
a=Image.open(A).convert("RGB").resize((1080,1080),Image.LANCZOS);a.save(O/"otto_profile.png")
k=600;c=a.resize((k,k),Image.LANCZOS).convert("RGBA");m=Image.new("L",(k,k));ImageDraw.Draw(m).ellipse((4,4,k-4,k-4),fill=255);c.putalpha(m);c.resize((150,150),Image.LANCZOS).save(O/"otto_watermark_150.png")
b=Image.open(B).convert("RGB").transpose(Image.FLIP_LEFT_RIGHT).resize((2560,1440),Image.LANCZOS)
sh=Image.new("RGBA",b.size);t=Image.new("RGBA",b.size);ds,dt=ImageDraw.Draw(sh),ImageDraw.Draw(t);x=530
for s,y,z,col in(("OTTO",532,150,"#ffc81e"),("DID WHAT?",676,118,"#ffffff"),("TRUE STORIES THAT SOUND FAKE",822,42,"#ffffff")):
    f=ImageFont.truetype(F,z);w=max(5,z//11);ds.text((x+8,y+10),s,font=f,fill=(0,0,0,170),stroke_width=w,stroke_fill=(0,0,0,170));dt.text((x,y),s,font=f,fill=col,stroke_width=w,stroke_fill="#14121c")
b=ImageEnhance.Color(b).enhance(1.2).convert("RGBA");b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)));b.alpha_composite(t);b=b.convert("RGB");b.save(O/"otto_banner_youtube.jpg",quality=95,subsampling=0)
# how each screen crops it, to check
g=Image.new("RGB",(1280,1060),"#fff");g.paste(b.resize((1280,720)),(0,0));g.paste(b.crop((507,508,2053,932)).resize((1000,274)),(0,740))
for i,z in enumerate((200,64,36)):
    q=a.resize((z,z),Image.LANCZOS);mm=Image.new("L",(z*4,z*4));ImageDraw.Draw(mm).ellipse((0,0,z*4,z*4),fill=255);g.paste(q,(1030+(0,0,90)[i],740+(0,215,225)[i]),mm.resize((z,z)))
g.save(sys.argv[4] if len(sys.argv)>4 else O/"check.png")
