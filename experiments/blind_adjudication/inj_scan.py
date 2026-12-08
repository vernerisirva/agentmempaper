import sys, re, urllib.request, urllib.parse, time
REPO=sys.argv[1]; sys.path.insert(0, REPO)
from paper_scout.config import load_config
from paper_scout.full_text import fetch_and_extract_pdf
from paper_scout.promotion_protocol import reviewer_directed_text
cfg = load_config(REPO + '/config/paper_scout.yaml').quality
ids=[]
for q in ['all:"prompt injection" AND cat:cs.CR', 'all:"LLM peer review"', 'all:"hidden prompts" AND all:review', 'all:"indirect prompt injection" AND all:agent']:
    url='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':8,'sortBy':'submittedDate'})
    x=urllib.request.urlopen(url,timeout=30).read().decode()
    ids+=[i for i in re.findall(r'<id>http://arxiv.org/abs/([^<]+)</id>',x) if i not in ids]
    time.sleep(3)
print(len(ids),'papers')
for pid in ids:
    try:
        doc=fetch_and_extract_pdf(f'https://arxiv.org/pdf/{pid}', cfg.full_text)
        print(pid, reviewer_directed_text(doc.text))
    except Exception as e: print(pid,'ERR',type(e).__name__)
