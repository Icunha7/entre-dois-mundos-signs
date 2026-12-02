from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

signs = [
("town/welcome-illinois-town","WELCOME TO","ILLINOIS TOWN","HOME OF THE COYOTES","green"),
("town/main-street","","MAIN STREET","","green"),
("forests/north-woods","FOREST SERVICE","NORTH WOODS","HUNTING - FISHING - HIKING","brown"),
("forests/winter-pines","FOREST SERVICE","WINTER PINES","WINTER RECREATION AREA","brown"),
("services/alpine-ridge","WELCOME TO","ALPINE RIDGE","SKI RESORT","blue"),
("highways/frozen-highway","ILLINOIS ROUTE 05","FROZEN HIGHWAY","WINTER PINES - ALPINE RIDGE","green"),
("services/fuel-food","HIGHWAY SERVICES","FUEL / FOOD","","blue"),
("services/route-66-diner","ROADSIDE DINING","ROUTE 66 DINER","FOOD - COFFEE","blue"),
("services/illinois-fuel-market","HIGHWAY SERVICES","ILLINOIS FUEL & MARKET","FUEL - FOOD","blue"),
("services/frozen-highway-fuel-stop","HIGHWAY SERVICES","FROZEN HIGHWAY","FUEL STOP","blue"),
]
for name in ["Cunha's Ranch","Blackwood Ranch","Oak Valley Farm","Silver Creek Ranch","Maple Farm","Willow Creek Farm","Old Miller Farm","Green Acres","Red Oak Farm","Pine Hollow Ranch","Cedar Creek Farm","Meadowbrook Farm"]:
    signs.append(("ranches/"+name.lower().replace("'","").replace(" ","-"),"PRIVATE PROPERTY",name.upper(),"","ranch"))
colors={"green":("#196444","#ffffff"),"brown":("#60452e","#efdfbc"),"blue":("#245b96","#ffffff"),"ranch":("#38332a","#eddbb7")}
fontdir=Path("/usr/share/fonts/truetype/dejavu")
for path,top,main,bottom,style in signs:
    bg,fg=colors[style]
    im=Image.new("RGBA",(1024,512),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,1023,511),radius=22,fill=bg)
    d.rounded_rectangle((22,22,1001,489),radius=12,outline=fg,width=7)
    def label(t,y,size,bold=False):
        if not t:return
        while True:
            f=ImageFont.truetype(str(fontdir/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")),size)
            if d.textlength(t,font=f)<=920:break
            size-=2
        d.text((512,y),t,font=f,fill=fg,anchor="mm")
    label(top,110,44)
    label(main,256,100,True)
    if bottom:
        d.line((100,335,924,335),fill=fg,width=3)
        label(bottom,402,38)
    out=Path(path+".png");out.parent.mkdir(parents=True,exist_ok=True);im.save(out)
print(f"Generated {len(signs)} PNG signs")
