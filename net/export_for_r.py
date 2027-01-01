# Writes the network as CSV files for the R analysis (analysis/communities.R).
import json,csv,os,re,unicodedata
os.makedirs('analysis',exist_ok=True)
CATN={1:'1 Global sensory experience',2:'2 Experience per sense',3:'3 Perceptual features',4:'4 Bodily involvement (no body part named)',5:'5 Specific body part / effector',6:'6 Body-object interaction'}
N=json.load(open('nodes.json')); E=json.load(open('edges.json'))
# authors (family name + first initial, ASCII) from the reference metadata, for the shared-author check in the R analysis
BP=os.path.join(os.environ.get('SMN_ROOT','..'),'refs','bib_meta.json')
B=json.load(open(BP,encoding='utf-8')) if os.path.exists(BP) else {}
_n=lambda t: re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower())
def akeys(i): return '; '.join(sorted({_n(a[0])+'|'+(_n(a[1])[:1] if len(a)>1 and a[1] else '') for a in B.get(i,{}).get('authors',[])}))
with open('analysis/nodes.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','year','has_reference_list','categories','language','study_type','authors'])
    for n in N: w.writerow([n['id'],n['year'],int(bool(n['has_reference_list'])),'; '.join(CATN[k] for k,_ in n['pie']),n['lang1'],n['study'],akeys(n['id'])])
with open('analysis/edges.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['citing','cited'])
    for e in E: w.writerow([e['citing'],e['cited']])
print('exported',len(N),'nodes',len(E),'edges;',sum(1 for n in N if not akeys(n['id'])),'papers without author metadata')
