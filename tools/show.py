# 用法：python3 tools/show.py u 3-1 [--zh]   或   python3 tools/show.py c 1-1 [--zh]   —— 印出一篇英文（或中文原稿）來源
import sys, json, glob, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k, i = sys.argv[1], sys.argv[2]; zh = '--zh' in sys.argv
pat = ('/src/%s*.json' if zh else '/src/en/%s*.json') % ('u' if k == 'u' else 'l')
for f in sorted(glob.glob(R + pat)):
    for o in json.load(open(f, encoding='utf-8')):
        if o['id'] == i: print(json.dumps(o, ensure_ascii=False, indent=1)); sys.exit()
print('!! not found')
