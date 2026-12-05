import json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
# 本讲用到的和合本章节（书卷号:章）。生成后把 cuv.json 放到仓库的 _src/cuv/。
chs={1:[3],2:[31,34],3:[20],5:[17,19,22],12:[24],15:[1],19:[6,23,32,51,62,130,143],23:[53],24:[17,31],27:[1,4,5],33:[7],38:[14],40:[5,11,12],42:[7,11,21],43:[1,2,3,5,7,8,18,19,20],45:[3,6,8,13],46:[6],47:[3,5],48:[3,6],50:[3],58:[4],62:[1],66:[21,22]}
jobs=[(b,c) for b,l in chs.items() if int(b)==b for c in l]
def get(bc):
    b,c=bc
    for _ in range(3):
        try:
            d=json.load(urllib.request.urlopen(f'https://api.getbible.net/v2/cus/{b}/{c}.json',timeout=30)); return (b,c,d)
        except Exception as e: time.sleep(1)
    print('FAIL',bc); return None
out={}
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(get,jobs):
        if r: out[f'{r[0]}:{r[1]}']={'book':r[2]['book_name'],'verses':{str(v['verse']):v['text'].replace('\u3000','').strip() for v in r[2]['verses']}}
json.dump(out,open('cuv.json','w'),ensure_ascii=False)
print(len(out))
