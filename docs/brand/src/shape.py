import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
def shape(fontfile, text, track=0):
    data=open(fontfile,'rb').read(); face=hb.Face(data); font=hb.Font(face)
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font,buf,{})
    tt=TTFont(fontfile); gs=tt.getGlyphSet(); order=tt.getGlyphOrder(); upm=tt['head'].unitsPerEm
    pen=SVGPathPen(gs); x=0; glyphs=[]
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        name=order[info.codepoint]
        tp=TransformPen(pen,(1,0,0,-1,x+pos.x_offset,-pos.y_offset)); gs[name].draw(tp)
        bp=BoundsPen(gs); gs[name].draw(bp)
        glyphs.append((info.cluster,name,x+pos.x_offset,bp.bounds))
        x+=pos.x_advance+track
    allb=BoundsPen(gs)
    for c,n,gx,b in glyphs:
        gs[n].draw(TransformPen(allb,(1,0,0,1,gx,0)))
    xmin,ymin,xmax,ymax=allb.bounds
    return dict(d=pen.getCommands(),bbox=(xmin,-ymax,xmax,-ymin),glyphs=glyphs,upm=upm,adv=x)
