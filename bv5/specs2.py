# Batch 2 brands (10 Dec 2026): medicube, COSRX, Torriden, Biodance, MEDIHEAL — each in its own site look.
import brandbuild as BB
from brandbuild import Br
BB.STY.update({
 'medicube': Br(key='medicube', name='medicube', fam='noto-sans-sc', wh=700, wb=400, ink=(18, 18, 18), acc=(226, 84, 124), bg=(255, 255, 255), bg2=(253, 236, 241), dark=(18, 18, 18),
                line=(238, 228, 232), enf='sansb', upper=False, tr=0, al='l', mx=48, r=14, btn='fill', logot='medicube', logof='sansb', logotr=0, bar=None),
 'COSRX': Br(key='COSRX', name='COSRX', fam='noto-sans-sc', wh=500, wb=400, ink=(20, 20, 20), acc=(196, 138, 30), bg=(255, 255, 255), bg2=(251, 244, 228), dark=(20, 20, 20),
             line=(236, 230, 218), enf='serifi', upper=False, tr=0, al='l', mx=48, r=10, btn='fill', logot='COSRX', logof='sansb', logotr=6, bar=None),
 'Torriden': Br(key='Torriden', name='Torriden', fam='noto-sans-sc', wh=700, wb=400, ink=(16, 36, 66), acc=(30, 136, 220), bg=(255, 255, 255), bg2=(226, 241, 252), dark=(16, 36, 66),
                line=(214, 230, 244), enf='sansb', upper=False, tr=0, al='l', mx=48, r=16, btn='fill', logot='Torriden', logof='sansb', logotr=0, bar=None),
 'Biodance': Br(key='Biodance', name='Biodance', fam='noto-sans-sc', wh=300, wb=400, ink=(40, 40, 44), acc=(212, 112, 132), bg=(255, 255, 255), bg2=(252, 238, 240), dark=(40, 40, 44),
                line=(240, 226, 230), enf='sansl', upper=False, tr=0, al='l', mx=52, r=0, btn='outline', logot='Biodance', logof='serif', logotr=1, bar=None),
 'Mediheal': Br(key='Mediheal', name='MEDIHEAL', fam='noto-sans-sc', wh=700, wb=400, ink=(22, 24, 84), acc=(64, 90, 190), bg=(255, 255, 255), bg2=(239, 243, 250), dark=(22, 24, 84),
                line=(222, 228, 240), enf='sansb', upper=True, tr=2, al='l', mx=48, r=0, btn='fill', logot='MEDIHEAL', logof='sansb', logotr=3, bar=None),
})
BB.BRAND.update({
 'medicube': dict(img=('medicube_11_lineup_pink_pdrn.jpg', None, .5), h='来自首尔的韩国护肤品牌', one='medicube 是韩国 APR 公司旗下的品牌，APR 2014 年在首尔创立。',
                  pts=[('2014', 'APR 在首尔创立，旗下有 medicube、Aprilskin 等品牌'), ('系列', 'PDRN 粉色、Zero 毛孔、维C、曲酸姜黄、胶原'), ('代表系列', 'Zero 毛孔棉片、PDRN 粉色系列')]),
 'COSRX': dict(img=('COSRX_03_texture_lineup.jpg', None, .5), h='2013 年，创立于首尔', one='COSRX 的名字来自 Cosmetics + RX，品牌说法是 Friendly Derma Cosmetics。',
               pts=[('2013', '在首尔创立'), ('2015', '推出痘痘护理系列'), ('代表作', 'Advanced Snail 蜗牛系列、蜂胶系列、点点贴')]),
 'Torriden': dict(img=('Torriden_22_model_asian_skin.jpg', None, .3), h='韩国保湿护肤品牌', one='Torriden 的理念是 Deep Hydration for Healthy Skin，DIVE-IN 系列用 5 种不同分子量的玻尿酸。',
                  pts=[('DIVE-IN', '低分子玻尿酸，5 种分子量一起用'), ('其他系列', 'Balanceful 积雪草、Cellmazing'), ('官网风格', '清爽的蓝色，水润感')]),
 'Biodance': dict(img=('Biodance_01_hero_model_asian.jpg', None, .25), h='首尔的水凝胶面膜品牌', one='Biodance 的创始人 Mihwa Kim 曾是韩国电视美妆节目主持人，品牌主打水凝胶面膜。',
                  pts=[('创始人', 'Mihwa Kim，介绍过上千款美妆产品后做自己的品牌'), ('主打', 'Hydrogel 水凝胶面膜，敷着睡一晚'), ('名字', 'Biodance = Balance In Our Guidance')]),
 'Mediheal': dict(img=('Mediheal_13_model_asian_lifestyle.jpg', None, .2), h='首尔的面膜和棉片品牌', one='MEDIHEAL 官网写，10 多年专注用一片面膜照顾每天不同的皮肤需要。',
                  pts=[('10 多年', '从一个新想法做到今天'), ('成分系列', '积雪草苷、胶原、PDRN、茶树、维C、玻尿酸'), ('公司', '韩国 L&P Cosmetics，首尔')]),
})
SP = [
 dict(id='medicube1', brand='medicube', hero=('medicube_01_model_lifestyle.jpg', None, .3), en='Deep Vita C Pad · Peptide Mask', h1='洁面后一擦，一周敷一片', h1s='维C爽肤棉片 · 胜肽弹润面膜',
      key=('pad_mcvc.jpg', None, .5), key_t='两款怎么用', how=('medicube_02_model_cream.jpg', None, .35), tex=('pad_mcmask.jpg', None, .5)),
 dict(id='mc02', brand='medicube', hero=('medicube_01_model_lifestyle.jpg', None, .3), en='Sheet masks · Gel masks', h1='敷一片，水润一整晚', h1s='布膜 10–20 分钟 · 凝胶面膜敷几小时或过夜',
      key=('medicube_07_texture_pink_jelly.jpg', None, .5), key_t='6 款面膜怎么选', how=('medicube_03_model_pink_line.jpg', None, .4), tex=('medicube_11_lineup_pink_pdrn.jpg', None, .5)),
 dict(id='mc03', brand='medicube', hero=('medicube_02_model_cream.jpg', None, .35), en='Cleansing oil · Foam · Toner pads', h1='卸妆洗脸，再一片棉片', h1s='卸妆油 · 洁面泡沫 · 5 款棉片',
      key=('medicube_09_texture_pads.jpg', None, .5), key_t='7 款怎么选', how=('medicube_01_model_lifestyle.jpg', None, .5), tex=('medicube_10_lineup_blue_hydration.jpg', None, .5)),
 dict(id='mc04', brand='medicube', hero=('medicube_06_model_serum_dropper.jpg', None, .3), en='Serums · Eye care', h1='一滴精华，水润有光泽', h1s='4 款精华 · 眼部精华 · 胜肽眼霜',
      key=('medicube_08_texture_serum_drop.jpg', None, .5), key_t='6 款怎么选', how=('medicube_03_model_pink_line.jpg', None, .6), tex=('medicube_11_lineup_pink_pdrn.jpg', None, .5)),
 dict(id='mc05', brand='medicube', hero=('medicube_03_model_pink_line.jpg', None, .3), en='Creams · Night wrapping masks', h1='果冻霜和睡眠面膜，晚上安心睡', h1s='果冻霜 · 胶原霜 · 胶囊霜 · 睡眠面膜',
      key=('medicube_07_texture_pink_jelly.jpg', None, .3), key_t='8 款怎么选', how=('medicube_02_model_cream.jpg', None, .5), tex=('medicube_13_lineup_green.jpg', None, .5)),
 dict(id='co01', brand='COSRX', hero=('COSRX_05_master_patch_application.jpg', None, .5), en='Hyaluronic Acid · Propolis · Master Patch', h1='保湿、蜂胶、点点贴，一次配齐', h1s='透明质酸面霜 · 蜂胶三件套 · 水胶体点点贴',
      key=('COSRX_15_texture_cream.jpg', None, .5), key_t='3 款怎么选', how=('COSRX_05_master_patch_application.jpg', None, .5), tex=('COSRX_06_texture_snail_essence.jpg', None, .5)),
 dict(id='td01', brand='Torriden', hero=('Torriden_01_hero_model_asian_soothing_cream.jpg', None, .3), en='DIVE-IN Low Molecular Hyaluronic Acid', h1='5 种玻尿酸，一层层水润', h1s='洁面 · 精华 · 面膜 · 面霜 · 舒缓凝霜',
      key=('Torriden_13_texture_soothing_cream.jpg', None, .5), key_t='5 款怎么搭', how=('Torriden_23_model_asian_cleansing_foam.jpg', None, .3), tex=('Torriden_15_texture_serum_swirl.jpg', None, .5)),
 dict(id='bd01', brand='Biodance', hero=('Biodance_23_collagen_mask_3.jpg', (0, .17, 1, .72), .4), en='Bio-Collagen Real Deep Mask', h1='敷着睡一晚，早上揭下', h1s='胶原水凝胶面膜 · 4 片装',
      key=('Biodance_21_collagen_mask_main.jpg', None, .5), key_t='为什么敷着睡', how=('Biodance_29_collagen_mask_8.jpg', (0, 0, 1, .55), .4), tex=('Biodance_06_mask_packs.jpg', None, .5)),
 dict(id='mh01', brand='Mediheal', hero=('Mediheal_10_model_asian_pad_use.jpg', None, .3), en='Toner Pads · 100 pads', h1='一罐 100 片，每天一片', h1s='玻尿酸 · 茶树 · 维C · PDRN · 胶原 · 去角质',
      key=('Mediheal_24_texture_teatree_pad.jpg', None, .5), key_t='6 款棉片怎么选', how=('Mediheal_12_model_asian_editorial.jpg', None, .3), tex=('Mediheal_01_hero_pad_lineup.jpg', None, .5)),
]
