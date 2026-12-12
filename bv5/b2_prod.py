# Per-product sets for Torriden, Biodance, COSRX, MEDIHEAL (10 Dec 2026). Test data from each product's official/retailer claims (brand pack info.txt), in Chinese.
import os, sys, re
sys.argv = sys.argv[:1]
import product as P, specs2, research
P0 = '50 人 6 周重复贴片测试：没有刺激'
TD = 'torriden.us 产品页（品牌公布的测试，未写测试机构）'
T = {
 'td91703': ('用完马上测，表层水分 +88.87%', [('88.87%', '20 人用完马上测，表层皮肤水分多了 88.87%'), ('10.09%', '20 人用完马上测，里层皮肤水分多了 10.09%'), ('48h', '20 人测试，用后 48 小时皮肤仍有水分'), ('14.94%', '22 人用 4 周，角质层下层水分多了 14.94%')],
             ['22 人用 4 周自评：全部受试者觉得温和、保湿、清爽不黏', P0], TD),
 'td91704': ('用 4 周，下层水分 +16.48%', [('16.48%', '22 人用 4 周，角质层下层水分平均多了 16.48%'), ('22/22', '22 人用 4 周自评：全部受试者觉得温和、保湿'), ('0', P0)], [], TD),
 'td91706': ('用 4 周，下层水分多了', [('4 周', '20 人用 4 周，角质层下层水分多了（官网没给百分比）'), ('0', P0)], [], TD),
 'td91711': ('用完马上测，保湿 +145.02%', [('145.02%', '20 人用完马上测，即时保湿多了 145.02%'), ('3.46°C', '20 人用完马上测，皮肤温度降了 3.46°C'), ('30.85%', '20 人用 4 周，皮肤含水量多了 30.85%'), ('15.55%', '20 人用完马上测，深层水分多了 15.55%')],
             ['20 人用 4 周自评：全部受试者觉得温和、保湿', P0], TD),
 'td91712': ('洗一次，防晒洗掉 +92.53%', [('92.53%', '20 人洗一次，防晒霜洗掉的多了 92.53%'), ('91.53%', '20 人洗一次，毛孔里的脏东西洗掉的多了 91.53%'), ('20/20', '20 人用完自评：全部受试者觉得温和、清爽、洗完不干')], [P0], TD),
 'bd87436': ('用 1 次，15 层角质水分 +731.63%', [('731.63%', '用 1 次，15 层角质层的水分多了 731.63%'), ('20.09%', '用 1 次，皮肤光泽多了 20.09%'), ('15.19%', '刚揭下马上测，平均毛孔面积小了 15.19%'), ('95%', '官网写 95% 的人觉得皮肤水润')],
             ['测试人数和日期官网没写', '敷着睡一晚，早上揭下'], 'biodance.com Proof Library + 产品页'),
 'co89511': ('官网写的使用感受', [('✓', '官网没有公布测试数字')], ['长效保湿（官网说法）', '透明质酸是主要成分'], 'cosrx.com 产品页'),
 'co91627': ('官网写的材质', [('✓', '官网没有公布测试数字')], ['A.D.F 水胶体材质（官网说法）', '不含 Paraben'], 'cosrx.com 产品页'),
 'co95486': ('官网写的使用感受', [('✓', '官网没有公布测试数字')], ['三件套：爽肤水、精华、面霜', '旅行装大小，方便带'], 'cosrx.com / sokoglam.com 产品页'),
}
MH = 'Sephora 中东官网 MEDIHEAL 产品页（品牌写的测试，没写人数和百分比）'
for k, t, tests in [
 ('mh170762', '用 1 次，马上测水分', [('即时', '用 1 次后马上测，皮肤水分多了'), ('24h', '24 小时测试：水分保持到 24 小时')]),
 ('mh170760', '用 1 次，马上测水分', [('即时', '用 1 次后马上测，皮肤水分多了'), ('2 周', '2 周测试：皮肤看起来没那么油，摸起来更平滑')]),
 ('mh170764', '用 1 次，看起来更有光泽', [('即时', '用 1 次后马上测，皮肤看起来更有光泽')]),
 ('mh170759', '用 1 次，摸起来更顺滑', [('即时', '用 1 次后马上测，皮肤摸起来更顺滑、更水润')]),
 ('mh170761', '用 2 周，水分多了', [('2 周', '2 周测试：皮肤水分多了')]),
 ('mh170763', '用 1 次，死皮少了', [('即时', '用 1 次后马上测，死皮少了，上妆更服帖')])]:
    T[k] = (t, tests, ['皮肤科测试过（Dermatologically tested）'], MH)
done = []
for L in specs2.SP:
    if L['brand'] not in ('Torriden', 'Biodance', 'COSRX', 'Mediheal'): continue
    R = __import__(P.MOD[L['brand']]); LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
    Lx = next(l for l in LL if l['id'] == L['id'])
    for s in Lx['skus']:
        tt, tests, also, src = T[s['k']]
        items = [x for x in re.split('[、，,。]', s['ing']) if x.strip()]
        roles = []
        for it in items:
            for r in research.R:
                if re.search(r[1], it, re.I) and not any(x[0].startswith(r[2].split('（')[0]) for x in roles): roles.append((r[2].split('（')[0] + ' ' + r[3].split(' /')[0], r[5].split('。')[0] + '。'))
        roles = roles[:4] or [(x.strip(), '见成分表') for x in items[:4]]
        logic = s.get('logic') or ('这款的重点成分：' + '、'.join(x.strip() for x in items[:5]) + '。' + s['what'].split('。')[0] + '。')
        pi = dict(img=L['hero'], tex=L['tex'], how=L['how'], ingimg=[L['key'], L['tex']], test_t=tt, test=tests, also=(also + list(s.get('sell') or []))[:3], logic=logic, roles=roles, faq_more=[], src=src)
        if L['brand'] == 'COSRX':  # no other-product labels (snail essence) on these screens
            pi.update(tex=('COSRX_15_texture_cream.jpg', None, .5), ingimg=[('COSRX_15_texture_cream.jpg', None, .5), ('COSRX_03_texture_lineup.jpg', None, .5)])
            if s['k'] != 'co91627': pi['how'] = ('COSRX_02_model_asian_lifestyle.jpg', None, .3)
        pde = re.sub(r'^[a-z]+', '', s['k'])
        done.append((L['id'], pde, P.build(L['id'], s['k'], pi, f"out_prod/{L['id']}_{pde}")))
for d in done: print(d[0], d[1], len(d[2]))
