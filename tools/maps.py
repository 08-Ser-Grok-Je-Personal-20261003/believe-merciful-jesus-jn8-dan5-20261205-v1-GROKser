"""示意图：耶路撒冷（圣殿、橄榄山、汲沦溪）与前539年巴比伦—玛代—波斯。
非比例。文字只放在色块内，上下留白，缩到手机宽度时不互相叠压。"""
import html
def esc(s): return html.escape(s)
def lines(txt,x,y,lh=16,anchor='middle',cls='svgt',extra=''):
    parts=txt.split('\n')
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}" {extra}>'+''.join(
        f'<tspan x="{x}" dy="{0 if i==0 else lh}">{esc(p)}</tspan>' for i,p in enumerate(parts))+'</text>'
def card(x,y,w,h,title,body,fill,tc='#fff',fs=13,lh=16):
    y0=y+22
    t=f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-size="13" font-weight="800" fill="{tc}">{esc(title)}</text>'
    b=lines(body,x+w/2,y0+14,lh,'middle','',f'font-size="{fs}" font-weight="650" fill="{tc}"')
    return f'<g class="node"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="rgba(0,0,0,.12)"/>{t}{b}</g>'

def _stack(o, x, y, w, items, gap=12):
    """items: (h, title, body, fill). Returns y after the last card."""
    for h, title, body, fill in items:
        o.append(card(x, y, w, h, title, body, fill, fs=12.5, lh=16))
        y += h + gap
    return y

def jerusalem():
    """圣殿山、妇女院、汲沦溪、橄榄山。色块纵向排列，避免标注打架。"""
    W,H=360,1320
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：耶路撒冷圣殿、妇女院与银库、汲沦溪谷、橄榄山，以及清早从橄榄山回到殿里的方向。不是考古平面图。">']
    o.append('<rect class="sea" width="360" height="1320" rx="12"/>')
    o.append('<rect x="10" y="10" width="340" height="36" rx="8" fill="#1d3d9e"/>')
    o.append(lines('非比例示意 · 不是考古平面 · 北在上',180,33,16,'middle','','font-size="12.5" font-weight="800" fill="#fff"'))
    o.append('<rect x="10" y="56" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#2d5be3" stroke-width="2"/>')
    o.append(lines('圣殿山 · 住棚节之后的清早',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    y=_stack(o,22,96,316,[
        (92,'外院','百姓聚集听道\n耶稣坐下教训\n约8:2','#2d5be3'),
        (100,'妇女院 · 银库','约8:20 提到银库\n地点宜说「很可能在附近」\n金灯台在节期照亮','#7a3ff2'),
        (88,'节期的光','金灯台是礼仪背景\n紧接着他说\n「我是世界的光」','#d99100'),
    ])
    o.append(lines('灯台位置是示意，不是发掘坐标。',180,458,16,'middle','svgm','font-size="11.5"'))
    o.append('<rect x="10" y="500" width="340" height="470" rx="12" fill="var(--glass-strong)" stroke="#0a9b6b" stroke-width="2"/>')
    o.append(lines('橄榄山 → 汲沦溪 → 圣殿',180,524,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,544,316,96,'橄榄山','在圣殿东面\n约8:1 耶稣往那里去\n路21:37 夜间住宿','#0a9b6b',fs=12.5,lh=16))
    o.append('<path class="route dash" d="M180,640 L180,668" stroke="#1d3d9e" style="stroke-width:2.5px"/>')
    o.append('<polygon points="174,664 180,678 186,664" fill="#1d3d9e"/>')
    o.append(card(22,682,316,88,'汲沦溪谷','隔在山与殿之间\n虚线只表清晨返回\n不是丈量过的路','#0a84c6',fs=12.5,lh=16))
    o.append('<path class="route dash" d="M180,770 L180,798" stroke="#1d3d9e" style="stroke-width:2.5px"/>')
    o.append('<polygon points="174,794 180,808 186,794" fill="#1d3d9e"/>')
    o.append(card(22,812,316,88,'清早回到殿里','约8:2 的路线\n箭头只表方向\n东 → 西，过溪谷','#1d3d9e',fs=12.5,lh=16))
    o.append(lines('路加福音21:37–38 与这段几乎同景。',180,932,16,'middle','svgm','font-size="11.5"'))
    o.append('<rect x="10" y="984" width="340" height="312" rx="12" fill="var(--glass-strong)" stroke="#e8590c" stroke-width="2"/>')
    o.append(lines('附近地名 · 仍是示意',180,1008,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,1024,152,110,'西罗亚池','住棚节打水\n浇在祭坛旁\n约7:37 活水','#e8590c',fs=12.5,lh=16))
    o.append(card(186,1024,152,110,'伯大尼','橄榄山东坡\n常与住宿相连\n不在本段正文','#7a3ff2',fs=12.5,lh=16))
    o.append(lines('两块并排，文字留在各自色块里。',180,1162,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('本图不画城墙轮廓，以免冒充测绘图。',180,1184,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('标「非比例示意」。',180,1206,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def babylon():
    """前539年：巴比伦、两河、俄庇斯、西帕尔、玛代与波斯。路线做成一列色块。"""
    W,H=360,1288
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：前539年巴比伦、幼发拉底与底格里斯、俄庇斯、西帕尔、苏萨、埃克巴坦那与波斯腹地，以及古列进军的方向。">']
    o.append('<rect class="sea" width="360" height="1288" rx="12"/>')
    o.append('<rect x="10" y="10" width="340" height="36" rx="8" fill="#7a3ff2"/>')
    o.append(lines('前539年 · 非比例示意 · 不是疆界',180,33,16,'middle','','font-size="12.5" font-weight="800" fill="#fff"'))
    o.append('<rect x="10" y="56" width="340" height="760" rx="12" fill="var(--glass-strong)" stroke="#7a3ff2" stroke-width="2"/>')
    o.append(lines('自北而南的地名框',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(lines('距离不按比例 · 河名写在色块内',180,100,16,'middle','svgm','font-size="11.5"'))
    items=[
        (96,'埃克巴坦那','玛代旧都 · 在东北\n古列约前550兼并玛代\n城在本图最北','#0a84c6'),
        (96,'俄庇斯','底格里斯河畔\n前539秋巴比伦军败\n进军的第一站','#e0245e'),
        (88,'西帕尔','不战而降\n在巴比伦之北\n第二站','#e8590c'),
        (104,'巴比伦','幼发拉底河边\n伯沙撒的筵席在此\n当夜城被进入','#7a3ff2'),
        (96,'苏萨','后来波斯行政中心\n在巴比伦之东\n以斯帖记的书珊','#0a9b6b'),
        (96,'帕萨尔加德','波斯腹地\n古列起兵之处\n远在东南方','#1d3d9e'),
    ]
    y=118
    for h,t,b,c in items:
        o.append(card(22,y,316,h,t,b,c,fs=12.5,lh=16))
        y += h
        if t!='帕萨尔加德':
            o.append(f'<path d="M180,{y} L180,{y+10}" stroke="#596277" stroke-width="2"/>')
            y += 10
    o.append('<rect x="10" y="832" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#d99100" stroke-width="2"/>')
    o.append(lines('进军方向与远方的耶路撒冷',180,856,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,876,316,100,'古列的路线','俄庇斯 → 西帕尔 → 巴比伦\n将领乌格巴鲁入城\n箭头只表方向','#d99100',fs=12.5,lh=16))
    o.append(card(22,988,316,100,'耶路撒冷','在西方很远\n圣殿器皿从这里被掳\n不与巴比伦画在同一比例','#2d5be3',fs=12.5,lh=16))
    o.append(card(22,1100,316,96,'幼发拉底改道','希罗多德与色诺芬所记\n本站标为「相传」\n不是经文的句子','#0a9b6b',fs=12.5,lh=16))
    o.append(lines('两河的名字写在俄庇斯与巴比伦色块里。',180,1224,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('不另画会互相压住的河线标签。',180,1246,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def mindmap():
    W,H=360,760
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="思维导图：相信满有怜悯和恩慈的耶稣，从背景到三点，再到闭环。">']
    o.append('<rect class="sea" width="360" height="760" rx="12"/>')
    o.append(card(30,12,300,72,'相信这位耶稣','墙上定罪 · 地上留情','#1d3d9e',fs=13,lh=16))
    rows=[
        (100,'#e8590c','背景','约翰与住棚节\n但以理书5 · 前539'),
        (214,'#e0245e','一 · 阴谋','妇人被当作道具\n律法被当作武器'),
        (328,'#7a3ff2','二 · 回应','弯腰画字\n谁是没有罪的'),
        (442,'#2d5be3','三 · 赦免','我也不定你的罪\n去吧，不要再犯罪'),
        (556,'#0a9b6b','闭环','公义与怜悯\n在基督里相遇'),
    ]
    prev=84
    for y,c,t,b in rows:
        o.append(f'<path d="M180,{prev} L180,{y}" stroke="{c}" stroke-width="3" opacity=".8"/>')
        o.append(card(30,y,300,100,t,b,c,fs=13,lh=17))
        prev=y+100
    o.append(lines('缩小以后，每行字仍留在色块内。',180,732,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def _path(title, steps, color, label):
    W,H=360,48+len(steps)*86
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">']
    o.append(f'<rect class="sea" width="360" height="{H}" rx="12"/>')
    o.append(lines(title,180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    for i,t in enumerate(steps):
        y=44+i*86
        o.append(card(40,y,280,70,f'{i+1}',t,color,fs=13,lh=16))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+70} L180,{y+86}" stroke="{color}" stroke-width="2.4"/>')
    o.append('</svg>')
    return ''.join(o)

def path_king():
    return _path('伯沙撒的路',['知道真理','骄傲亵渎','指头写字','惊惶不自卑','被称亏欠','当夜灭亡'],'#e0245e','流程图：伯沙撒知道却不自卑，当夜灭亡。')
def path_acc():
    return _path('控告者的路',['拿律法照人','设下陷阱','被话击中','离开现场','不归向主','继续敌对'],'#7a3ff2','流程图：控告者被良心击中后离开，却不归向基督。')
def path_grace():
    return _path('恩典的路',['被律法定罪','站在主前','称他为主','他承担定罪','不要再犯罪','跟从真光'],'#0a9b6b','流程图：罪人站在耶稣面前，先得赦免，再被呼召离开罪。')

def loop_redemptive():
    W,H=360,900
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="救赎历史闭环：从巴比伦的审判之夜，到圣殿里的耶稣、十字架与末日不被定罪。">']
    o.append('<rect class="sea" width="360" height="900" rx="12"/>')
    o.append(lines('救赎历史闭环',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    steps=[
        ('巴比伦之夜','神的指头写审判','#e0245e'),
        ('古列谕令','器皿归还，百姓回归','#e8590c'),
        ('第二圣殿','比殿更大的坐着教训','#0a84c6'),
        ('各各他','审判者成为被定罪者','#7a3ff2'),
        ('复活升天','他是审判全地的主','#2d5be3'),
        ('今日','信他的人不被定罪','#0a9b6b'),
        ('末日','名字在生命册上的进入','#d99100'),
    ]
    for i,(a,b,c) in enumerate(steps):
        y=44+i*112
        o.append(card(70,y,220,88,a,b,c,fs=13,lh=18))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+88} L180,{y+112}" stroke="{c}" stroke-width="2.4" stroke-dasharray="4 3"/>')
    o.append(lines('虚线向下，不是另立一位神。',180,860,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('公义与怜悯在同一位基督里。',180,882,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def triad():
    W,H=360,460
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="罪、救赎、感恩：律法显出亏欠，基督承担定罪，蒙赦免的人离开罪。">']
    o.append('<rect class="sea" width="360" height="460" rx="12"/>')
    o.append(lines('罪 — 救赎 — 感恩',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,46,312,100,'① 罪','伯沙撒、控告者、妇人\n都被称在天平里\n人人显出亏欠','#e0245e',fs=14,lh=18))
    o.append('<path d="M180,146 L180,166" stroke="#596277" stroke-width="2.4"/>')
    o.append(card(24,166,312,108,'② 救赎','唯一无罪的被定罪\n好叫罪人不定罪\n不是对罪睁一只眼','#2d5be3',fs=14,lh=18))
    o.append('<path d="M180,274 L180,294" stroke="#596277" stroke-width="2.4"/>')
    o.append(card(24,294,312,108,'③ 感恩','先说不定罪\n后说不要再犯罪\n真信心必结果子','#0a9b6b',fs=14,lh=18))
    o.append(lines('次序不能颠倒：恩典在前，离开罪在后。',180,430,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

def scale():
    W,H=360,640
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="对照图：伯沙撒在天平上显出亏欠；妇人与基督的义被十字架托起。非比例。">']
    o.append('<rect class="sea" width="360" height="640" rx="12"/>')
    o.append(lines('墙上的字 · 地上的字',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(20,48,320,78,'同一位神的天平','左盘下沉 · 右盘被十字架托住','#1d3d9e',fs=13,lh=16))
    o.append(card(16,146,158,150,'左 · 伯沙撒','被称，显出亏欠\n知道却不自卑\n当夜被杀','#e0245e',fs=12.5,lh=16))
    o.append(card(186,146,158,150,'右 · 妇人','罪是真实的\n站在耶稣面前\n听见不定罪','#0a9b6b',fs=12.5,lh=16))
    o.append(card(20,314,320,110,'差别不在谁更好','她不是比王更轻\n她站在要被定罪的主面前\n他的义托住右盘','#2d5be3',fs=13,lh=16))
    o.append(card(20,438,320,110,'不要说成经文没有的话','不是重写墙上的四个字\n也不是经文写明地上是十诫\n只说呼应、对照','#d99100',fs=13,lh=16))
    o.append(lines('两栏并排，字都在色块里面。',180,580,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('这是神学对照，不是经文的方程式。',180,602,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def fingers():
    W,H=360,520
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="神的指头：西奈写律法，巴比伦写审判，耶稣在地上画字。">']
    o.append('<rect class="sea" width="360" height="520" rx="12"/>')
    o.append(lines('三处「指头」',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,48,312,100,'出埃及记31:18','神用指头写的石版\n律法从神而来','#0a84c6',fs=14,lh=18))
    o.append('<path d="M180,148 L180,168" stroke="#596277" stroke-width="2.4"/>')
    o.append(card(24,168,312,100,'但以理书5:5、24','指头在粉墙上写字\n审判临到不肯自卑的王','#e0245e',fs=14,lh=18))
    o.append('<path d="M180,268 L180,288" stroke="#596277" stroke-width="2.4"/>')
    o.append(card(24,288,312,120,'约翰福音8:6、8','道成肉身的主弯腰画字\n经文没有说写了什么\n要听的是他说的话','#0a9b6b',fs=14,lh=18))
    o.append(lines('路加福音11:20 的「能力」原文作「指头」。',180,440,16,'middle','svgm','font-size="12"'))
    o.append(lines('那是呼应，不是本段的明文。',180,462,16,'middle','svgm','font-size="12"'))
    o.append(lines('讲台用「呼应」，不要说成经文写明。',180,484,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

REG={
 'jerusalem':jerusalem,'babylon':babylon,'mindmap':mindmap,
 'path-king':path_king,'path-accusers':path_acc,'path-grace':path_grace,
 'loop-redemptive':loop_redemptive,'triad':triad,'scale':scale,'fingers':fingers,
}
CAP={
 'jerusalem':'示意图，不是比例地图，也不是考古测绘图。上框是圣殿：外院、妇女院与银库、节期的灯。中框用虚线标出清晨从橄榄山经过汲沦溪回到殿里的方向。下框是西罗亚池与伯大尼的通常方位。城墙与精确点位没有画出。',
 'babylon':'前539年的地名框，北在上，距离不按比例。俄庇斯在底格里斯河畔，巴比伦在幼发拉底河边，河名写在色块里。进军方向是俄庇斯、西帕尔、巴比伦。耶路撒冷远在西方，不与巴比伦画成同一比例。改道幼发拉底是古代史家的记述，标为相传。',
 'mindmap':'讲章思维导图。色块上下相接，缩小到手机宽度时文字仍留在色块内。',
 'path-king':'伯沙撒的路：有知识，却不自卑，天平显出亏欠，当夜灭亡。',
 'path-accusers':'控告者的路：被良心击中而离开，却没有归向耶稣，后来仍拿石头对付他（约8:59）。',
 'path-grace':'恩典的路：先不定罪，后不要再犯罪。次序不能颠倒。',
 'loop-redemptive':'救赎历史闭环。巴比伦的审判之夜，通向回归、第二圣殿、十字架和「信的人不被定罪」。',
 'triad':'海德堡要理问答的三件事用在本讲：罪、救赎、感恩。感恩是蒙赦免之后的果子。',
 'scale':'左右对照。左盘是伯沙撒的亏欠，右盘是站在基督面前的罪人。差别不是她更轻，而是他担当了定罪。',
 'fingers':'三处指头：写律法、写审判、在地上画字。第三处写了什么，经文没有说。',
}
def render(name):
    name=name.strip(); svg=REG[name]()
    cls='svg-wrap map' if name in ('jerusalem','babylon') else 'svg-wrap'
    return f'<figure class="{cls}">{svg}<figcaption class="svg-cap">{esc(CAP[name])}</figcaption></figure>'
