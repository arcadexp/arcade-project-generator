import io, os, random, string, zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fastapi import HTTPException

BASE = Path(__file__).parent
TEMPLATE = BASE / "master_template.docx"
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BENGALI_NAMES = ["Arpita","Soham","Moumita","Anik","Srija","Ritwik","Puja","Ayan","Riya","Subhajit","Tania","Debjit","Sneha","Sourav"]
CITIES = ["Kolkata","Howrah","Durgapur","Siliguri","Asansol","Bhubaneswar","Patna","Ranchi","Guwahati","Delhi"]

def _font(size, mono=False, bold=False):
    name = ("DejaVuSansMono" if mono else "DejaVuSans") + ("-Bold" if bold else "") + ".ttf"
    path = Path(FONT_DIR) / name
    if not path.exists(): path = Path(FONT_DIR) / "DejaVuSans.ttf"
    return ImageFont.truetype(str(path), size)

def _editor(lines, size):
    w,h=size; im=Image.new("RGBA",size,(250,250,250,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,31),fill=(238,241,245,255)); d.text((12,8),"●  main.py  ›",font=_font(14),fill=(75,85,99,255))
    fs=max(12,min(21,int((h-51)/(len(lines)+.5)))); f=_font(fs,True); step=int(fs*1.35)
    for i,line in enumerate(lines):
        y=43+i*step
        if y+step>h: break
        d.text((12,y),str(i+1).rjust(2),font=_font(fs),fill=(120,135,150,255))
        col=(35,45,55,255)
        if line.strip().startswith("#"): col=(35,145,55,255)
        elif any(k in line for k in ["input","print","if ","else","for ","range","CREATE","INSERT","SELECT"]): col=(150,65,45,255)
        d.text((47,y),line,font=f,fill=col)
    return im

def _console(lines,size):
    w,h=size; im=Image.new("RGBA",size,(255,255,255,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,30),fill=(245,247,249,255)); d.text((12,8),"◉ Console     ▣ I/O     ✦ AI Agent",font=_font(13),fill=(80,90,100,255))
    fs=max(14,min(23,int((h-42)/(len(lines)+.7)))); f=_font(fs,True); y=42
    for line in lines:
        d.text((12,y),line,font=f,fill=(25,25,25,255)); y+=int(fs*1.45)
        if y>h-fs: break
    return im

def _sql_table(records,size):
    w,h=size; im=Image.new("RGBA",size,(255,255,255,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,32),fill=(245,247,249,255)); d.text((12,9),"Output",font=_font(14,bold=True),fill=(75,85,100,255))
    headers=["Roll_No","Name","Age","City","Marks"]; cols=[int(w*.14),int(w*.23),int(w*.13),int(w*.27),int(w*.23)]
    x0=12; y0=48; rh=max(30,int((h-62)/6)); x=x0
    for j,v in enumerate(headers):
        d.rectangle((x,y0,x+cols[j],y0+rh),fill=(239,243,248,255),outline=(205,215,225,255))
        d.text((x+5,y0+8),v,font=_font(max(10,min(15,rh//2)),bold=True),fill=(50,60,75,255)); x+=cols[j]
    for i,row in enumerate(records):
        x=x0; y=y0+(i+1)*rh
        for j,v in enumerate(row):
            d.rectangle((x,y,x+cols[j],y+rh),fill=(255,255,255,255),outline=(215,222,230,255))
            txt=str(v); f=_font(max(9,min(14,rh//2)))
            while d.textbbox((0,0),txt,font=f)[2]>cols[j]-10 and len(txt)>3: txt=txt[:-1]
            d.text((x+5,y+8),txt,font=f,fill=(50,60,70,255)); x+=cols[j]
    return im

def generate_docx(first,last,outpath):
    rng=random.SystemRandom()
    nums=rng.sample(range(10,100),3); ch=rng.choice(string.ascii_uppercase)
    radius=rng.choice([2,3,4,5,6,7,8,9]); fahrenheit=rng.randint(50,100)
    start=rng.randint(1,15); end=rng.randint(start+8,start+22)
    q1c=["#Question 1",f'name="{first}"',f'title="{last}"','fname=name+" "+title','print("My name is: ",fname)']
    q1o=[f"My name is: {first} {last}"]
    a,b,c=nums; largest=max(nums)
    q2c=["#Question 2",f'a=int(input("Enter your First number: "))  # {a}',f'b=int(input("Enter your Second number: "))  # {b}',f'c=int(input("Enter your Third number: "))  # {c}',"if(a>b):","    if(a>c):",'        print(a,"is Largest!")',"    else:",'        print(c,"is Largest!")',"else:","    if(b>c):",'        print(b,"is Largest!")',"    else:",'        print(c,"is Largest!")']
    q2o=[f"Enter your First number: {a}",f"Enter your Second number: {b}",f"Enter your Third number: {c}",f"{largest} is Largest!"]
    q3c=["#Question 3",f'c = "{ch}"','if c in "AEIOUaeiou":','    print(c, "is a Vowel!")',"else:",'    print(c, "is a Consonant!")']
    q3o=[f"Enter a character: {ch}",f'{ch} is a {"Vowel" if ch in "AEIOU" else "Consonant"}!']
    pi=3.1415926; area=pi*radius*radius; circ=2*pi*radius
    q4c=["#Question 4",f"r=float({radius})  # Enter the Radius",f"pi={pi}","","area=pi*r*r","circumference=2*pi*r",'','print("The Area of Circle is: ",area)','print("The Circumference of Circle is: ",circumference)']
    q4o=[f"Enter the Radius: {radius}",f"The Area of Circle is:  {area}",f"The Circumference of Circle is:  {circ}"]
    cel=(fahrenheit-32)*5/9
    q5c=["#Question 5",f"f=float({fahrenheit})  # Enter your Fahrenheit value","c=(f-32)*5/9",'print("The Celcius Value is: ",c)']
    q5o=[f"Enter your Farenheit value: {fahrenheit}",f"The Celcius Value is: {cel}"]
    even=list(range(start if start%2==0 else start+1,end+1,2))
    q8c=["#Question 8",f"s=int({start})  # Enter your Starting Number",f"e=int({end})  # Enter your Ending Number","",'print(\"The Even Numbers are:\")',"for i in range(s,e+1):","    if i%2==0:",'        print(i,end=", ")']
    q8o=[f"Enter your Starting Number: {start}",f"Enter your Ending Number: {end}","The Even Numbers are:",", ".join(map(str,even))]
    names=rng.sample([n for n in BENGALI_NAMES if n.lower() != first.lower()],4); records=[[1,first,rng.randint(18,24),rng.choice(CITIES),rng.randint(65,98)]]
    used={records[0][3]}
    for i,n in enumerate(names,2):
        city=rng.choice([v for v in CITIES if v not in used] or CITIES); used.add(city)
        records.append([i,n,rng.randint(18,24),city,rng.randint(60,99)])
    sql=["CREATE TABLE Student (","    Roll_No INT,","    Name VARCHAR(50),","    Age INT,","    City VARCHAR(50),","    Marks INT"," );","","INSERT INTO Student VALUES"]
    sql += [f"({r[0]}, '{r[1]}', {r[2]}, '{r[3]}', {r[4]})"+("," if i<4 else ";") for i,r in enumerate(records)]
    sql += ["","SELECT * FROM Student;"]
    images={
      "word/media/image1.png":_editor(q1c,(919,369)), "word/media/image2.png":_console(q1o,(949,352)),
      "word/media/image3.png":_editor(q2c,(935,789)), "word/media/image4.png":_console(q2o,(941,288)),
      "word/media/image5.png":_editor(q3c,(929,512)), "word/media/image6.png":_console(q3o,(941,309)),
      "word/media/image7.png":_editor(q4c,(1363,768)), "word/media/image8.png":_console(q4o,(975,485)),
      "word/media/image9.png":_editor(q5c,(1148,670)), "word/media/image10.png":_console(q5o,(930,556)),
      "word/media/image15.png":_editor(q8c,(1121,594)), "word/media/image16.png":_console(q8o,(929,405)),
      "word/media/image17.png":_editor(sql,(847,499)), "word/media/image18.png":_sql_table(records,(929,311))}
    with zipfile.ZipFile(TEMPLATE) as zin, zipfile.ZipFile(outpath,"w",zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data=zin.read(item.filename)
            if item.filename in images:
                b=io.BytesIO(); images[item.filename].save(b,format="PNG"); data=b.getvalue()
            zout.writestr(item,data)
    return {"records":records,"random_values":{"largest_numbers":nums,"character":ch,"radius":radius,"fahrenheit":fahrenheit,"range":[start,end]}}
