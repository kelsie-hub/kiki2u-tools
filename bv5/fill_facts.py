# Fill empty 'facts' (详情05 要知道 screen) for listings without brand test results, from a small library of general care tips (AAD / FDA).
import json, re, sys, specs, specs2, specs3, specs4, specs5, specs6, specs7
A = '美国皮肤科学会 AAD'
T = {
 'bite': ('被叮了尽量别抓', '抓挠会抓破皮肤，更不舒服；可以先冷敷，或者贴上贴片挡住手。', A),
 'patch': ('痘痘别挤别抠', '挤、抠痘痘会让它更难好，还可能留下印子。', A),
 'sun': ('出门前 15 分钟涂', '防晒在出门前约 15 分钟涂好；在户外每 2 小时再涂一次，游泳、出汗后也要再涂。', A),
 'acid': ('果酸会让皮肤怕晒', '含果酸的护肤品会让皮肤对阳光更敏感，用的期间每天都要涂防晒。', '美国 FDA 果酸说明'),
 'retinol': ('视黄醇用在晚上', '视黄醇类产品会让皮肤对阳光更敏感，建议晚上用，白天每天涂防晒。', A),
 'exfol': ('去角质别过量', '磨砂和含酸的产品一周几次就够，皮肤发红就停。', A),
 'lip': ('嘴唇干，日常怎么做', '别舔嘴唇（越舔越干）；挑香精少的润唇膏；白天出门用带 SPF 的润唇膏。', A),
 'hair': ('洗发水洗头皮，护发素抹发尾', '洗发水主要揉在头皮上；护发素抹在发尾，头发更顺。', A),
 'acnewash': ('一天洗两次脸', '早晚各洗一次，出汗后再洗；用指腹轻轻洗，不要用力搓。', A),
 'cleanse': ('洗脸用温水，动作轻', '用温水和温和洁面，指腹轻轻打圈，再拍干，不要用力搓。', A),
 'body': ('温水、短时间洗', '热水和长时间洗澡会带走皮肤油脂，用温水、洗 5–10 分钟就好。', A),
 'moist': ('保湿趁湿涂', '洗澡、洗脸后皮肤还微湿时涂保湿品，更能留住水分。', A),
 'noncom': ('看 non-comedogenic', '长痘的皮肤挑写着 non-comedogenic（不容易堵毛孔）的护肤品和防晒。', A),
 'inci': ('先看一眼全成分', '每款详情页后面都有中英文全成分；对某种成分敏感的人，买之前先查一下。', 'Kiki2U家 详情页'),
 'test': ('新产品先试小块', '先在手臂内侧小块皮肤试用，没有不适再大面积用。', A),
}
K = [('bite', r'叮咬|after bite'), ('patch', r'痘痘贴|pimple patch|pocket patch|点阵|区域贴|micro dart|zone'), ('sun', r'SPF|防晒'), ('acid', r'果酸|甘醇酸|乳酸|水杨酸|PHA|AHA|BHA|酸类|glycolic|salicylic|lactic'),
     ('retinol', r'视黄醇|retin'), ('exfol', r'磨砂|焕肤|去角质|exfoli|peel|scrub'), ('lip', r'唇|lip'), ('hair', r'洗发|护发|发膜|头皮|hair|shampoo'),
     ('acnewash', r'痘|breakout|blemish|pimple'), ('cleanse', r'洁面|洗面|洗脸|cleans|卸妆'), ('body', r'沐浴|身体|body|shower'), ('moist', r'面霜|保湿|霜|乳|moistur|cream|balm'),
     ('noncom', r'痘|breakout|blemish|pimple'), ('moist', r'.'), ('test', r'.'), ('inci', r'.')]
def facts_for(e):
    txt = ' '.join([e['title'], e['en'], e.get('sub', '')] + [s[1] for s in e['skus']])
    out = []
    for k, p in K:
        if k not in out and re.search(p, txt, re.I): out.append(k)
        if len(out) == 3: break
    return [list(T[k]) for k in out]
if __name__ == '__main__':
    d = json.load(open('data.json')); ch = []
    REDO = set(sys.argv[1:])
    for m in (specs, specs2, specs3, specs4, specs5, specs6, specs7):
        for L in m.SP:
            e = d.get(L['id'])
            if e is not None and not L.get('proof') and (not e.get('facts') or L['id'] in REDO):
                e['facts'] = facts_for(e); ch.append(L['id'])
    json.dump(d, open('data.json', 'w'), ensure_ascii=False, indent=1)
    print(len(ch), ' '.join(ch))
    for i in ch: print(i, [f[0] for f in d[i]['facts']])
