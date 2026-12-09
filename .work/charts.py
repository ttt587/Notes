from PIL import Image, ImageDraw, ImageFont
import pathlib
out=pathlib.Path(r"C:\Users\zxdyx\Desktop\github\Notes\.work\charts"); out.mkdir(exist_ok=True)
FONT=r"C:\Windows\Fonts\msyh.ttc"
def font(s): return ImageFont.truetype(FONT,s)
def hbar(items, xlabel, color, path, label_w=760, value_w=150, bar_h=66, gap=42, label_size=42, value_size=36):
    n=len(items); width=1900; top=46; bottom=120
    h=top+n*(bar_h+gap)+bottom
    img=Image.new("RGB",(width,h),"white"); d=ImageDraw.Draw(img)
    lf,vf=font(label_size),font(value_size); maxv=max(v for _,v in items)
    x0=label_w; x1=width-value_w-40; pw=x1-x0
    d.line([(x0,top-8),(x1,top-8)],fill="#999999",width=2)
    for i,(lab,v) in enumerate(items):
        y=top+i*(bar_h+gap); lw=d.textlength(lab,font=lf)
        d.text((x0-24-lw,y+bar_h/2-25),lab,fill="#333333",font=lf)
        w=max(4,pw*v/maxv); d.rectangle([x0,y,x0+w,y+bar_h],fill=color)
        d.text((x0+w+18,y+bar_h/2-22),str(v),fill="#333333",font=vf)
    xl=d.textlength(xlabel,font=lf); d.text(((x0+x1)/2-xl/2,h-72),xlabel,fill="#333333",font=lf)
    img.save(path,dpi=(220,220))
# package LOC
pk=[("data（5 个文件）",1082),("gtask.data（6 个文件）",1571),("gtask.exception（2 个文件）",66),("gtask.remote（4 个文件）",1674),("model（2 个文件）",621),("tool（7 个文件）",1176),("ui（14 个文件）",4526),("widget（3 个文件）",239)]
hbar(sorted(pk,key=lambda x:x[1]),"物理代码行数（含注释与空行）","#4C78A8",out/"fig1_packages.png")
# PMD rulesets
rs=[("Code Style",2409),("Documentation",886),("Design",386),("Best Practices",217),("Error Prone",111),("Performance",38),("Multithreading",17)]
hbar(sorted(rs,key=lambda x:x[1]),"问题数","#E45756",out/"fig2_pmd_rulesets.png")
# Lint categories
lc=[("国际化：双向文本",34),("无障碍",29),("性能",27),("正确性",20),("可用性：排版",15),("正确性：消息",3),("可用性",2),("国际化",2),("可用性：图标",1)]
hbar(sorted(lc,key=lambda x:x[1]),"问题数","#54A24B",out/"fig3_lint.png",label_w=820)
print("charts ok")
