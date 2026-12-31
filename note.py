import json,sys
from dashboard import request_file,papers,load,store_note
k=sys.argv[1] if len(sys.argv)>1 else json.loads(request_file.read_text())['id']
r=papers[k]
if load().get('exam') or (r['選項'] and k not in dict(load()['history']) and k not in load().get('studied',{})):
    sys.exit('此題尚未作答')
if len(sys.argv)>2 and sys.argv[2]=='save':
    body=sys.stdin.read().strip()
    if not body:
        sys.exit('解析不可空白')
    store_note(k,body)
    print('已存入本機解析',k)
else:
    print(json.dumps(r,ensure_ascii=False))
