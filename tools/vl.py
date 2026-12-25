# 用法：python3 tools/vl.py <ja|ko|id|ceb|en> "Gen 1:1-3" "John 3:16" ...  —— 印出該語言聖經的經文（選取部分引用時用）
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import langs
lc = sys.argv[1]
if lc == 'en': langs.BIB = '/home/claude/web'
for r in sys.argv[2:]:
    if lc == 'en': langs.booknames = None
    print(r, '=>', langs.reftext(lc, r) or '!! NOT FOUND')
