import sys, specs, specs2, specs3, specs4, specs5, specs6, specs7, brandbuild as BB
ids = sys.argv[1:]
for L in specs.SP + specs2.SP + specs3.SP + specs4.SP + specs5.SP + specs6.SP + specs7.SP:
    if ids and L['id'] not in ids: continue
    print(L['id'], BB.build(L, f'out_trfix/{L["id"]}'))
