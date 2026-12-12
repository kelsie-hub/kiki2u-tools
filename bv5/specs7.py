# Batch 7 brands (10 Dec 2026): Clear Skincare, SKIN CONTROL, The Breakout Hack, The Jojoba Company, innisfree.
# Photos: official sites via the iMac (brand_official_b2_05a–d) + our pack shots padded on white (s()).
# Left out: award badges, clinic sale banners, before/after, % result tiles, baked claim bubbles (innisfree/SKIN CONTROL model shots cropped),
# items we don't sell (Clear Skincare range lineup, Jojoba body brush, innisfree black tea / hyaluronic skin / energy green tea).
import brandbuild as BB
from brandbuild import Br
from specs4 import o
from specs6 import s
BB.STY.update({
 'ClearSkincare': Br(key='ClearSkincare', name='Clear Skincare', fam='noto-sans-sc', wh=600, wb=400, ink=(28, 40, 60), acc=(18, 112, 214), bg=(255, 255, 255), bg2=(246, 241, 234), dark=(28, 40, 60),
                     line=(222, 226, 232), enf='sansb', upper=False, tr=0, al='l', mx=52, r=4, btn='fill', logot='Clear Skincare', logof='sansb', logotr=0, bar=(18, 112, 214)),
 'SkinControl': Br(key='SkinControl', name='SKIN CONTROL', fam='noto-sans-sc', wh=700, wb=400, ink=(20, 20, 24), acc=(96, 150, 220), bg=(255, 255, 255), bg2=(236, 240, 246), dark=(20, 20, 24),
                   line=(222, 224, 230), enf='sansb', upper=True, tr=1, al='m', mx=48, r=30, btn='pill', logot='SKIN CONTROL', logof='sansb', logotr=3, bar=None),
 'BreakoutHack': Br(key='BreakoutHack', name='the breakout hack.', fam='noto-sans-sc', wh=700, wb=400, ink=(60, 24, 24), acc=(238, 70, 70), bg=(255, 255, 255), bg2=(253, 234, 230), dark=(200, 50, 50),
                    line=(246, 214, 208), enf='sansb', upper=False, tr=0, al='l', mx=48, r=28, btn='pill', logot='the breakout hack.', logof='sansb', logotr=0, bar=None),
 'JojobaCompany': Br(key='JojobaCompany', name='The Jojoba Company', fam='noto-serif-sc', wh=600, wb=400, ink=(50, 40, 24), acc=(214, 160, 10), bg=(253, 249, 241), bg2=(248, 236, 208), dark=(70, 54, 20),
                     line=(236, 224, 196), enf='serif', upper=True, tr=2, al='m', mx=56, r=0, btn='outline', logot='THE JOJOBA COMPANY', logof='serif', logotr=3, bar=None),
 'Innisfree': Br(key='Innisfree', name='innisfree', fam='noto-sans-sc', wh=600, wb=400, ink=(24, 50, 36), acc=(20, 160, 100), bg=(255, 255, 255), bg2=(230, 245, 236), dark=(14, 110, 70),
                 line=(210, 234, 220), enf='sansb', upper=False, tr=0, al='l', mx=48, r=24, btn='pill', logot='innisfree', logof='sansb', logotr=1, bar=None),
})
CS, SC, BH, JC, IN = 'ClearSkincare', 'SkinControl', 'BreakoutHack', 'JojobaCompany', 'Innisfree'
BB.BRAND.update({
 CS: dict(img=o('ClearSkincare_06_serum_dropper.jpg'), h='1999 年起的澳洲肌肤护理连锁', one='Clear Skincare 1999 年起在澳洲做肌肤护理门店，现在澳洲和新西兰有 50 多家门店，也做自己的家用护肤系列。',
          pts=[('1999', '从皮肤护理门店起家'), ('50+', '澳洲和新西兰 50 多家门店'), ('标语', 'Live Your Best Skin')]),
 SC: dict(img=o('SkinControl_07_peel_pad_in_use.jpg'), h='悉尼父子一起做的痘痘贴', one='SKIN CONTROL 2018 年在悉尼起步，由 Michael Porter 和父亲 Graham Porter 一起创立，做澳洲自己的痘痘贴。',
          pts=[('2018', '悉尼起步，父子一起创立'), ('代表作', 'Pimple Patch AM + PM 日夜痘痘贴'), ('3000+', '澳洲 3000 多家门店有售（2024 年报道）')]),
 BH: dict(img=o('BreakoutHack_09_cleansers_model.jpg'), h='懂痘痘肌的澳洲本土护肤', one='The Breakout Hack 的创始人 Rachael 自己和痘痘相处了 13 年，想做一套真正懂痘痘肌的护肤；品牌以前叫 tbh Skincare。',
          pts=[('13 年', '创始人自己的痘痘肌经历'), ('甘蔗软管', '包装用甘蔗做的软管'), ('1,500', '种了 1,500 棵松树抵消排放')]),
 JC: dict(img=o('JojobaCompany_01_jojoba_farm.jpg'), h='自家农场种的澳洲荷荷巴', one='The Jojoba Company 在新南威尔士 Yenda 的家族农场种荷荷巴，2009 年由 Vicki Engsall 创立。',
          pts=[('2000', 'Yenda 农场种下 Wadi-Wadi 荷荷巴'), ('8 年', '等了 8 年，种子才成熟收成'), ('2009', 'Vicki Engsall 创立品牌')]),
 IN: dict(img=o('Innisfree_01_brand_green_tea_field.jpg', (0, 0, 1, .6)), h='来自济州岛的绿茶', one='innisfree 悦诗风吟 2000 年由韩国爱茉莉太平洋创立，名字来自叶芝的诗，成分来自济州岛。',
          pts=[('2000', '爱茉莉太平洋在韩国创立'), ('济州岛', '石头荒地亲手开成茶园'), ('2018', '6 月在澳洲开店')]),
})
def L(id, brand, hero, en, h1, h1s, key, key_t, how, tex): return dict(id=id, brand=brand, hero=hero, en=en, h1=h1, h1s=h1s, key=key, key_t=key_t, how=how, tex=tex)
SP = [
 L('cs01', CS, o('ClearSkincare_02_product_hydrating_gel_cleanser.jpg'), 'Cleansers · Toners', '洗脸和爽肤，两步打底', '2 款洁面 · 2 款爽肤水', o('ClearSkincare_04_product_daily_balancing_water.jpg'), '4 款怎么选', o('ClearSkincare_03_gel_texture.jpg'), o('ClearSkincare_03_gel_texture.jpg')),
 L('cs02', CS, o('ClearSkincare_08_product_moisture_cream.jpg'), 'Moisture+', '缺水的皮肤，一套保湿', '精华 · 面霜 · 面膜 · 眼部凝胶', s(CS, 'cs194019'), '5 款怎么选', o('ClearSkincare_09_cream_texture.jpg'), o('ClearSkincare_09_cream_texture.jpg')),
 L('cs03', CS, o('ClearSkincare_05_product_restoring_serum.jpg'), 'Serums 30mL', '6 支精华，按需要选', '烟酰胺 · 维C · 传明酸 · 多肽 · 乳酸', o('ClearSkincare_07_product_refining_serum.jpg'), '6 款怎么选', o('ClearSkincare_06_serum_dropper.jpg'), o('ClearSkincare_06_serum_dropper.jpg')),
 L('cs04', CS, o('ClearSkincare_10_product_brightening_eye_cream.jpg'), 'Moisturisers · Eye · Calming Gel', '面霜、眼霜和舒缓凝胶', '4 款日常护理', s(CS, 'cs194041'), '4 款怎么选', o('ClearSkincare_09_cream_texture.jpg'), s(CS, 'cs194039')),
 L('cs05', CS, o('ClearSkincare_11_product_brightening_minipeel.jpg'), 'Weekly Exfoliation', '每周一次的焕肤', '2 款护理液 · 1 款磨砂膏', o('ClearSkincare_16_product_microdermabrasion_exfoliant.jpg'), '3 款怎么选', o('ClearSkincare_03_gel_texture.jpg'), o('ClearSkincare_03_gel_texture.jpg')),
 L('cs06', CS, o('ClearSkincare_12_product_bb_cream_spf30.jpg'), 'BB Creams', '一支 BB，出门前抹匀', '浅色 · 自然色', o('ClearSkincare_13_bb_texture.jpg'), '3 款怎么选', o('ClearSkincare_13_bb_texture.jpg'), o('ClearSkincare_13_bb_texture.jpg')),
 L('cs07', CS, o('ClearSkincare_14_product_hydrating_sunscreen_spf50.jpg'), 'Hydrating Sunscreen SPF50+', '每天出门前一层', '防晒乳 SPF50+ 50mL', s(CS, 'cs193711'), '1 款', o('ClearSkincare_09_cream_texture.jpg'), o('ClearSkincare_09_cream_texture.jpg')),
 L('cs08', CS, o('ClearSkincare_05_product_restoring_serum.jpg'), 'Restoring Serum 1% Copper Peptide', '洁面后 2–3 滴，清爽好吸收', '1% 铜胜肽精华 30mL', s(CS, 'cs194018'), '1 款', o('ClearSkincare_06_serum_dropper.jpg'), o('ClearSkincare_06_serum_dropper.jpg')),
 L('sc01', SC, s(SC, 'sc60949'), 'Pimple Patch AM + PM', '白天一片，晚上一片', '日用 · 夜用 · 混合 · 大片', s(SC, 'sc60947'), '4 款怎么选', s(SC, 'sc60948'), s(SC, 'sc60950')),
 L('sc02', SC, o('SkinControl_04_flower_power_case.jpg'), 'Shaped Patches', '贴上去也好看', '派对 · 星星爱心 · 小花', s(SC, 'sc94219'), '3 款怎么选', s(SC, 'sc199719'), o('SkinControl_04_flower_power_case.jpg', (.1, .1, .9, .7))),
 L('sc03', SC, s(SC, 'sc195115'), 'Micro Dart · Zone Patches', '点阵贴和区域贴', '4 款', s(SC, 'sc199720'), '4 款怎么选', s(SC, 'sc188032'), s(SC, 'sc188031')),
 L('sc04', SC, o('SkinControl_07_peel_pad_in_use.jpg'), 'Spot Care · Cleanse · Exfoliate', '点涂、洗脸、擦棉片', '4 款', o('SkinControl_07_peel_pad_in_use.jpg', (0, 0, 1, .65), .3), '4 款怎么选', o('SkinControl_07_peel_pad_in_use.jpg'), s(SC, 'sc66175')),
 L('sc05', SC, o('SkinControl_09_glass_skin_mask_model.jpg'), 'Glass Skin Hydrogel Masks', '一片水凝胶面膜', '5 款', s(SC, 'sc94218'), '5 款怎么选', o('SkinControl_09_glass_skin_mask_model.jpg', (0, 0, 1, .7)), s(SC, 'sc168769')),
 L('sc06', SC, o('SkinControl_11_eye_masks_model.jpg'), 'Eye · Lip · Face Patches', '眼膜、唇膜和贴片', '5 款', s(SC, 'sc94216'), '5 款怎么选', o('SkinControl_11_eye_masks_model.jpg'), o('SkinControl_10_product_gel_eye_masks.jpg', (0, 0, 1, .4), .2)),
 L('sc07', SC, o('SkinControl_15_overnight_mask_model.jpg'), 'Glow Routine · Overnight Masks', '水光感，睡前敷一层', '6 款', o('SkinControl_14_product_sweet_dreams_mask.jpg'), '6 款怎么选', o('SkinControl_15_overnight_mask_model.jpg'), o('SkinControl_14_product_sweet_dreams_mask.jpg')),
 L('sc08', SC, s(SC, 'sc195129'), 'After Bite Patches', '夏天出门带一包', '24 片', s(SC, 'sc195129'), '1 款', o('SkinControl_16_product_after_bite_patches.jpg', (0, .2, 1, .5)), o('SkinControl_16_product_after_bite_patches.jpg', (0, .2, 1, .5))),
 L('bh01', BH, o('BreakoutHack_01_spot_cleanser_and_no_scrubs.jpg'), 'Spot Cleanser · Spot Cream', '痘痘肌的洗脸和点涂', '洁面乳 · 点涂霜 · 三件套', o('BreakoutHack_02_product_spot_cream.jpg'), '3 款怎么选', o('BreakoutHack_03_spot_cream_model.jpg'), s(BH, 'bh188848')),
 L('bh02', BH, o('BreakoutHack_05_patch_on_skin.jpg'), 'Pimple Patches', '一片贴上，别去抠', '5 款痘痘贴', s(BH, 'bh199407'), '5 款怎么选', s(BH, 'bh199406'), o('BreakoutHack_05_patch_on_skin.jpg', (0, .3, 1, .8))),
 L('bh03', BH, o('BreakoutHack_06_product_pocket_patches_compact.jpg'), 'Pocket Patches', '随身小盒，3 种印花', '款式 A · B · C', s(BH, 'bh94274'), '3 款怎么选', o('BreakoutHack_06_product_pocket_patches_compact.jpg'), s(BH, 'bh94275')),
 L('bh04', BH, o('BreakoutHack_08_product_no_scrubs_jelly_cleanser.jpg'), 'Everyday Face', '每天洗脸、喷一喷、抹面霜', '5 款日常护肤', s(BH, 'bh169496'), '5 款怎么选', o('BreakoutHack_09_cleansers_model.jpg'), s(BH, 'bh97499')),
 L('bh05', BH, o('BreakoutHack_11_back_2_basics_range.jpg'), 'Back 2 Basics · Afterglow', '敏感肌的基础三步', '洗面奶 · 精华 · 面霜 · 印记精华', o('BreakoutHack_10_product_back_2_basics_serum.jpg'), '4 款怎么选', o('BreakoutHack_14_product_afterglow_serum.jpg'), s(BH, 'bh169499')),
 L('bh06', BH, o('BreakoutHack_12_product_rebound_cica_toner.jpg'), 'Rebound', '积雪草舒缓系列', '爽肤乳 · 精华 · 面膜 · 唇膜', o('BreakoutHack_13_rebound_toner_model.jpg'), '4 款怎么选', o('BreakoutHack_13_rebound_toner_model.jpg'), s(BH, 'bh199840')),
 L('bh07', BH, s(BH, 'bh97500'), 'Sun Care', '出门前，脸和嘴唇各一层', 'SPF50 面霜 · SPF30 润唇', s(BH, 'bh199839'), '2 款怎么选', s(BH, 'bh97500'), s(BH, 'bh199839')),
 L('bh08', BH, o('BreakoutHack_15_product_body_wash.jpg'), 'Body Care', '后背和身体也照顾到', '沐浴露 · 喷雾 · 身体乳', s(BH, 'bh97497'), '4 款怎么选', o('BreakoutHack_15_product_body_wash.jpg'), s(BH, 'bh90851')),
 L('jc01', JC, o('JojobaCompany_04_jojoba_bottle_sunset.jpg'), 'Australian Jojoba', '澳洲纯荷荷巴，脸和身体都能用', '30mL · 85mL · 200mL · 替换袋', o('JojobaCompany_03_product_australian_jojoba.jpg'), '4 款怎么选', o('JojobaCompany_02_jojoba_oil_in_nature.jpg'), o('JojobaCompany_02_jojoba_oil_in_nature.jpg')),
 L('jc02', JC, s(JC, 'jc63386'), 'Cleansers', '洁面油、颗粒洁面、凝胶洁面', '3 款洁面', s(JC, 'jc31685'), '3 款怎么选', o('JojobaCompany_02_jojoba_oil_in_nature.jpg'), s(JC, 'jc24554')),
 L('jc03', JC, o('JojobaCompany_06_product_ultimate_serum.jpg'), 'Ultimate', 'Ultimate 系列，日晚搭配', '精华 · 精华油 · 日霜 · 晚霜', o('JojobaCompany_08_product_ultimate_youth_potion.jpg'), '6 款怎么选', o('JojobaCompany_09_youth_potion_outdoors.jpg'), o('JojobaCompany_09_youth_potion_outdoors.jpg')),
 L('jc04', JC, o('JojobaCompany_13_product_lip_plumping_treatment.jpg'), 'Eye · Neck · Lip', '眼周、颈部和嘴唇', '5 款', s(JC, 'jc68558'), '5 款怎么选', s(JC, 'jc90790'), o('JojobaCompany_13_product_lip_plumping_treatment.jpg')),
 L('jc05', JC, o('JojobaCompany_12_moisture_balm_model.jpg'), 'Moisturisers · Masks', '面霜和凝胶面膜', '6 款', o('JojobaCompany_11_product_intense_moisture_balm.jpg'), '6 款怎么选', o('JojobaCompany_12_moisture_balm_model.jpg'), o('JojobaCompany_11_product_intense_moisture_balm.jpg')),
 L('jc06', JC, o('JojobaCompany_10_vitamin_c_glow_potion_in_hand.jpg'), 'Glow', '想要好气色', '4 款', s(JC, 'jc87651'), '4 款怎么选', o('JojobaCompany_10_vitamin_c_glow_potion_in_hand.jpg'), s(JC, 'jc24361')),
 L('jc07', JC, s(JC, 'jc94247'), 'Jojoba Boost', '两滴精华油，加进面霜', '屏障款 · 焕肤款', s(JC, 'jc94250'), '2 款怎么选', o('JojobaCompany_02_jojoba_oil_in_nature.jpg'), o('JojobaCompany_02_jojoba_oil_in_nature.jpg')),
 L('jc08', JC, o('JojobaCompany_14_product_luxe_shower_oil.jpg'), 'Body · Hand', '洗澡、磨砂、护手', '4 款身体护理', o('JojobaCompany_15_product_bean_natural_exfoliant.jpg'), '4 款怎么选', o('JojobaCompany_14_product_luxe_shower_oil.jpg'), o('JojobaCompany_15_product_bean_natural_exfoliant.jpg')),
 L('in01', IN, o('Innisfree_02_product_green_tea_cleansing_foam.jpg'), 'Cleansers · Volcanic Clay', '绿茶洗脸，火山泥做清洁', '4 款洁面 · 2 款泥膜', o('Innisfree_05_product_volcanic_clay_mask.jpg'), '6 款怎么选', o('Innisfree_03_cleansing_foam_model.jpg', (0, 0, 1, .7), .3), o('Innisfree_05_product_volcanic_clay_mask.jpg')),
 L('in02', IN, o('Innisfree_08_toner_pour.jpg'), 'Toner · Toner Pads', '洗完脸的头一步', '化妆水 · 精华水 · 棉片', s(IN, 'in87747'), '5 款怎么选', s(IN, 'in167925'), o('Innisfree_08_toner_pour.jpg')),
 L('in03', IN, o('Innisfree_09_product_green_tea_seed_serum.jpg'), 'Serums · Eye', '绿茶籽精华，按需要选', '4 款精华 · 旅行装', o('Innisfree_11_product_vitamin_c_serum.jpg'), '5 款怎么选', o('Innisfree_10_serum_model.jpg', (0, 0, 1, .72), .3), o('Innisfree_10_serum_model.jpg', (0, 0, 1, .72), .3)),
 L('in04', IN, o('Innisfree_12_product_green_tea_seed_cream.jpg'), 'Moisturisers', '面霜 5 款，按皮肤选', '绿茶籽 · 神经酰胺 · 维C · 樱花', s(IN, 'in96165'), '5 款怎么选', o('Innisfree_13_cream_model.jpg', (0, 0, 1, .7), .3), o('Innisfree_13_cream_model.jpg', (0, 0, 1, .7), .3)),
 L('in05', IN, s(IN, 'in87764'), 'Active Mask · Energy Mask', '一周敷几次布面膜', '8 款面膜', s(IN, 'in87766'), '8 款怎么选', s(IN, 'in87768'), s(IN, 'in87767')),
]
