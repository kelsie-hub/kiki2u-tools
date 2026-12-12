# Per-product sets for medicube (10 Dec 2026). Test numbers from mcpack Medicube_official_notes.md (medicube.us / official pages).
# Only moisture / glow / texture / sebum / cleansing numbers are used; whitening, spot, wrinkle and firming numbers are left out.
import os, sys, re
sys.argv = sys.argv[:1]
import product as P, specs2, research
SRC = 'medicube 官网产品页（品牌公布的测试，多数没写人数）'
N = [('✓', '官网没有公布可写的测试数字')]
T = {
 'mc95283': ('官网写的使用感受', N, ['官网：11 项使用自评', '清凉感，不含酒精']),
 'mc95284': ('官网写的使用感受', N, []),
 'mc95285': ('两组对比，洗掉灰尘 +58.73%', [('58.73%', '两组对比，洗掉细小灰尘的比例高 58.73%')], []),
 'mc95286': ('官网写的使用感受', N, []),
 'mc95287': ('官网写的使用感受', N, []),
 'mc95288': ('用后光泽 +51.45%', [('51.45%', '用后测，皮肤光泽多了 51.45%'), ('8.21%', '用后测，肤质平滑度多了 8.21%'), ('37.88%', '用后测，毛孔面积看起来小了 37.88%')], ['果冻凝胶会从粉色变透明']),
 'mc95289': ('官网写的使用感受', N, ['皮肤科测试、低刺激（官网）']),
 'mc95290': ('自测：皮脂 -47.1%', [('47.1%', '自测：皮脂少了 47.1%'), ('87.3%', '自测：毛孔里的脏东西少了 87.3%'), ('15.3%', '自测：表层水分多了 15.3%')], []),
 'mc95291': ('用 24 小时的使用调查', [('24h', '用后 24 小时调查：全部受试者觉得光泽、肤质、保湿更好')], []),
 'mc95310': ('用 24 小时的使用调查', [('24h', '用后 24 小时调查：全部受试者觉得光泽、肤质、保湿更好')], []),
 'mc95292': ('官网写的使用感受', N, []),
 'mc95293': ('官网写的使用感受', N, ['皮肤科测试（官网）']),
 'mc95294': ('官网写的使用感受', N, []),
 'mc95297': ('用完马上测，水分 +74.5%', [('74.5%', '用完马上测，表层水分多了 74.5%'), ('7.8%', '用 1 次，肤质平滑度多了 7.8%')], []),
 'mc95300': ('用完马上测，水分 +102.4%', [('102.4%', '用完马上测，皮肤水分多了 102.4%')], []),
 'mc95301': ('用 1 周，眼周水分 +22.5%', [('22.5%', '用 1 周，眼周水分多了 22.5%')], []),
 'mc95302': ('用 72 小时，水分 +18.1%', [('18.1%', '用 72 小时，皮肤水分多了 18.1%')], ['低刺激测试，没加人工香精（官网）']),
 'mc95303': ('深层水分 +163.59%', [('163.59%', '用后测，深层水分多了 163.59%'), ('34.8%', '用后测，光泽多了 34.8%')], []),
 'mc95304': ('5 秒后测，光泽 +37.2%', [('37.2%', '用后 5 秒测，光泽多了 37.2%'), ('9.3%', '用后 5 秒测，表层水分多了 9.3%')], ['不致粉刺测试（官网）']),
 'mc95305': ('官网写的使用感受', N, []),
 'mc95306': ('官网写的使用感受', N, ['皮肤科测试、低刺激（官网）']),
 'mc95308': ('用完马上测，光泽 +34.8%', [('34.8%', '用完马上测，光泽多了 34.8%'), ('13.4%', '用后测，表层水分多了 13.4%'), ('0.00', '刺激指数 0.00')], ['pH 5.8–7.8，没加人工色素（官网）']),
 'mc96919': ('用后死皮 -49.69%', [('49.69%', '用后测，死皮少了 49.69%'), ('19.09%', '用后测，多余油脂少了 19.09%')], []),
 'mc96920': ('官网写的使用感受', N, []),
 'mc96955': ('用 7 天，死皮屑 -43.5%', [('43.5%', '用 7 天自测，死皮屑少了 43.5%'), ('13.7%', '用 7 天自测，表层水分多了 13.7%'), ('8.8%', '用 7 天自测，光泽多了 8.8%')], []),
 'mc96960': ('双重清洁，卸妆 94.08%', [('94.08%', '双重清洁测试：彩妆洗掉 94.08%'), ('92.36%', '双重清洁测试：防晒洗掉 92.36%'), ('94.57%', '双重清洁测试：毛孔里的脏东西洗掉 94.57%')], ['90.6% 来自 11 种植物油，遇水变乳']),
 'mc96975': ('用 2 周，光泽 +16%', [('16%', '用 2 周，光泽多了 16%'), ('7.6%', '用 2 周，皮肤屏障指标多了 7.6%')], []),
}
T['mcvc'] = T['mc96955']; T['mcmask'] = T['mc95286']
done = []
for L in specs2.SP:
    if L['brand'] != 'medicube': continue
    R = __import__('mc_listings'); LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
    if L['id'] == 'medicube1':  # its 2 products use the fuller mc03 / mc02 product data
        pairs = [('mc03', next(x for x in next(l for l in LL if l['id'] == 'mc03')['skus'] if x['k'] == 'mcvc')), ('mc02', next(x for x in next(l for l in LL if l['id'] == 'mc02')['skus'] if x['k'] == 'mc95286'))]
    else: pairs = [(L['id'], x) for x in next(l for l in LL if l['id'] == L['id'])['skus']]
    for lid_data, s in pairs:
        tt, tests, also = T[s['k']]
        items = [x for x in re.split('[、，,。]', s['ing']) if x.strip()]
        roles = []
        for it in items:
            for r in research.R:
                if re.search(r[1], it, re.I) and not any(x[0].startswith(r[2].split('（')[0]) for x in roles): roles.append((r[2].split('（')[0] + ' ' + r[3].split(' /')[0], r[5].split('。')[0] + '。'))
        roles = roles[:4] or [(x.strip(), '见成分表') for x in items[:4]]
        logic = s.get('logic') or ('这款的重点成分：' + '、'.join(x.strip() for x in items[:5]) + '。' + s['what'].split('。')[0] + '。')
        pi = dict(img=L['hero'], tex=L['tex'], how=L['how'], ingimg=[L['key'], L['tex']], test_t=tt, test=tests, also=(also + list(s.get('sell') or []))[:3], logic=logic, roles=roles, faq_more=[], src=SRC)
        pde = re.sub(r'^[a-z]+', '', s['k'])
        pde = pde or 'vc'
        done.append((L['id'], pde, P.build(lid_data, s['k'], pi, f"out_prod/{L['id']}_{pde}")))
for d in done: print(d[0], d[1], len(d[2]))
src = open(__file__).read(); open('/tmp/mct.txt', 'w').write(src[src.index('T = {'):src.index('done = []')])
