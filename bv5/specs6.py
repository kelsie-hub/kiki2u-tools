# Batch 6 brands (10 Dec 2026): Hey Bud, Dr. LeWinn's, Lucas' Papaw, Dermal Therapy, DermaVeen.
# Photos: official sites via the iMac (brand_official_b2_04a–d) + our pack shots (src_*.jpg).
# Left out: award badges, "visible results"/"clinically proven" banners, before/after, baked headline banners.
# Hey Bud: hemp = 火麻籽油 only, never the other word; no drug puns.
import brandbuild as BB
from brandbuild import Br
from specs4 import o
import os
from PIL import Image
_S = os.path.dirname(os.path.abspath(__file__)); _SRC = os.path.join(_S, '..', 'lrp', 'src'); _OFF = os.path.join(_S, '..', 'brand_off')
def s(brand, k, crop=None, ay=.5):
    # whole pack on a white 1.45:1 card, so slots show the full pack small instead of a zoomed box with printed claim lines
    n = f'pad_{k}.jpg'; p = os.path.join(_OFF, brand, n)
    if not os.path.exists(p):
        q = os.path.join(_SRC, k + '_w.png') if os.path.exists(os.path.join(_SRC, k + '_w.png')) else os.path.join(_SRC, k + '.png')
        im = Image.open(q).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im).convert('RGB')
        H = 1200; W = int(H * 1.45); z = min(H * .86 / im.height, W * .8 / im.width); im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS)
        c = Image.new('RGB', (W, H), 'white'); c.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); c.save(p, quality=92)
    return (n, crop, ay)
BB.STY.update({
 'HeyBud': Br(key='HeyBud', name='hey bud.', fam='noto-sans-sc', wh=700, wb=400, ink=(36, 60, 30), acc=(98, 150, 50), bg=(244, 248, 238), bg2=(226, 240, 206), dark=(36, 60, 30),
              line=(214, 230, 196), enf='sansb', upper=False, tr=0, al='l', mx=48, r=26, btn='pill', logot='hey bud.', logof='sansb', logotr=0, bar=None),
 'DrLeWinns': Br(key='DrLeWinns', name="Dr. LeWinn's", fam='noto-serif-sc', wh=600, wb=400, ink=(40, 40, 46), acc=(196, 40, 70), bg=(255, 255, 255), bg2=(246, 242, 238), dark=(40, 40, 46),
                 line=(226, 222, 220), enf='serif', upper=False, tr=0, al='m', mx=56, r=0, btn='outline', logot="Dr.LeWinn's", logof='serif', logotr=0, bar=None),
 'LucasPapaw': Br(key='LucasPapaw', name="Lucas' Papaw", fam='noto-sans-sc', wh=700, wb=400, ink=(30, 24, 22), acc=(214, 30, 30), bg=(255, 255, 255), bg2=(252, 236, 232), dark=(150, 16, 16),
                  line=(240, 214, 210), enf='sansb', upper=True, tr=1, al='l', mx=48, r=0, btn='fill', logot="LUCAS' PAPAW", logof='sansb', logotr=2, bar=(214, 30, 30)),
 'DermalTherapy': Br(key='DermalTherapy', name='Dermal Therapy', fam='noto-sans-sc', wh=700, wb=400, ink=(14, 50, 96), acc=(0, 150, 214), bg=(255, 255, 255), bg2=(232, 245, 252), dark=(14, 50, 96),
                     line=(208, 232, 246), enf='sansb', upper=True, tr=1, al='l', mx=48, r=12, btn='fill', logot='DERMAL THERAPY', logof='sansb', logotr=2, bar=(0, 150, 214)),
 'DermaVeen': Br(key='DermaVeen', name='DermaVeen', fam='noto-sans-sc', wh=600, wb=400, ink=(22, 70, 50), acc=(30, 104, 76), bg=(250, 249, 244), bg2=(226, 238, 230), dark=(22, 70, 50),
                 line=(214, 228, 218), enf='sansb', upper=False, tr=0, al='l', mx=52, r=16, btn='pill', logot='DERMAVEEN', logof='sansb', logotr=2, bar=None),
})
BB.BRAND.update({
 'HeyBud': dict(img=o('HeyBud_01_range_bathroom.jpg'), h='2018 年，3 个澳洲高中好友', one='Hey Bud 2018 年由 3 个澳洲高中好友创立，主打火麻籽油护肤。',
                pts=[('2018', '3 个高中好友拿 3 万澳元起步'), ('头一款', '火麻籽油泥膜，500 件试产很快卖完'), ('2021', '拿到 200 万澳元投资')]),
 'DrLeWinns': dict(img=o('DrLeWinns_05_pearls_jar_lifestyle.jpg'), h='澳洲配制的护肤', one="Dr. LeWinn's 是澳洲上市公司 McPherson's 旗下的护肤品牌，配方在澳洲做，针对澳洲的强日照和气候。",
                   pts=[("McPherson's", '澳洲上市公司旗下品牌'), ('澳洲配制', '「Australia is beautiful, but brutal on our skin」'), ('主打', '给所有女性的日常护肤')]),
 'LucasPapaw': dict(img=o('LucasPapaw_03_heritage_house.jpg'), h='布里斯班的家族木瓜膏', one="Lucas' Papaw 木瓜膏由 Lucas 家族在布里斯班做出来，今天仍由他的后人在布里斯班生产。",
                    pts=[('1886', 'Thomas Pennington Lucas 搬到布里斯班'), ('家族', '后人在布里斯班 Acacia Ridge 生产'), ('2009', '入选昆士兰 Q150 代表（创新与发明类）')]),
 'DermalTherapy': dict(img=o('DermalTherapy_05_lifestyle_body_lotion.jpg'), h='1998 年起的澳洲家族品牌', one='Dermal Therapy 1998 年由 Shelley 和 Steve Sher 夫妻在澳洲一间公寓的小卧室里创立。',
                       pts=[('1998', '在公寓的第二间卧室里起步'), ('润唇膏', '早期一支润唇膏在澳洲门店很受欢迎'), ('今天', '澳洲 40 名员工的家族品牌')]),
 'DermaVeen': dict(img=o('DermaVeen_02_range_lineup.jpg'), h='澳洲燕麦护肤', one='DermaVeen 是澳洲燕麦护肤品牌，用细磨天然燕麦（Avena sativa），给干燥、敏感肌和全家用。',
                   pts=[('燕麦', '细磨天然燕麦 Avena sativa'), ('不加', '香精、对羟基苯甲酸酯、羊毛脂、人工色素、酒精'), ('全家', '沐浴、身体、面部、头发、宝宝、防晒')]),
})
HB, DL, LP, DT, DV = 'HeyBud', 'DrLeWinns', 'LucasPapaw', 'DermalTherapy', 'DermaVeen'
def L(id, brand, hero, en, h1, h1s, key, key_t, how, tex): return dict(id=id, brand=brand, hero=hero, en=en, h1=h1, h1s=h1s, key=key, key_t=key_t, how=how, tex=tex)
SP = [
 L('hb01', HB, o('HeyBud_04_product_gel_cleanser.jpg'), 'Cleanse · Tone · Exfoliate', '早晚洗脸，清爽不紧绷', '洁面 · 爽肤水 · 去角质', o('HeyBud_06_cleanser_grapefruit.jpg'), '6 款怎么选', o('HeyBud_05_gel_cleanser_in_hand.jpg'), o('HeyBud_06_cleanser_grapefruit.jpg', (.5, 0, 1, .6))),
 L('hb02', HB, o('HeyBud_03_serum_dropper.jpg'), 'Serums', '7 支精华，按需要选', '7 款精华', o('HeyBud_07_product_niacinamide_serum.jpg'), '7 款怎么选', o('HeyBud_08_serum_lifestyle.jpg'), o('HeyBud_08_serum_lifestyle.jpg', (.1, .2, .9, .9))),
 L('hb03', HB, o('HeyBud_09_product_gel_moisturiser.jpg'), 'Moisturise · Eye · Oil', '面霜、眼霜和面油', '8 款保湿', o('HeyBud_10_moisturiser_in_hand.jpg'), '8 款怎么选', o('HeyBud_10_moisturiser_in_hand.jpg'), o('HeyBud_08_serum_lifestyle.jpg', (.1, .2, .9, .9))),
 L('hb04', HB, o('HeyBud_02_mask_jar_with_brush.jpg'), 'Masks', '每周敷一次', '3 款面膜', s(HB, 'hb184831'), '3 款怎么选', o('HeyBud_02_mask_jar_with_brush.jpg'), s(HB, 'hb192005')),
 L('hb05', HB, o('HeyBud_11_product_blemish_buds.jpg', (0, 0, 1, .5), .3), 'Patches · Cleansing Pads', '小贴片，随身带', '贴片 · 洁面巾 6 款', o('HeyBud_12_pimple_patches_in_hand.jpg', (0, 0, 1, .45), .3), '6 款怎么选', s(HB, 'hb90769'), s(HB, 'hb167911')),
 L('hb06', HB, o('HeyBud_13_hair_care_range.jpg'), 'Hair Care', '火麻籽油洗护发', '4 款头发护理', o('HeyBud_14_shampoo_pour.jpg'), '4 款怎么选', o('HeyBud_14_shampoo_pour.jpg'), o('HeyBud_14_shampoo_pour.jpg', (.4, .5, 1, 1))),
 L('hb07', HB, o('HeyBud_16_lip_balms_sky.jpg'), 'Lip Balm', '随身一支，嘴唇不干', '3 色润唇膏', o('HeyBud_15_product_lip_balms.jpg'), '3 款怎么选', o('HeyBud_15_product_lip_balms.jpg'), o('HeyBud_15_product_lip_balms.jpg', (0, 0, 1, .4))),
 L('hb08', HB, o('HeyBud_01_range_bathroom.jpg'), 'Skincare Sets', '一套搞定日常', '4 款护肤套装', s(HB, 'hb90767'), '4 款怎么选', o('HeyBud_05_gel_cleanser_in_hand.jpg'), o('HeyBud_06_cleanser_grapefruit.jpg', (.5, 0, 1, .6))),
 L('dl01', DL, o('DrLeWinns_02_product_foaming_mousse_cleanser.jpg'), 'Cleanse · Remove · Tone', '洗脸、卸妆、爽肤', '7 款清洁', o('DrLeWinns_03_product_micellar_wipes.jpg'), '7 款怎么选', s(DL, 'dl32656'), s(DL, 'dl31818')),
 L('dl02', DL, o('DrLeWinns_05_pearls_jar_lifestyle.jpg'), 'Plump + Lift', 'Plump + Lift 日晚搭配', '精华珠 · 精华 · 日霜 · 晚霜 · 眼霜', o('DrLeWinns_10_product_restorative_day_cream.jpg'), '8 款怎么选', o('DrLeWinns_08_serum_lifestyle.jpg'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('dl03', DL, s(DL, 'dl69211'), 'Smooth + Firm', 'Smooth + Firm 系列', '6 款日常护理', s(DL, 'dl69214'), '6 款怎么选', s(DL, 'dl69811'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('dl04', DL, s(DL, 'dl427503'), 'Hydrate + Nourish', 'Hydrate + Nourish 系列', '4 款滋养', s(DL, 'dl427501'), '4 款怎么选', s(DL, 'dl427502'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('dl05', DL, s(DL, 'dl31675'), 'Brighten + Even', 'Brighten + Even 系列', '2 款果酸护理', s(DL, 'dl31676'), '2 款怎么选', s(DL, 'dl31676'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('dl06', DL, o('DrLeWinns_12_product_barrier_protect_cream.jpg'), 'Barrier Protect', '屏障系列，干燥换季用', '面霜 · 喷雾', o('DrLeWinns_13_product_ceramide_mist.jpg'), '2 款怎么选', o('DrLeWinns_13_product_ceramide_mist.jpg'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('dl07', DL, o('DrLeWinns_14_product_glass_skin_mask.jpg', (0, 0, 1, .62), .3), 'Masks', '面膜和眼膜', '4 款面膜', s(DL, 'dl37405'), '4 款怎么选', s(DL, 'dl37406'), o('DrLeWinns_06_pearls_texture.jpg')),
 L('lp01', LP, o('LucasPapaw_11_product_75g_jar.jpg'), "Lucas' Papaw Ointment", '一支红管，全家常备', '15g · 25g · 75g · 200g', o('LucasPapaw_05_product_15g_tube_applicator.jpg'), '4 款怎么选', o('LucasPapaw_06_lips_tube_model.jpg', None, .3), o('LucasPapaw_08_tube_closeup.jpg', (0, 0, 1, .4))),
 L('dt01', DT, o('DermalTherapy_01_product_very_dry_skin_lotion.jpg'), 'Very Dry Skin', '特别干的皮肤，尿素护理', '身体乳 · 身体霜 · 沐浴露 6 款', o('DermalTherapy_03_product_very_dry_skin_cream.jpg'), '6 款怎么选', o('DermalTherapy_05_lifestyle_body_lotion.jpg'), s(DT, 'dt1478')),
 L('dt02', DT, s(DT, 'dt199970'), 'Sensitive Skin', '敏感肌身体护理', '9 款身体护理', s(DT, 'dt316237'), '9 款怎么选', o('DermalTherapy_05_lifestyle_body_lotion.jpg'), s(DT, 'dt199969')),
 L('dt03', DT, o('DermalTherapy_05_lifestyle_body_lotion.jpg'), 'Hand Cream', '尿素护手霜', '3 款护手霜', s(DT, 'dt360376'), '3 款怎么选', s(DT, 'dt31702'), s(DT, 'dt59330')),
 L('dt04', DT, o('DermalTherapy_10_lifestyle_feet.jpg'), 'Foot Care', '脚跟干裂，晚上抹一层', '9 款足部护理', o('DermalTherapy_08_product_heel_magic.jpg'), '9 款怎么选', o('DermalTherapy_07_product_foot_leg_cream.jpg'), o('DermalTherapy_10_lifestyle_feet.jpg')),
 L('dt05', DT, o('DermalTherapy_15_product_daily_face_cleanser.jpg'), 'Face', '面部洁面和面霜', '6 款面部护理', o('DermalTherapy_02_product_very_dry_face_cream.jpg'), '6 款怎么选', s(DT, 'dt167896'), s(DT, 'dt184677')),
 L('dt06', DT, s(DT, 'dt189830'), 'Blemish Care', '偏油皮肤的日常护理', '5 款', s(DT, 'dt189832'), '5 款怎么选', s(DT, 'dt189831'), s(DT, 'dt167355')),
 L('dt07', DT, o('DermalTherapy_12_product_overnight_lip_repair.jpg', (0, 0, 1, .55), .3), 'Lip Care', '润唇膏和唇部护理', '15 款唇部护理', s(DT, 'dt307831'), '15 款怎么选', s(DT, 'dt44342'), s(DT, 'dt52125')),
 L('dt08', DT, o('DermalTherapy_13_product_tinted_lip_rose_pink.jpg'), 'Tinted Lip Balm', '带一点颜色的润唇膏', '4 色', o('DermalTherapy_14_product_tinted_lip_mocha_brown.jpg'), '4 款怎么选', s(DT, 'dt90866'), s(DT, 'dt90867')),
 L('dt09', DT, s(DT, 'dt55243'), 'Scalp · Hair', '头皮和头发护理', '4 款', s(DT, 'dt55242'), '4 款怎么选', s(DT, 'dt65524'), s(DT, 'dt65523')),
 L('dt10', DT, o('DermalTherapy_17_product_crystal_deodorant.jpg'), 'Deodorant · Anti-chafe', '香体和防磨', '5 款', s(DT, 'dt570575'), '5 款怎么选', s(DT, 'dt190256'), s(DT, 'dt75625')),
 L('dt11', DT, s(DT, 'dt167895'), 'Face SPF50', '每天出门前一层', '2 款面部防晒', s(DT, 'dt169307'), '2 款怎么选', s(DT, 'dt169307'), s(DT, 'dt167895')),
 L('dt12', DT, o('DermalTherapy_05_lifestyle_body_lotion.jpg'), 'Oatmeal', '燕麦舒缓保湿', '5 款燕麦护理', o('DermalTherapy_05_lifestyle_body_lotion.jpg', (.45, 0, 1, 1)), '5 款怎么选', o('DermalTherapy_05_lifestyle_body_lotion.jpg', (0, 0, .6, 1)), o('DermalTherapy_05_lifestyle_body_lotion.jpg', (.2, .1, .8, .9))),
 L('dv01', DV, o('DermaVeen_05_lifestyle_lotion_loofah.jpg'), 'Daily Nourish', '每天洗完澡一抹', '沐浴露 · 身体乳 7 款', o('DermaVeen_03_product_daily_nourish_lotion.jpg'), '7 款怎么选', o('DermaVeen_06_lifestyle_shower.jpg', (0, 0, .55, 1), .3), o('DermaVeen_16_cream_texture_hand.jpg')),
 L('dv02', DV, o('DermaVeen_08_product_shower_bath_oil.jpg'), 'Extra Hydration', '特别干的皮肤用特润', '12 款身体护理', s(DV, 'dv388815'), '12 款怎么选', o('DermaVeen_16_cream_texture_hand.jpg'), o('DermaVeen_16_cream_texture_hand.jpg', (.3, 0, 1, .6))),
 L('dv03', DV, o('DermaVeen_10_product_face_moisturiser.jpg'), 'Face', '燕麦面部护理', '8 款面部护理', s(DV, 'dv44743'), '8 款怎么选', o('DermaVeen_11_face_morning_routine.jpg', (0, .25, 1, 1)), o('DermaVeen_16_cream_texture_hand.jpg')),
 L('dv04', DV, o('DermaVeen_13_product_hair_scalp_shampoo.jpg'), 'Hair + Scalp', '燕麦头皮洗护', '10 款洗护发', s(DV, 'dv43531'), '10 款怎么选', o('DermaVeen_12_hair_scalp_range.jpg', (0, .3, 1, 1)), o('DermaVeen_16_cream_texture_hand.jpg')),
 L('dv05', DV, o('DermaVeen_14_product_baby_moisturising_cream.jpg'), 'Baby', '宝宝燕麦洗护', '4 款宝宝护理', s(DV, 'dv185397'), '4 款怎么选', s(DV, 'dv185398'), o('DermaVeen_16_cream_texture_hand.jpg')),
 L('dv06', DV, o('DermaVeen_15_product_sensitive_sun_spf50.jpg'), 'Sensitive Sun SPF50+', '出门前一层燕麦防晒', '6 款防晒', s(DV, 'dv6907'), '6 款怎么选', s(DV, 'dv67891'), o('DermaVeen_16_cream_texture_hand.jpg')),
 L('dv07', DV, s(DV, 'dv307416'), 'Sensitive Relief', '敏感干燥，燕麦舒缓', '4 款', s(DV, 'dv63413'), '4 款怎么选', s(DV, 'dv274240'), o('DermaVeen_16_cream_texture_hand.jpg')),
]
