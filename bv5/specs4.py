# Batch 4 brands (10 Dec 2026): NIVEA, Neutrogena, QV, Weleda, La Roche-Posay (cica1).
# Photos: official sites via the iMac (brand_official_b2_02a/b; Neutrogena from Priceline pages, LRP from Ulta) + our own pack/lifestyle shots in lrp/src (copied in as src_*.jpg).
# Crops keep baked English overlay text and claim lines out.
import os, json
from PIL import Image
import brandbuild as BB
from brandbuild import Br
_S = os.path.dirname(os.path.abspath(__file__)); _SRC = os.path.join(_S, '..', 'lrp', 'src'); _OFF = os.path.join(_S, '..', 'brand_off')
def s(brand, k, crop=None, ay=.5):
    n = f'src_{k}.jpg'; p = os.path.join(_OFF, brand, n)
    if not os.path.exists(p):
        q = os.path.join(_SRC, k + '_w.png') if os.path.exists(os.path.join(_SRC, k + '_w.png')) else os.path.join(_SRC, k + '.png')
        Image.open(q).convert('RGB').save(p, quality=92)
    return (n, crop, ay)
def o(n, crop=None, ay=.5): return (n, crop, ay)

BB.STY.update({
 'NIVEA': Br(key='NIVEA', name='NIVEA', fam='noto-sans-sc', wh=700, wb=400, ink=(12, 28, 80), acc=(12, 40, 120), bg=(255, 255, 255), bg2=(234, 240, 250), dark=(12, 28, 80),
             line=(214, 224, 242), enf='sansb', upper=False, tr=0, al='l', mx=48, r=18, btn='pill', logot='NIVEA', logof='sansb', logotr=2, bar=None),
 'Neutrogena': Br(key='Neutrogena', name='Neutrogena', fam='noto-sans-sc', wh=700, wb=400, ink=(20, 24, 32), acc=(0, 110, 190), bg=(255, 255, 255), bg2=(236, 244, 251), dark=(20, 24, 32),
                  line=(220, 230, 240), enf='sansb', upper=True, tr=1, al='l', mx=48, r=0, btn='fill', logot='Neutrogena', logof='serif', logotr=0, bar=(20, 24, 32)),
 'QV': Br(key='QV', name='QV', fam='noto-sans-sc', wh=700, wb=400, ink=(18, 48, 110), acc=(24, 94, 180), bg=(255, 255, 255), bg2=(235, 242, 251), dark=(18, 48, 110),
          line=(214, 228, 244), enf='sansb', upper=False, tr=0, al='l', mx=48, r=14, btn='fill', logot='QV', logof='sansb', logotr=0, bar=None),
 'Weleda': Br(key='Weleda', name='Weleda', fam='noto-serif-sc', wh=500, wb=400, ink=(30, 52, 34), acc=(38, 120, 56), bg=(251, 249, 243), bg2=(240, 244, 234), dark=(30, 52, 34),
              line=(222, 230, 214), enf='serif', upper=False, tr=0, al='l', mx=56, r=0, btn='outline', logot='WELEDA', logof='sansb', logotr=4, bar=None),
 'LaRochePosay': Br(key='LaRochePosay', name='La Roche-Posay', fam='noto-sans-sc', wh=700, wb=400, ink=(16, 40, 72), acc=(0, 140, 214), bg=(255, 255, 255), bg2=(234, 245, 252), dark=(16, 40, 72),
                    line=(214, 232, 244), enf='sansb', upper=True, tr=1, al='l', mx=48, r=0, btn='fill', logot='LA ROCHE-POSAY', logof='sansb', logotr=2, bar=(0, 140, 214)),
})
BB.BRAND.update({
 'NIVEA': dict(img=o('NIVEA_01_model_face_cream.jpg', None, .3), h='1911 年，德国汉堡', one='NIVEA 来自德国 Beiersdorf，1911 年推出 NIVEA Creme 蓝罐霜。名字来自拉丁文「雪」。',
               pts=[('1911', 'NIVEA Creme 在汉堡问世'), ('1925', '换上今天的蓝罐白字'), ('2011', '在汉堡过 100 岁生日')]),
 'Neutrogena': dict(img=s('Neutrogena', 'ngx16316', None, .5), h='1930 年起步的美国护肤品牌', one='Neutrogena 从一块温和的比利时透明皂开始，1962 年改名 Neutrogena。',
                    pts=[('1930', 'Emanuel Stolaroff 创立'), ('1954', '开始在美国卖比利时温和透明皂'), ('1962', '改名 Neutrogena')]),
 'QV': dict(img=o('QV_01_qv_skin_lotion_pumps.jpg', None, .5), h='1953 年起的澳洲家族品牌', one='QV 来自澳洲家族公司 Ego，澳洲制造、澳洲人自己的公司。QV = Queen Victoria。',
            pts=[('1953', '化学家 Gerald Oppenheim 和太太 Rae 创立 Ego'), ('QV', '名字来自和墨尔本 Queen Victoria Hospital 皮肤科的合作'), ('今天', '50 多款产品，20 多个国家有售')]),
 'Weleda': dict(img=o('Weleda_11_stretch_mark_oil_lifestyle.jpg', None, .5), h='1921 年起的天然护肤', one='Weleda 1921 年在瑞士和德国起步，有自己的植物园，产品在 50 多个国家有售。',
                pts=[('1921', '在瑞士 Arlesheim 和德国起步'), ('1926', '推出 Skin Food 万用霜'), ('植物园', '今天一共 8 个 Weleda 植物园')]),
 'LaRochePosay': dict(img=o('LaRochePosay_03_texture_cicaplast_balm.jpg', (0, 0, 1, .55), .5), h='1975 年，法国温泉小镇', one='La Roche-Posay 理肤泉 1975 年在法国 La Roche-Posay 小镇创立，配方用当地的温泉水。',
                      pts=[('1975', 'René Levayer 创立品牌'), ('温泉水', '小镇温泉水含硒'), ('代表系列', 'Cicaplast、Lipikar、Effaclar')]),
})
N, G, Q, W = 'NIVEA', 'Neutrogena', 'QV', 'Weleda'
def L(id, brand, hero, en, h1, h1s, key, key_t, how, tex): return dict(id=id, brand=brand, hero=hero, en=en, h1=h1, h1s=h1s, key=key, key_t=key_t, how=how, tex=tex)
TEXN = o('NIVEA_04_texture_drops.jpg'); SPL = o('NIVEA_05_water_splash.jpg'); M1 = o('NIVEA_01_model_face_cream.jpg', None, .3); M2 = o('NIVEA_02_model_cream_cheek.jpg', None, .3)
SP = [
 L('nv01', N, s(N, 'nv21210'), 'NIVEA Creme · Soft', '蓝罐霜，脸和身体都能用', 'Creme 蓝罐 · NIVEA MEN Creme · Soft 清爽霜', o('NIVEA_06_product_soft_cream.jpg'), '6 款怎么选', M2, TEXN),
 L('nv02', N, s(N, 'nvy373605', (0, 0, 1, .74), .3), 'Lip Care', '随身一支，嘴唇不干', '8 款润唇膏 · 有色和无色', s(N, 'nvy672483', (0, 0, 1, .74), .3), '8 款怎么选', s(N, 'nvy557463', (0, .3, 1, 1)), TEXN),
 L('nv03', N, s(N, 'nvy273694', (0, 0, 1, .66), .3), 'Face Wash · Toner', '早晚洗脸，清爽不紧绷', '洁面啫喱 · 洁面乳 · 磨砂 · 爽肤水', SPL, '6 款怎么选', M1, TEXN),
 L('nv04', N, o('NIVEA_12_product_micellar_water.jpg'), 'Micellar Water · Eye Make-up Remover', '一片化妆棉，轻轻擦掉妆', '卸妆水 · 眼部卸妆', s(N, 'nvy199853', (0, 0, 1, .66), .3), '5 款怎么选', s(N, 'nvy24167', (0, 0, 1, .66), .3), SPL),
 L('nv05', N, s(N, 'nv64534'), 'Cleansing Wipes', '一抽一擦，出门也方便', '4 款卸妆湿巾', SPL, '4 款怎么选', M1, TEXN),
 L('nv06', N, s(N, 'nvy345008', (0, 0, 1, .64), .3), 'Serum · Night Cream', '晚上一层，睡醒水润', '精华 · 晚霜', s(N, 'nv168704'), '4 款怎么选', M2, TEXN),
 L('nv07', N, s(N, 'nvx43398', (0, 0, 1, .64), .4), 'Q10 Face', 'Q10 系列，日晚搭配', '日霜 · 晚霜 · 精华 · 眼霜', s(N, 'nv199851'), '6 款怎么选', M1, TEXN),
 L('nv08', N, o('NIVEA_08_product_q10_firming_lotion.jpg'), 'Q10 Body', '洗完澡一抹，身体水润', 'Q10 身体乳 · 身体霜', o('NIVEA_03_orange_vitamin_c.jpg'), '4 款怎么选', M2, TEXN),
 L('nv09', N, s(N, 'nvy298034'), 'Body Lotion', '全身保湿，按肤质选', '6 款身体乳', TEXN, '6 款怎么选', M1, s(N, 'nvy362115')),
 L('nv10', N, s(N, 'nvy56387'), 'Scented Body Lotion', '带香味的身体乳', '4 款香型', s(N, 'nvy32738'), '4 款怎么选', M2, TEXN),
 L('nv11', N, o('NIVEA_10_product_coconut_body_wash.jpg'), 'Shower Gel', '每天洗澡，选个喜欢的香味', '女士和男士沐浴露 6 款', SPL, '6 款怎么选', M1, TEXN),
 L('nv12', N, s(N, 'nv38323'), 'NIVEA MEN Face', '男士洗脸和保湿', '洁面 · 保湿霜 · 精华', s(N, 'nvy38323', (0, 0, 1, .58), .3), '5 款怎么选', s(N, 'nv289108'), TEXN),
 L('nv13', N, s(N, 'nv289124'), 'NIVEA MEN After Shave', '剃须后，一抹舒服', '须后乳 · 须后水', s(N, 'nv229806'), '3 款怎么选', s(N, 'nvy199136', (0, 0, 1, .6), .4), TEXN),
 L('nv14', N, s(N, 'nvy169035', (0, 0, 1, .64), .3), 'Roll-on for Women', '走珠一抹，清爽一整天', '女士走珠香体露 10 款', s(N, 'nv650242'), '10 款怎么选', M2, SPL),
 L('nv15', N, s(N, 'nvy609900', (0, 0, 1, .64), .3), 'NIVEA MEN Roll-on', '男士走珠，清爽出门', '男士走珠香体露 8 款', s(N, 'nv342513'), '8 款怎么选', s(N, 'nv93346'), SPL),
 L('nv16', N, s(N, 'nvy168707', (0, 0, 1, .64), .3), 'Luminous630', '日常护肤，光泽透亮感', '洁面 · 精华 · 面霜', s(N, 'nv168707'), '3 款怎么选', s(N, 'nvy168706', (0, 0, 1, .64), .3), TEXN),
 L('nv17', N, s(N, 'nvy94173', (0, 0, 1, .64), .3), 'Derma Skin Clear', '偏油皮肤的日常清洁', '洁面 · 爽肤水 · 卸妆水', s(N, 'nv94173'), '4 款怎么选', M1, SPL),
 L('ng01', G, s(G, 'ngx16316'), 'Hydro Boost', '水润凝露，一抹化水', '面霜 · 凝露 · 精华 6 款', s(G, 'ng688223'), '6 款怎么选', s(G, 'ng67914'), s(G, 'ngy16316')),
 L('ng02', G, s(G, 'ngx1485'), 'Hydro Boost Cleanse · Mask', '洗干净，再敷一片', '洁面 · 卸妆 · 水凝胶面膜', s(G, 'ng32861'), '5 款怎么选', s(G, 'ngy26155'), o('Neutrogena_05_foam_texture.jpg')),
 L('ng03', G, s(G, 'ngx198289'), 'Deep Clean', '起泡洗脸，清清爽爽', '6 款 Deep Clean 洁面', s(G, 'ngx198286'), '6 款怎么选', s(G, 'ngx198291'), s(G, 'ngy198291')),
 L('ng04', G, s(G, 'ngx216755', (0, 0, .78, .8)), 'Ultra Gentle', '温和不刺激，敏感肌日常', '洁面 · 爽肤水 · 保湿', o('Neutrogena_06_product_ultra_gentle_cleanser.jpg'), '4 款怎么选', s(G, 'ngx260843', (0, 0, .78, .8)), o('Neutrogena_05_foam_texture.jpg')),
 L('ng05', G, s(G, 'ng612448'), 'Makeup Remover', '卸妆湿巾和卸妆液', '5 款卸妆', s(G, 'ng445650'), '5 款怎么选', s(G, 'ngx612448'), o('Neutrogena_05_foam_texture.jpg')),
 L('ng06', G, s(G, 'ngy198294'), 'Visible Repair', '视黄醇，晚上用', '精华 · 面霜 · 眼霜', o('Neutrogena_09_visible_repair_serum_bottle.jpg'), '4 款怎么选', o('Neutrogena_10_retinol_serum_in_hand.jpg'), o('Neutrogena_10_retinol_serum_in_hand.jpg', (.2, 0, 1, .8))),
 L('ng07', G, ('Neutrogena_10_retinol_serum_in_hand.jpg', None, .5), 'Retinol Pro+ · Collagen Bank', '晚霜、眼霜和精华', 'Retinol Pro+ · Collagen Bank 6 款', s(G, 'ngx96298'), '6 款怎么选', s(G, 'ngy96298', (0, 0, 1, .78)), s(G, 'ngy96298', (.1, .1, .9, .74))),
 L('ng08', G, s(G, 'ngx321943', (0, 0, .74, 1)), 'Body Oil · Hand Cream', '洗完澡抹一层油', '芝麻身体油 · 护手霜', s(G, 'ngx591904'), '3 款怎么选', s(G, 'ngy591904'), s(G, 'ngx242853')),
 L('ng09', G, s(G, 'ngy67911'), 'Oil-Free Cleanse · Serum', '偏油皮肤，洗得清爽', '洁面 · 磨砂 · 精华 5 款', s(G, 'ngx458104'), '5 款怎么选', s(G, 'ngy242950'), s(G, 'ngx458104', (.1, .1, .9, .9))),
 L('ng10', G, o('Neutrogena_05_foam_texture.jpg'), 'T/Gel Shampoo', '头皮清洁洗发水', 'T/Gel 洗发水 1 款', s(G, 'ng91457'), '这款怎么用', o('Neutrogena_05_foam_texture.jpg', (.1, .1, .9, .9)), o('Neutrogena_05_foam_texture.jpg')),
 L('qv01', Q, o('QV_01_qv_skin_lotion_pumps.jpg'), 'QV Skin Lotion · Cream', '全家一起用的保湿', '保湿乳 · 面霜 · 身体乳 8 款', s(Q, 'qv616532'), '8 款怎么选', o('QV_06_model_with_qv_lotion.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv02', Q, s(Q, 'qvy171284'), 'QV Wash · Bar · Bath Oil', '洗澡不干，温和清洁', '沐浴露 · 洁肤皂 · 沐浴油 11 款', o('QV_02_qv_wash_lotion_range.jpg'), '11 款怎么选', o('QV_09_model_shoulder_lotion.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv03', Q, s(Q, 'qvx171284', (.3, .35, 1, 1)), 'QV Intensive · Dermcare', '特别干的皮肤用 Intensive', 'Intensive 特润 · Dermcare 14 款', o('QV_05_qv_intensive_range.jpg'), '14 款怎么选', o('QV_06_model_with_qv_lotion.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv04', Q, s(Q, 'qvy186090'), 'QV Ceramides', '神经酰胺，护住皮肤屏障', '洁面 · 乳液 · 面霜 6 款', s(Q, 'qv186091'), '6 款怎么选', s(Q, 'qvy186092'), s(Q, 'qvy186091')),
 L('qv05', Q, o('QV_03_qv_face_range.jpg'), 'QV Face Cleanse', '温和洗脸，卸妆湿巾', '洁面 · 卸妆湿巾 6 款', s(Q, 'qv95539'), '6 款怎么选', o('QV_10_model_face_cream.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv06', Q, o('QV_10_model_face_cream.jpg'), 'QV Face Care', '日霜、面霜、精华、眼霜', 'QV Face 8 款', s(Q, 'qv191996'), '8 款怎么选', o('QV_03_qv_face_range.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv07', Q, s(Q, 'qv305375'), 'QV Hand Cream · Lip Balm', '手和嘴唇，随身带', '护手霜 · 润唇膏 3 款', s(Q, 'qv1490'), '3 款怎么选', o('QV_06_model_with_qv_lotion.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv08', Q, o('QV_09_model_shoulder_lotion.jpg'), 'QV Naked Roll-on', '无香走珠，清爽', '止汗 · 除味 2 款', s(Q, 'qvx339563'), '2 款怎么选', o('QV_06_model_with_qv_lotion.jpg'), o('QV_11_texture_drops.jpg')),
 L('qv09', Q, s(Q, 'qv68439'), 'QV Hair', '温和洗发护发', '洗发 · 护发素 8 款', s(Q, 'qv68556'), '8 款怎么选', o('QV_12_baby_qv_lifestyle.jpg'), o('QV_11_texture_drops.jpg')),
 L('wd01', W, o('Weleda_01_product_skin_food.jpg'), 'Skin Food', '1926 年起的万用霜', 'Skin Food · Skin Food Light', o('Weleda_02_texture_skin_food.jpg'), '4 款怎么选', s(W, 'wdy57451'), o('Weleda_08_texture_skin_food_light.jpg')),
 L('wd02', W, s(W, 'wdy192126'), 'Skin Food Face', 'Skin Food 脸部护理', '洁面 · 精华 · 日霜 · 晚霜', s(W, 'wd192125'), '4 款怎么选', s(W, 'wdy167872', (0, .14, 1, 1)), o('Weleda_09_product_super_serum.jpg')),
 L('wd03', W, o('Weleda_15_model_lip_balm.jpg', None, .35), 'Body · Lip', '身体油、身体霜和润唇', '身体和唇部 7 款', o('Weleda_10_product_stretch_mark_oil.jpg'), '7 款怎么选', o('Weleda_11_stretch_mark_oil_lifestyle.jpg'), o('Weleda_02_texture_skin_food.jpg')),
 L('wd04', W, s(W, 'wdy66422'), 'Calendula Baby', '金盏花，给宝宝的温和护理', '宝宝护臀霜 · 洗护 5 款', o('Weleda_12_product_calendula_nappy_cream.jpg'), '5 款怎么选', s(W, 'wdx61746'), o('Weleda_13_calendula_botanical.jpg')),
 L('cica1', 'LaRochePosay', o('LaRochePosay_02_model_cicaplast_balm_face.jpg', (0, .48, .58, 1), .4), 'Cicaplast B5', '干燥不适的皮肤，先抹一层', 'Cicaplast B5 舒缓系列 5 款', s('LaRochePosay', 'baume100'), '5 款怎么选',
   o('LaRochePosay_05_cicaplast_spray_in_hand.jpg', (0, 0, .55, 1), .5), o('LaRochePosay_03_texture_cicaplast_balm.jpg', (0, 0, 1, .55))),
]
