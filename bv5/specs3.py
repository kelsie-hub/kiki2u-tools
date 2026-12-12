# Batch 3 brands (10 Dec 2026): banila co, celimax, TONYMOLY, SOME BY MI, Pyunkang Yul — each in its own site look.
# Photos: brand_off/<key>/ from the iMac's official-site download (brand_official_b2_01a–d). Crops keep baked English text, badges and items we don't sell out.
import brandbuild as BB
from brandbuild import Br
BB.STY.update({
 'BanilaCo': Br(key='BanilaCo', name='banila co', fam='noto-sans-sc', wh=500, wb=400, ink=(52, 40, 48), acc=(226, 106, 146), bg=(255, 255, 255), bg2=(253, 238, 243), dark=(52, 40, 48),
                line=(244, 224, 232), enf='sansl', upper=False, tr=0, al='m', mx=52, r=22, btn='fill', logot='banila co', logof='sansl', logotr=2, bar=None),
 'celimax': Br(key='celimax', name='celimax', fam='noto-sans-sc', wh=700, wb=400, ink=(28, 32, 20), acc=(112, 150, 18), bg=(255, 255, 255), bg2=(244, 247, 226), dark=(28, 32, 20),
               line=(228, 234, 204), enf='sansb', upper=False, tr=0, al='l', mx=48, r=8, btn='fill', logot='celimax', logof='sansm', logotr=0, bar=None),
 'TONYMOLY': Br(key='TONYMOLY', name='TONYMOLY', fam='noto-sans-sc', wh=700, wb=400, ink=(44, 30, 38), acc=(232, 92, 138), bg=(255, 255, 255), bg2=(253, 234, 240), dark=(44, 30, 38),
                line=(246, 220, 230), enf='sansb', upper=True, tr=1, al='l', mx=48, r=24, btn='pill', logot='TONYMOLY', logof='sansb', logotr=2, bar=None),
 'SomeByMi': Br(key='SomeByMi', name='SOME BY MI', fam='noto-serif-sc', wh=600, wb=400, ink=(20, 34, 30), acc=(18, 112, 92), bg=(255, 255, 255), bg2=(234, 241, 237), dark=(20, 34, 30),
                line=(214, 228, 222), enf='serif', upper=True, tr=2, al='l', mx=52, r=0, btn='outline', logot='SOME BY MI', logof='serifb', logotr=3, bar=None),
 'PyunkangYul': Br(key='PyunkangYul', name='Pyunkang Yul', fam='noto-serif-sc', wh=500, wb=400, ink=(20, 28, 70), acc=(28, 52, 168), bg=(255, 255, 255), bg2=(238, 241, 250), dark=(20, 28, 70),
                   line=(220, 226, 242), enf='serif', upper=False, tr=0, al='l', mx=56, r=0, btn='outline', logot='Pyunkang Yul', logof='serif', logotr=1, bar=(28, 52, 168)),
})
BB.BRAND.update({
 'BanilaCo': dict(img=('BanilaCo_10_brightening_mandarin_balm_hero.jpg', (0, .3, 1, 1), .5), h='2005 年创立的韩国美妆品牌', one='banila co 属于韩国 F&F 集团，代表作是 Clean it Zero 卸妆膏。',
                  pts=[('2005', '在韩国创立'), ('代表作', 'Clean it Zero 卸妆膏，膏体遇肤化成油'), ('现在', '经典 / 人参 / 舒缓 / 茶树 / 柑橘，按肤质选')]),
 'celimax': dict(img=('celimax_02_noni_ampoule_splash.jpg', None, .5), h='韩国护肤品牌 · 2016 年起步', one='celimax 的名字来自 cell + maximum，配方从研究过的成分出发。',
                 pts=[('2016', '创始人 Minseok Kim 开始做护肤'), ('名字', 'cell + maximum'), ('代表系列', 'Noni 诺丽果安瓶、Dual Barrier、The Vita')]),
 'TONYMOLY': dict(img=('TONYMOLY_07_model_mochi_water_cream.jpg', None, .3), h='2006 年创立于首尔', one='TONYMOLY 的名字意思是「把风格装进包装」，以有趣的包装出名。',
                  pts=[('2006', '在首尔上市'), ('2009', '进入日本、台湾、香港、中国大陆、越南'), ('代表', '面膜、年糕保湿、小章鱼毛孔系列')]),
 'SomeByMi': dict(img=('SomeByMi_01_brand_models.jpg', None, .3), h='韩国护肤品牌', one='SOME BY MI 的代表作是 AHA·BHA·PHA 30 Days Miracle 爽肤水：三种酸 + 茶树水。',
                  pts=[('代表作', 'AHA·BHA·PHA 30 Days Miracle 爽肤水'), ('成分', '三种酸 + 茶树 + 积雪草'), ('另一系列', 'Snail Truecica 蜗牛，不含酸')]),
 'PyunkangYul': dict(img=('PyunkangYul_04_essence_toner_in_hand.jpg', None, .4), h='成分少，只留护肤需要的', one='Pyunkang Yul 来自韩国扁康韩方机构的研究背景，不加只为香味、颜色、质地的成分。',
                     pts=[('背景', '韩国扁康韩方机构，47 年研究'), ('系列', 'Basic 基础、Calming 积雪草舒缓'), ('有售', '70 多个国家')]),
})
SP = [
 dict(id='bc01', brand='BanilaCo', hero=('BanilaCo_05_balm_lineup_ritual.jpg', (0, .42, 1, 1), .5), en='Clean it Zero Cleansing Balm', h1='一抹化成油，妆轻松卸', h1s='5 种卸妆膏按肤质选 · 舒缓洁面泡沫',
      key=('BanilaCo_07_texture_balm_to_oil.jpg', (0, .36, 1, 1), .5), key_t='5 种卸妆膏怎么选', how=('BanilaCo_06_how_to_use_steps.jpg', (.5, 0, 1, .4), .5),
      tex=('BanilaCo_09_texture_calming_balm.jpg', (0, .36, 1, 1), .5)),
 dict(id='cx01', brand='celimax', hero=('celimax_06_model_noni_ampoule.jpg', None, .4), en='Noni Energy · Retinal Shot', h1='诺丽果安瓶，一滴水润', h1s='诺丽果安瓶 · 诺丽果喷雾 · 视黄醛双管霜',
      key=('celimax_05_ingredient_noni_fruit.jpg', None, .5), key_t='3 款怎么选', how=('celimax_08_noni_mist_in_use.jpg', None, .4), tex=('celimax_04_texture_noni_ampoule.jpg', None, .5)),
 dict(id='tm01', brand='TONYMOLY', hero=('TONYMOLY_02_product_7_days_mask_challenge.jpg', (.1, .1, .9, .9), .5), en="I'm Real Sheet Masks", h1='一天一片，敷出水润', h1s='5 种单片面膜 · 7 天面膜套装',
      key=('TONYMOLY_02_product_7_days_mask_challenge.jpg', (.15, .2, .85, .8), .5), key_t='7 款怎么选', how=('TONYMOLY_03_model_sheet_mask.jpg', (0, 0, .47, 1), .3),
      tex=('TONYMOLY_02_product_7_days_mask_challenge.jpg', (.2, .3, .8, .75), .5)),
 dict(id='tm02', brand='TONYMOLY', hero=('TONYMOLY_07_model_mochi_water_cream.jpg', None, .3), en='Wonder Ceramide Mochi', h1='年糕一样软弹的水润', h1s='面膜洁面乳 · 化妆水 · 水感面霜',
      key=('TONYMOLY_05_mochi_toner_lineup.jpg', None, .5), key_t='4 款怎么选', how=('TONYMOLY_08_texture_mochi_water_cream.jpg', None, .5), tex=('TONYMOLY_06_product_mochi_water_cream.jpg', (0, .22, 1, 1), .5)),
 dict(id='tm03', brand='TONYMOLY', hero=('TONYMOLY_10_tako_pore_lifestyle.jpg', None, .5), en='Tako Pore', h1='小章鱼，每周清一清毛孔', h1s='泡泡泥膜 · 黑头棒 · 撕拉面膜',
      key=('TONYMOLY_09_product_tako_pore.jpg', None, .5), key_t='3 款怎么选', how=('TONYMOLY_10_tako_pore_lifestyle.jpg', (.2, .2, .9, .9), .5), tex=('TONYMOLY_09_product_tako_pore.jpg', (.1, .1, .9, .9), .5)),
 dict(id='tm04', brand='TONYMOLY', hero=('TONYMOLY_20_tm04_cream_guasha.jpg', None, .5), en='Collagen Peptide', h1='胶原胜肽，敷一片水凝胶', h1s='水凝胶面膜 · 刮痧面霜（送刮痧板）',
      key=('TONYMOLY_21_tm04_mask_water.jpg', None, .5), key_t='2 款怎么选', how=('TONYMOLY_22_tm04_mask_model.jpg', None, .4), tex=('TONYMOLY_20_tm04_cream_guasha.jpg', (.1, .2, .9, .9), .5)),
 dict(id='sb01', brand='SomeByMi', hero=('SomeByMi_02_miracle_toner_splash.jpg', None, .4), en='AHA·BHA·PHA 30 Days Miracle', h1='三种酸 + 茶树，天天清爽', h1s='洁面 · 爽肤水 · 精华 · 面霜 · 身体洁面',
      key=('SomeByMi_06_texture_miracle_cream.jpg', None, .5), key_t='7 款怎么选', how=('SomeByMi_13_body_cleanser_foam.jpg', None, .5), tex=('SomeByMi_05_miracle_cream_hero.jpg', None, .5)),
 dict(id='sb02', brand='SomeByMi', hero=('SomeByMi_08_snail_truecica_cream_hero.jpg', None, .4), en='Snail Truecica Miracle Repair', h1='不含酸，给想温和的皮肤', h1s='蜗牛 Truecica 爽肤水 · 面霜',
      key=('SomeByMi_10_snail_truecica_cream_jars.jpg', None, .5), key_t='2 款怎么搭', how=('SomeByMi_09_snail_truecica_cream_in_hand.jpg', None, .4), tex=('SomeByMi_08_snail_truecica_cream_hero.jpg', (0, .1, 1, .7), .5)),
 dict(id='pk01', brand='PyunkangYul', hero=('PyunkangYul_03_product_essence_toner.jpg', None, .5), en='Essence Toner · Calming · Moisture', h1='成分少，每天安心用', h1s='黄芪精华水 · 积雪草爽肤水 · 棉片 · 眼霜 · 面霜',
      key=('PyunkangYul_05_ingredient_astragalus_root.jpg', None, .5), key_t='5 款怎么选', how=('PyunkangYul_08_calming_toner_on_cotton.jpg', None, .5), tex=('PyunkangYul_12_texture_eye_cream.jpg', None, .5)),
]
