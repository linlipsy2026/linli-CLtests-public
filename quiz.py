import sys
from dashboard import load, snapshot, update

cmd,*args=sys.argv[1:] or ['show']
s=snapshot(load())
if cmd in ('start','wrong'):
    n,low,high,subject=args+['1','108','114','全部'][len(args):]
    try:
        s=update(dict(action=cmd,n=n,low=low,high=high,subject=subject))
    except ValueError as e:
        sys.exit(str(e))
    if s['total']<int(n):
        print('可用題數',s['total'])
elif cmd=='stats':
    print('錯題',s['mistakes'],'作答',s['attempts'],'答對',s['right'],'最佳連對',s['best'])
    sys.exit()
elif cmd not in ('show','answer'):
    sys.exit('請使用 start、wrong、answer、show 或 stats')
r=s['current']
if not r:
    sys.exit('目前無待答題')
if cmd=='answer':
    try:
        result=update(dict(action='answer',id=r['id'],choice=''.join(args).upper()))
    except ValueError as e:
        sys.exit(str(e))
    a=result['result']
    print(a['id'],'答對' if a['ok'] else '答錯','答案',a['answer'],a['source'],'錯題數',result['mistakes'])
else:
    print(r['年份'],r['次別'],r['科目'],'第',r['題號'],'題',r['題幹'])
    for letter,value in r['選項'].items():
        print(letter,value)
