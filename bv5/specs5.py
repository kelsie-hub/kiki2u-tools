# Batch 5 brands (10 Dec 2026): Thayers, Antipodes, essano, BOOST LAB, BUBBLE.
# Photos: official sites via the iMac (brand_official_b2_03a/b/c; Bubble from Priceline pages) + our pack shots in lrp/src (src_*.jpg).
# Left out: items we don't sell (Antipodes Hallelujah, essano Hydration+ exfoliant, Scalp Balance), boxes/labels with claim text, baked English callouts (cropped).
import brandbuild as BB
from brandbuild import Br
from specs4 import s, o
BB.STY.update({
 'Thayers': Br(key='Thayers', name='THAYERS', fam='noto-serif-sc', wh=700, wb=400, ink=(40, 30, 30), acc=(190, 18, 40), bg=(255, 255, 255), bg2=(250, 240, 238), dark=(120, 12, 26),
               line=(238, 220, 218), enf='serif', upper=True, tr=1, al='l', mx=52, r=0, btn='fill', logot='THAYERS', logof='serif', logotr=3, bar=(190, 18, 40)),
 'Antipodes': Br(key='Antipodes', name='Antipodes', fam='noto-serif-sc', wh=500, wb=400, ink=(30, 52, 40), acc=(46, 96, 64), bg=(248, 245, 237), bg2=(235, 240, 228), dark=(24, 48, 34),
                 line=(220, 226, 210), enf='serif', upper=False, tr=0, al='m', mx=56, r=0, btn='outline', logot='ANTIPODES', logof='serif', logotr=4, bar=None),
 'essano': Br(key='essano', name='essano', fam='noto-sans-sc', wh=500, wb=400, ink=(28, 26, 28), acc=(122, 32, 64), bg=(245, 241, 239), bg2=(236, 230, 226), dark=(28, 26, 28),
              line=(226, 218, 214), enf='sansb', upper=False, tr=0, al='l', mx=52, r=24, btn='pill', logot='essano', logof='sansb', logotr=0, bar=None),
 'BoostLab': Br(key='BoostLab', name='BOOST LAB', fam='noto-sans-sc', wh=500, wb=400, ink=(34, 36, 40), acc=(70, 104, 146), bg=(250, 250, 248), bg2=(232, 240, 248), dark=(34, 36, 40),
                line=(222, 228, 234), enf='sansb', upper=True, tr=2, al='l', mx=52, r=4, btn='outline', logot='BOOST LAB', logof='sansb', logotr=3, bar=None),
 'Bubble': Br(key='Bubble', name='BUBBLE', fam='noto-sans-sc', wh=700, wb=400, ink=(18, 52, 140), acc=(250, 96, 30), bg=(236, 247, 255), bg2=(255, 241, 230), dark=(18, 52, 140),
              line=(206, 228, 246), enf='sansb', upper=True, tr=1, al='m', mx=48, r=28, btn='pill', logot='BUBBLE', logof='sansb', logotr=4, bar=None),
})
BB.BRAND.update({
 'Thayers': dict(img=o('Thayers_09_pouring_toner.jpg'), h='美国植物配方老品牌', one='THAYERS 由 Henry Thayer 在美国马萨诸塞州剑桥创立，代表作是无酒精金缕梅爽肤水。',
                 pts=[('1855', '植物萃取液获纽约美国学会银奖'), ('1989', '推出无酒精金缕梅爽肤水'), ('2012', '加入本地种植的有机金缕梅和芦荟')]),
 'Antipodes': dict(img=o('Antipodes_08_avocado_botanical.jpg'), h='2004 年，新西兰', one='Antipodes 2004 年在新西兰创立，新西兰创立、新西兰所有、新西兰制造，用新西兰本土植物成分。',
                   pts=[('2004', 'Elizabeth Barbalich 创立'), ('18 个月', '每款产品研发长的要 18 个月'), ('40+', '从 6 款配方到 40 多个国家有售')]),
 'essano': dict(img=o('essano_01_collagen_boost_range_shelf.jpg'), h='新西兰奥克兰的天然护肤', one='essano 来自新西兰奥克兰，2013 年起由自家工厂和配方师做出整个天然护肤系列。',
                pts=[('2000', '母公司 Mix 在南奥克兰创立'), ('2013', '自家工厂和配方师，花 18 个月做出 essano'), ('8,000+', '8 个市场 8,000 多家店有售')]),
 'BoostLab': dict(img=o('BoostLab_02_range_lineup.jpg'), h='澳洲夫妻创立的精华品牌', one='BOOST LAB 由澳洲夫妻 Craig 和 Lisa Schweighoffer 创立，精华都在澳洲配制。',
                  pts=[('澳洲', '精华在澳洲配制'), ('7 支', '按肌肤需要分的 7 支精华'), ('理念', 'high glow, for low effort')]),
 'Bubble': dict(img=o('Bubble_05_slam_dunk_lifestyle.jpg'), h='给年轻肌肤做的护肤', one='BUBBLE 是美国护肤品牌，和 6,000 位青少年和年轻人一起做出来，男女都能用。',
                pts=[('6,000', '位青少年和年轻人参与'), ('14–24', '岁的测试者'), ('1%', '收入捐给关注年轻人心理健康的公益组织')]),
})
TY, A, E, BL, BU = 'Thayers', 'Antipodes', 'essano', 'BoostLab', 'Bubble'
def L(id, brand, hero, en, h1, h1s, key, key_t, how, tex): return dict(id=id, brand=brand, hero=hero, en=en, h1=h1, h1s=h1s, key=key, key_t=key_t, how=how, tex=tex)
SP = [
 L('ty01', TY, o('Thayers_03_product_rose_petal_toner.jpg', (0, 0, 1, .5), .3), 'Witch Hazel Toner', '无酒精金缕梅爽肤水', '玫瑰 · 无香 · 牛奶爽肤水 · 2% 果酸', o('Thayers_04_product_unscented_toner.jpg', (0, 0, 1, .5), .3), '4 款怎么选', o('Thayers_09_pouring_toner.jpg'), o('Thayers_05_product_hydrating_milky_toner.jpg', (0, 0, 1, .5), .3)),
 L('ty02', TY, o('Thayers_02_milky_collection_lineup.jpg'), 'Milky Cleanser · Moisturiser', '洗脸和保湿，温和日常', '牛奶洁面 · 保湿乳液 · 打发面霜', o('Thayers_12_product_80h_moisturiser.jpg'), '3 款怎么选', o('Thayers_11_model_cleansing.jpg', None, .4), o('Thayers_13_moisturiser_texture.jpg', (0, 0, 1, .32))),
 L('ap01', A, s(A, 'ap185143'), 'Cleansers', '早晚洗脸，按肤质选', '维C洁面 · 控油洁面 · 磨砂洁面', s(A, 'ap822876'), '3 款怎么选', s(A, 'ap169702'), o('Antipodes_03_texture_cleanser.jpg')),
 L('ap02', A, o('Antipodes_04_product_glow_vitamin_c_serum.jpg'), 'Vitamin C', '维C系列，早上用', '爽肤水 · 精华 · 面膜', s(A, 'ap87462'), '3 款怎么选', o('Antipodes_05_model_serum_dropper.jpg', None, .4), o('Antipodes_06_rosehip_botanical.jpg')),
 L('ap03', A, o('Antipodes_05_model_serum_dropper.jpg', None, .4), 'Serums · Face Oils', '一滴精华，一层面油', '精华 4 款 · 面部油 1 款', s(A, 'ap195117'), '5 款怎么选', s(A, 'ap483648'), o('Antipodes_06_rosehip_botanical.jpg')),
 L('ap04', A, o('Antipodes_09_product_ceramide_souffle.jpg'), 'Day Creams', '早上一层日霜', '6 款日霜', s(A, 'ap483753'), '6 款怎么选', o('Antipodes_10_model_face_cream.jpg', None, .4), o('Antipodes_03_texture_cleanser.jpg')),
 L('ap05', A, o('Antipodes_07_product_avocado_pear_night_cream.jpg'), 'Night Creams', '晚上一层，睡醒水润', '3 款晚霜', s(A, 'ap18877'), '3 款怎么选', o('Antipodes_10_model_face_cream.jpg', None, .4), o('Antipodes_08_avocado_botanical.jpg')),
 L('ap06', A, s(A, 'ap192181'), 'Eye · Hand & Body', '眼部和手部身体', '眼部凝胶 · 眼霜 · 护手身体霜', s(A, 'ap483796'), '3 款怎么选', o('Antipodes_10_model_face_cream.jpg', None, .4), o('Antipodes_03_texture_cleanser.jpg')),
 L('ap07', A, o('Antipodes_12_product_shampoo_bottle.jpg'), 'Hair Care', '新西兰植物洗护发', '洗发水 3 · 护发素 3 · 发膜 1', o('Antipodes_11_product_lime_caviar_hair_mask.jpg'), '7 款怎么选', o('Antipodes_13_model_hair_care.jpg'), o('Antipodes_03_texture_cleanser.jpg')),
 L('ap08', A, s(A, 'ap87463'), 'Supernatural SPF 50+', '每天出门前一层', '氧化锌防晒霜 SPF50+', o('Antipodes_15_model_sunscreen.jpg', (.2, 0, .9, 1)), '这款怎么用', o('Antipodes_15_model_sunscreen.jpg', (.2, 0, .9, 1)), o('Antipodes_15_model_sunscreen.jpg', (.45, .3, .85, 1))),
 L('es01', E, o('essano_03_model_collagen_serum.jpg', None, .35), 'Collagen Boost', '胶原系列，日晚搭配', '卸妆油 · 精华 · 面油 · 眼霜 · 日霜 · 晚霜', o('essano_02_product_collagen_firming_serum.jpg'), '6 款怎么选', o('essano_05_collagen_cream_in_hand.jpg'), o('essano_08_texture_hydration.jpg')),
 L('es02', E, s(E, 'es167945'), 'Hydration+', '玻尿酸保湿，洗到涂一套', '洁面 · 爽肤水 · 精华 · 面霜', s(E, 'es192106'), '4 款怎么选', o('essano_08_texture_hydration.jpg'), o('essano_08_texture_hydration.jpg')),
 L('es03', E, o('essano_09_product_vitamin_c_super_serum.jpg'), 'Super Glow Vitamin C', '维C系列，早上一层', '面部油 · 精华 · 面霜', o('essano_11_vitamin_c_facial_oil_orange.jpg'), '3 款怎么选', o('essano_10_vitamin_c_serum_in_hand.jpg'), o('essano_08_texture_hydration.jpg')),
 L('es04', E, o('essano_12_product_rosehip_oil.jpg'), 'Organic Rosehip Oil', '一支油，脸和身体都能用', '20mL · 45mL', o('essano_13_rosehip_oil_dropper.jpg'), '2 款怎么选', o('essano_13_rosehip_oil_dropper.jpg'), o('essano_13_rosehip_oil_dropper.jpg', (.3, 0, 1, .6))),
 L('es05', E, s(E, 'es190137'), 'Expertise Hydration + Shine', '保湿亮泽洗护', '洗发水 · 护发素 · 顺发喷雾', s(E, 'es190138'), '3 款怎么选', s(E, 'es196026'), o('essano_08_texture_hydration.jpg')),
 L('es06', E, s(E, 'es190139'), 'Expertise Bonding Repair', '强韧洗护', '洗发水 · 护发素 · 免洗护发乳', s(E, 'es190140'), '3 款怎么选', s(E, 'es190148'), o('essano_08_texture_hydration.jpg')),
 L('es07', E, s(E, 'es190142'), 'Expertise Growth + Volume', '丰盈蓬松和头皮护理', '洗发水 · 护发素 · 头皮精华 · 喷雾 · 洗前护理', s(E, 'es190147'), '5 款怎么选', s(E, 'es190149'), o('essano_08_texture_hydration.jpg')),
 L('bl01', BL, o('BoostLab_05_model_with_serums.jpg', None, .3), 'Serums', '7 支精华，按需要选', '7 款精华 30mL', o('BoostLab_04_serum_dropper.jpg'), '7 款怎么选', o('BoostLab_04_serum_dropper.jpg'), s(BL, 'bl67325')),
 L('bl02', BL, o('BoostLab_06_product_hydrating_cleanser_foam.jpg'), 'Cleanse · Prep', '卸妆、洗脸、爽肤', '卸妆油 · 洁面 · 爽肤水', o('BoostLab_07_cream_cleanser_texture.jpg'), '4 款怎么选', s(BL, 'bl94506'), s(BL, 'bl97595')),
 L('bl03', BL, o('BoostLab_09_eye_cream_lifestyle.jpg'), 'Eye Care', '眼部精华、眼霜和眼膜贴', '3 款眼部护理', o('BoostLab_09_eye_cream_lifestyle.jpg', (0, 0, 1, .75)), '3 款怎么选', s(BL, 'bl67328'), s(BL, 'bl67328')),
 L('bl04', BL, o('BoostLab_10_collagen_boosters_pearls.jpg'), 'Moisturise · Face Oil', '面霜、面油和精华珠', '日霜 · 晚霜 · 面油 · 精华珠', s(BL, 'bl188831'), '4 款怎么选', o('BoostLab_11_booster_in_hand.jpg', (.5, 0, 1, 1)), s(BL, 'bl188831')),
 L('bl05', BL, o('BoostLab_13_model_neck_care.jpg', None, .3), 'Neck · Patches', '颈部护理和硅胶贴', '颈部精华 · 颈霜 · 硅胶贴 2 款', o('BoostLab_13_model_neck_care.jpg', (.2, 0, .8, 1), .3), '4 款怎么选', s(BL, 'bl95697'), s(BL, 'bl67328')),
 L('bl06', BL, o('BoostLab_15_cooling_face_mist.jpg'), 'Hand · Lip · Mist', '护手、润唇、随时喷一下', '护手霜 · 润唇精华 · 保湿喷雾', o('BoostLab_14_hand_cream_texture.jpg'), '3 款怎么选', o('BoostLab_15_cooling_face_mist.jpg', (0, 0, 1, .6)), o('BoostLab_14_hand_cream_texture.jpg', (0, 0, 1, .45))),
 L('bl07', BL, o('BoostLab_16_product_sun_drops_spf50.jpg'), 'Sun Drops SPF50+', '每天出门前一层', '防晒精华 SPF50+ 85mL', o('BoostLab_17_spf_serum_texture.jpg'), '这款怎么用', o('BoostLab_17_spf_serum_texture.jpg'), o('BoostLab_17_spf_serum_texture.jpg', (0, .6, 1, 1))),
 L('bu01', BU, o('Bubble_01_product_fresh_start_gel_cleanser.jpg'), 'Cleanse', '早晚洗脸，温和不紧绷', '洁面 2 款 · 卸妆 2 款', s(BU, 'bu90043'), '4 款怎么选', o('Bubble_02_model_cleanser.jpg', (0, .3, 1, 1)), s(BU, 'bu90044')),
 L('bu02', BU, o('Bubble_13_product_cosmic_silk_milky_toner.jpg'), 'Tone · Treat', '爽肤水和精华', '喷雾 · 牛奶爽肤水 · 精华 · 面油', s(BU, 'bu88124'), '4 款怎么选', s(BU, 'bu88111'), o('Bubble_14_milky_toner_texture.jpg', (.45, 0, 1, .55))),
 L('bu03', BU, o('Bubble_04_product_slam_dunk_moisturiser.jpg'), 'Moisturise', '面霜和睡眠面膜', '面霜 5 款 · 睡眠面膜 1 款', o('Bubble_06_product_soft_swerve_barrier_balm.jpg'), '6 款怎么选', o('Bubble_05_slam_dunk_lifestyle.jpg'), o('Bubble_07_barrier_balm_open_jar.jpg')),
 L('bu04', BU, o('Bubble_09_product_tell_all_lip_balm.jpg'), 'Lip Care', '润唇膏和唇蜜', '润唇膏 2 款 · 唇蜜 2 款', s(BU, 'bu94609'), '4 款怎么选', o('Bubble_10_model_lip_balm.jpg', (0, .25, 1, 1)), s(BU, 'bu94608')),
 L('bu05', BU, o('Bubble_11_product_morning_rays_eye_cream.jpg'), 'Eye · Sets', '眼霜和保湿两件套', '眼霜 2 款 · 两件套', s(BU, 'bu90911'), '3 款怎么选', s(BU, 'bu89662'), o('Bubble_12_eye_cream_texture.jpg', (0, 0, .62, .62))),
]
