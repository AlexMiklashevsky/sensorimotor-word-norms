# v18: five tabs (Interactive network, Details, Table, References, Contact); table has its own filters
import json as _j, datetime as _dt
_REF=_j.load(open(ROOT+'/refs/references.json'))
_refs_html=''.join(f'<p class="ref">{_REF["html"][l]}</p>' for l in _REF['order'])
def _seg(a,b): i=t.index(a); j=t.index(b,i); return t[i:j]
_net=_seg('<p class="sub">','<h2>What the network shows</h2>')
_old=_seg('<p class="sub">','</div>\n</body>') if '</div>\n</body>' in t else None
_start=t.index('<p class="sub">'); _end=t.index('<div id="method"></div>')+len('<div id="method"></div>')
_tfilters='''<div class="controls" id="tfilters"><span class="lbl" style="font-weight:600">Filters (numbers in parentheses: papers)</span>
 <input type="search" id="tq" placeholder="Find a paper (e.g., Lynott)">
 <span><span class="lbl">Language</span><select id="t_lang"></select></span>
 <span><span class="lbl">Category</span><select id="t_cat"></select></span>
 <span><span class="lbl">Years</span><span class="yr"><input type="range" id="ty0" aria-label="From year"><input type="range" id="ty1" aria-label="To year"></span> <span id="tyrLab" class="yrlab"></span></span>
 <span><span class="lbl">Rater group</span><select id="t_f_rg"></select></span>
 <span><span class="lbl">Perspective</span><select id="t_f_pp"></select></span>
 <span><span class="lbl">Part of speech</span><select id="t_f_pos"></select></span>
 <span><span class="lbl">N of items</span><select id="t_f_nb"></select></span>
 <button id="tclear" class="fbtn">Clear filters</button> <span id="tcount" class="lbl"></span>
</div>'''
from zoneinfo import ZoneInfo as _ZI
_now=_dt.datetime.now(_ZI('Europe/Berlin')); _stamp=_now.strftime('%Y-%m-%d, %H:%M')+' ('+_now.strftime('%Z')+')'
# v29: literature search description (Details tab); fixed text, edit the date below when the text is revised
_search_html=f"""<p>The overview began with a table the authors compiled from their own knowledge of the field and earlier non-systematic searches. It held 81 rows covering about 79 published datasets. In November 2026 this table was extended with a citation-based search in both directions, carried out with an AI assistant (Claude Opus 5.5, Anthropic). Backward, we mined the reference lists of all table papers with available full texts, automatically extracting and keyword-filtering about 5,400 reference entries. One pass targeted rating datasets, and a second targeted neuroscience and behavioral experiments that reported ratings of their word stimuli. This was supplemented by web searches for each construct combined with language names, and by checking the publication lists of the most productive labs. Forward, we retrieved all works citing nine anchor norm papers from OpenAlex, and then all works citing every other table paper. In total, about 5,750 citing works were retrieved; titles were screened for all of them in the anchor rounds and, after a keyword filter, for 528 in the final sweep, and promising candidates were checked by abstract or full text. Expert knowledge added papers the automated steps had missed.</p>
<p>The AI assistant had several roles:</p>
<ul>
<li>It wrote and ran the extraction and filtering scripts.</li>
<li>It queried OpenAlex.</li>
<li>It screened titles and abstracts.</li>
<li>It described each candidate briefly.</li>
</ul>
<p>The authors then decided for each candidate whether to include it or not, one paper at a time. For included papers, the assistant read the full texts. It extracted the information into the table, one row per paper and language, and recorded each rated scale with its instruction wording. It also matched citation links to other table papers. The six theoretical categories of sensorimotor scales were defined by the authors, not by the AI assistant. The assistant only proposed which category each scale belonged to, and the authors decided. All inclusion and coding decisions were made by the authors, and the assistant's outputs were checked against the source papers where questions arose.</p>
<p>Studies were included if they collected new ratings of words, alone or with a matching picture, on at least one sensory, motor or body-object scale. Picture-only, sentence and feature-listing norms were excluded, as were production tasks, reanalyses of existing norms, and duplicates of datasets already in the table. The final table contained 161 rows from 145 papers.</p>
<p>The citation-based steps can be rerun from saved scripts and data. Some parts were not logged and cannot be repeated exactly: the compilation of the starting table, the web search queries, and the keyword filter of the last sweep. Coverage is limited by OpenAlex, which had no record for 14 table papers and has incomplete citation data for non-English journals, books and theses. No bibliographic or native-language databases were searched. Titles and abstracts were screened by the AI assistant alone, with no second human screener.</p>
<p><b>Didn't find your study?</b> Contact us and attach the documentation sheet from the Planning a study tab (or ask us for a short form). After a check, the study will be added to the network and the table in the next update.</p>
<p class="lbl">Search last updated: 2026-11-27</p>"""
import json as _jt
_nrows=len([x for x in _jt.load(open(ROOT+'/work/records.json',encoding='utf-8')) if not x.get('_excluded')])
_body=f'''<nav class="tabs" role="tablist" aria-label="Sections">
 <button role="tab" data-t="network" aria-selected="true">Interactive network</button><button role="tab" data-t="details" aria-selected="false">Details</button><button role="tab" data-t="table" aria-selected="false">Table</button><button role="tab" data-t="references" aria-selected="false">References</button><button role="tab" data-t="contact" aria-selected="false">Contact</button>
</nav>
<section class="tabp" id="tab-network" role="tabpanel">
{_net}<div class="cards" id="cards"></div>
</section>
<section class="tabp" id="tab-details" role="tabpanel" hidden>
<div id="findings"></div>
<h3 class="fh">How the datasets were found</h3>
{_search_html}
<h3 class="fh">How the network was built</h3>
<div id="method"></div>
</section>
<section class="tabp" id="tab-table" role="tabpanel" hidden>
<p class="sub">One row per paper in the interactive network ({len(nodes)} papers); papers with datasets in several languages are one row here and one row per language in the downloadable overview table ({_nrows} rows). Click a column header to sort. The filters here work independently of the network filters.</p>
{_tfilters}
<div class="tablewrap"><table id="tbl"><thead></thead><tbody></tbody></table></div>
</section>
<section class="tabp" id="tab-references" role="tabpanel" hidden>
<p class="sub">All papers in the interactive network and the table, in APA style. Labels such as "Shao et al. (2025a)" match the entries below.</p>
<div class="refs">{_refs_html}</div>
</section>
<section class="tabp" id="tab-contact" role="tabpanel" hidden>
<h3 class="fh" style="border-top:none;padding-top:0;margin-top:4px">Didn't find your study?</h3>
<p>Contact us and attach the documentation sheet from the Planning a study tab (or ask us for a short form). After a check, the study will be added to the network and the table in the next update.</p>
<h3 class="fh">Contact</h3>
<p>Alex Miklashevsky, University of Potsdam<br><a href="#" id="mailme" data-u="armanster31" data-d="gmail.com">armanster31 [at] gmail [dot] com</a> <span class="muted">(click to write an email)</span></p>
<h3 class="fh">How to cite</h3>
<p>Miklashevsky, A., Ulianova, T., &amp; Platonova, O. (in prep.). Sensorimotor word norms across 19 languages: A mini-review.</p>
<h3 class="fh">License</h3>
<p>Data (overview table, citation network, codings and references): <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, please cite as above. Code: <a href="https://opensource.org/license/mit" target="_blank" rel="noopener">MIT License</a>.</p>
<h3 class="fh">Last update of this page</h3>
<p>{_stamp}</p>
</section>'''
t=t[:_start]+_body+t[_end:]
t=t.replace('.lbl{','''.tabs{display:flex;flex-wrap:wrap;gap:4px;border-bottom:1px solid #c9c6bd;padding-left:4px;margin:6px 0 16px}
.tabs button{font:inherit;font-size:14px;padding:8px 16px;border:1px solid #c9c6bd;border-bottom:none;border-radius:8px 8px 0 0;background:#efede8;color:var(--text-primary);cursor:pointer;margin-bottom:-1px;line-height:1.2}
.tabs button:hover{background:#e4e2dc}
.tabs button[aria-selected="true"]{background:var(--surface-1,#fcfcfb);font-weight:600;border-bottom:1px solid var(--surface-1,#fcfcfb)}
.tabs button:focus-visible{outline:2px solid var(--text-primary);outline-offset:2px}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .tabs button{background:#2c2c2a;border-color:#4a4a46}:root:where(:not([data-theme="light"])) .tabs button:hover{background:#363633}:root:where(:not([data-theme="light"])) .tabs button[aria-selected="true"]{background:var(--surface-1);border-bottom-color:var(--surface-1)}}
:root[data-theme="dark"] .tabs button{background:#2c2c2a;border-color:#4a4a46}:root[data-theme="dark"] .tabs button:hover{background:#363633}:root[data-theme="dark"] .tabs button[aria-selected="true"]{background:var(--surface-1);border-bottom-color:var(--surface-1)}
.tabp[hidden]{display:none}
.refs .ref{margin:0 0 8px;padding-left:2em;text-indent:-2em;max-width:980px}
.refs a{overflow-wrap:anywhere}
.viz-root{min-height:100vh}
#tab-table .tablewrap{max-height:none}
.lbl{''',1)
# table uses its own filter state
_a="const rows=N.filter(n=>(!st.lang||n.language.split(' / ').includes(st.lang))&&passF(n))"
assert t.count(_a)==1; t=t.replace(_a,"const rows=N.filter(tpass)")
_a="table();render();panel();\n</script>"
assert t.count(_a)==1
t=t.replace(_a,r'''// table filters (independent of the network filters)
const TS={lang:'',cat:'',f:{},y0:YMIN,y1:YMAX,q:''};
const hasCat=(n,k)=>n.pie&&n.pie.length?n.pie.some(([c])=>c===k):CL.indexOf(n.cluster)+1===k;
function tpass(n){return (!TS.lang||n.language.split(' / ').includes(TS.lang))&&(!TS.cat||hasCat(n,+TS.cat))&&n.year>=TS.y0&&n.year<=TS.y1&&FKEYS.every(k=>!TS.f[k]||(n[k]||[]).includes(TS.f[k]))&&(!TS.q||n.id.toLowerCase().includes(TS.q))}
function tcount(){const k=N.filter(tpass).length,a=TS.lang||TS.cat||TS.q||TS.y0>YMIN||TS.y1<YMAX||FKEYS.some(x=>TS.f[x]);document.getElementById('tcount').textContent=a?k+' of '+N.length+' papers shown':''}
document.getElementById('t_lang').innerHTML=document.getElementById('langSel').innerHTML;
document.getElementById('t_lang').onchange=e=>{TS.lang=e.target.value;table();tcount()};
document.getElementById('t_cat').innerHTML='<option value="">All categories</option>'+CL.map((c,i)=>`<option value="${i+1}">${c} (${N.filter(n=>hasCat(n,i+1)).length})</option>`).join('');
document.getElementById('t_cat').onchange=e=>{TS.cat=e.target.value;table();tcount()};
FKEYS.forEach(k=>{const s=document.getElementById('t_'+k);s.innerHTML=document.getElementById(k).innerHTML;s.value='';s.onchange=e=>{TS.f[k]=e.target.value;table();tcount()}});
const ty0=document.getElementById('ty0'),ty1=document.getElementById('ty1'),tyl=document.getElementById('tyrLab');
[ty0,ty1].forEach(s=>{s.min=YMIN;s.max=YMAX;s.step=1});ty0.value=YMIN;ty1.value=YMAX;tyl.textContent=YMIN+'-'+YMAX;
function tyr(e){let a=+ty0.value,b=+ty1.value;if(a>b){if(e.target===ty0){a=b;ty0.value=a}else{b=a;ty1.value=b}}TS.y0=a;TS.y1=b;ty0.style.zIndex=a>=YMAX-1?3:1;tyl.textContent=a+'-'+b;table();tcount()}
ty0.oninput=tyr;ty1.oninput=tyr;
document.getElementById('tq').oninput=e=>{TS.q=e.target.value.trim().toLowerCase();table();tcount()};
document.getElementById('tclear').onclick=()=>{TS.lang='';TS.cat='';document.getElementById('t_cat').value='';TS.q='';TS.f={};TS.y0=YMIN;TS.y1=YMAX;document.getElementById('t_lang').value='';document.getElementById('tq').value='';FKEYS.forEach(k=>document.getElementById('t_'+k).value='');ty0.value=YMIN;ty1.value=YMAX;tyl.textContent=YMIN+'-'+YMAX;table();tcount()};
// tabs
const TABS=['network','details','table','references','contact'];
function showTab(id,push){if(!TABS.includes(id))id='network';document.querySelectorAll('.tabp').forEach(s=>s.hidden=s.id!=='tab-'+id);document.querySelectorAll('.tabs button').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.t===id)));if(push&&history.replaceState)history.replaceState(null,'','#'+id);if(id==='network')render()}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>showTab(b.dataset.t,true));
window.addEventListener('hashchange',()=>showTab(location.hash.slice(1)));
table();tcount();render();panel();showTab(location.hash.slice(1)||'network');
</script>''')
# v20: side panel renamed; table gets the filter dimensions as columns
t=t.replace('<h3>Details</h3>','<h3>Selected paper</h3>')
for _a,_b in [("click it to pin the details.","click it to show it in the Selected paper panel."),
  ("['cluster','Main category'],","['cluster','Main category'],['f_rg','Rater group'],['f_pp','Perspective'],['f_pos','Part of speech'],['n_items','N of items'],"),
  ("typeof N[0][k]==='number'?-1:1","(typeof N[0][k]==='number'||k==='n_items')?-1:1"),
  ("const x=a[sortK]??-1,y=b[sortK]??-1;","const sv=n=>{const v=n[sortK];return Array.isArray(v)?(sortK==='n_items'?(v.length?Math.max(...v):-1):v.join(', ')):(v??-1)};const x=sv(a),y=sv(b);"),
  ("+n.rater+'</span>':''}</td>","+n.rater+'</span>':''}</td><td>${(n.f_rg||[]).join(', ')}</td><td>${(n.f_pp||[]).join(', ')}</td><td>${(n.f_pos||[]).join(', ')}</td><td class=\"n\">${(n.n_items||[]).length?n.n_items.map(x=>x.toLocaleString('en-US')).join(', '):'<span class=\"muted\">not stated</span>'}</td>")]:
    assert t.count(_a)==1,(_a,t.count(_a)); t=t.replace(_a,_b)

# v21: more table columns (Study type, Rating scale, Ratings per item); panel shows rated variables and rater population
for _a,_b in [("['n_items','N of items'],","['n_items','N of items'],['f_st','Study type'],['f_scale','Rating scale'],['rpi','Ratings per item'],"),
  ("):'<span class=\"muted\">not stated</span>'}</td>","):'<span class=\"muted\">not stated</span>'}</td><td>${(n.f_st||[]).join(', ')}</td><td>${(n.f_scale||[]).join(', ')||'<span class=\"muted\">not stated</span>'}</td><td>${(n.rpi||[]).map(x=>x.replace(/</g,'&lt;')).join('; ')||'<span class=\"muted\">not stated</span>'}</td>"),
  ('Paper link</a></p>`:\'\'}','Paper link</a></p>`:\'\'}${(n.vars||[]).length?`<p class="muted" style="margin:4px 0"><b>Rated variables:</b> ${n.vars.map(x=>x.replace(/</g,"&lt;")).join(" | ")}</p>`:""}${(n.pop||[]).length?`<p class="muted" style="margin:4px 0"><b>Rater population:</b> ${n.pop.map(x=>x.replace(/</g,"&lt;")).join(" | ")}</p>`:""}')]:
    assert t.count(_a)==1,(_a[:60],t.count(_a)); t=t.replace(_a,_b)

# v30: table without citation-count columns (counts stay in the Selected paper panel); default sort by paper name
for _a,_b in [("['cited_by','Cited by'],['potential_citers','Could cite it'],['cites','Cites']",""),
  ('<td class="n">${n.cited_by}</td><td class="n">${n.potential_citers}</td><td class="n">${n.cites}</td></tr>','</tr>'),
  ("let sortK='cited_by',sortD=-1;","let sortK='id',sortD=1;")]:
    assert t.count(_a)==1,(_a[:60],t.count(_a)); t=t.replace(_a,_b)

# v24 (revised 2026-12-02 by the author: communities use the same colors as the categories, in the same order; not assigned light gray #bdbcb7). Former: citation communities get their own colors (--k1..--k5), distinct from the category colors (--c1..--c6) and from not assigned (gray): palette chosen by the author (11 hues: odd = categories, even = communities); c2, c5, k3, k4 adjusted in lightness for separation and color-blind safety
t=t.replace('--c7:#bdbcb7','--c7:#bdbcb7;--k1:#1f5fbf;--k2:#e8590c;--k3:#1baf7a;--k4:#d9a900;--k5:#b0207a')
assert t.count('--k1:#1f5fbf')>=1
for _a,_b in [("return n.community?`var(--c${COMMS.indexOf(n.community)+1})`","return n.community?`var(--k${Math.min(COMMS.indexOf(n.community)+1,5)})`"),
  ('<circle r="5" fill="var(--c${i+1})"/></svg>Commu','<circle r="5" fill="var(--k${Math.min(i+1,5)})"/></svg>Commu')]:
    assert t.count(_a)==1,(_a,t.count(_a)); t=t.replace(_a,_b)

# v28: page metadata, icon, e-mail assembled on click (keeps the address away from simple harvesters)
t=t.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="description" content="Interactive overview of sensorimotor word norm datasets across languages: citation network, categories of rating scales, searchable table, references and a guide for planning new rating studies.">\n<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 16 16%27%3E%3Ccircle cx=%274%27 cy=%2711%27 r=%273%27 fill=%27%231f5fbf%27/%3E%3Ccircle cx=%2712%27 cy=%2711%27 r=%273%27 fill=%27%23e8590c%27/%3E%3Ccircle cx=%278%27 cy=%274%27 r=%273%27 fill=%27%231baf7a%27/%3E%3C/svg%3E">',1)
_a="// tabs\nconst TABS="
assert t.count(_a)==1
t=t.replace(_a,"(function(){const m=document.getElementById('mailme');if(m)m.onclick=e=>{e.preventDefault();location.href='mailto:'+m.dataset.u+'@'+m.dataset.d}})();\n"+_a,1)
# v29: slice outlines scale with zoom (fixed-width white outlines covered small pies when zoomed in)
_a="'stroke-width':sl.length>1?1:0.8},g)"
assert t.count(_a)==1; t=t.replace(_a,"'stroke-width':Math.min((sl.length>1?1:0.8)/ZZ(),r*0.12)},g)")
# v36: visitor statistics with GoatCounter (cookie-free); site code in site_config.json, nothing added while it is empty
import json as _json, os as _os, re as _re
_cfg=_json.load(open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))),'site_config.json'),encoding='utf-8'))
_gc=(_cfg.get('goatcounter_code') or '').strip()
if _gc:
    assert _re.fullmatch(r'[a-z0-9-]+',_gc), 'goatcounter_code: lowercase letters, digits and hyphens only'
    _a='<h3 class="fh">Last update of this page</h3>'
    assert t.count(_a)==1
    t=t.replace(_a,'<h3 class="fh">Visitor statistics</h3>\n<p>This page counts visits with <a href="https://www.goatcounter.com" target="_blank" rel="noopener">GoatCounter</a>, which sets no cookies and stores no personal data. It records page views, the referring site, browser, screen size and country, only as totals. See the <a href="https://www.goatcounter.com/privacy" target="_blank" rel="noopener">GoatCounter privacy policy</a>.</p>\n'+_a,1)
    _a='</script></body></html>'
    assert t.count(_a)==1
    t=t.replace(_a,'</script>\n<script data-goatcounter="https://'+_gc+'.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>',1)
# v37: short intro under the page title (all tabs), with counts from the data; "Hide intro" remembered per browser
_recs=[x for x in _j.load(open(ROOT+'/work/records.json',encoding='utf-8')) if not x.get('_excluded')]
_nrows=len(_recs); _npap=len({x['Authors'] for x in _recs}); _nlang=len({x['Language'] for x in _recs})
_intro=f'''<div id="intro">
<p>This site collects published rating norms that describe how words relate to perception and action, e.g., sensory modality strength, body-object interaction, graspability, or effector involvement. It currently covers {_nrows:,} datasets from {_npap:,} papers in {_nlang} languages.</p>
<p>The <a href="#network">Interactive network</a> shows how these papers cite each other. The <a href="#table">Table</a> lets you search and filter all papers, and <a href="#planning">Planning a study</a> helps you design a new rating study and finds the most similar existing datasets. How the datasets were found and how the network was built is explained under <a href="#details">Details</a>.</p>
<p>If you use this overview, please cite: Miklashevsky, A., Ulianova, T., &amp; Platonova, O. (in prep.). <i>Sensorimotor word norms across 19 languages: A mini-review.</i></p>
<button type="button" id="introHide" class="fbtn">Hide intro</button>
</div>
<button type="button" id="introShow" class="fbtn" hidden>Show intro</button>
'''
_a='<nav class="tabs" role="tablist"'
assert t.count(_a)==1; t=t.replace(_a,_intro+_a,1)
t=t.replace('.lbl{','#intro{max-width:980px;margin:4px 0 14px}\n#intro p{margin:0 0 8px}\n#introShow{margin:2px 0 10px}\n.lbl{',1)
_a="// tabs\nconst TABS="
assert t.count(_a)==1
t=t.replace(_a,r'''(function(){const i=document.getElementById('intro'),h=document.getElementById('introHide'),s=document.getElementById('introShow');
function set(v){i.hidden=v;s.hidden=!v;try{localStorage.setItem('smn_intro_hidden',v?'1':'0')}catch(e){}}
let v=false;try{v=localStorage.getItem('smn_intro_hidden')==='1'}catch(e){}
i.hidden=v;s.hidden=!v;h.onclick=()=>set(true);s.onclick=()=>set(false)})();
'''+_a,1)
# v38: Item selection column in the table (one text per paper; replaces the former Item sampling field); search also finds words in it
for _a,_b in [("['rpi','Ratings per item'],","['rpi','Ratings per item'],['isel','Item selection'],"),
  ("join('; ')||'<span class=\"muted\">not stated</span>'}</td>","join('; ')||'<span class=\"muted\">not stated</span>'}</td><td class=\"isel\">${(n.isel||[]).map(x=>x.replace(/</g,'&lt;')).join(' | ')||'<span class=\"muted\">not stated</span>'}</td>"),
  ("(!TS.q||n.id.toLowerCase().includes(TS.q))","(!TS.q||(n.id+' '+(n.isel||[]).join(' ')).toLowerCase().includes(TS.q))"),
  ('id="tq" placeholder="Find a paper (e.g., Lynott)"','id="tq" placeholder="Find a paper or item (e.g., Lynott, food)"')]:
    assert t.count(_a)==1,(_a[:60],t.count(_a)); t=t.replace(_a,_b)
t=t.replace('.lbl{','#tbl td.isel{min-width:340px;max-width:520px;font-size:.92em}\n.lbl{',1)
# v39: Ratings per item column removed from the table (still in the full table); search covers all table columns
_rpi_td="<td>${(n.rpi||[]).map(x=>x.replace(/</g,'&lt;')).join('; ')||'<span class=\"muted\">not stated</span>'}</td>"
_srch="(!TS.q||[n.id,n.year,n.language,n.cluster,n.cats,n.rater,...(n.f_rg||[]),...(n.f_pp||[]),...(n.f_pos||[]),...(n.n_items||[]).map(x=>x+' '+x.toLocaleString('en-US')),...(n.f_st||[]),...(n.f_scale||[]),...(n.isel||[]),n.community].join(' ').toLowerCase().includes(TS.q))"
for _a,_b in [("['rpi','Ratings per item'],",""),(_rpi_td,""),
  ("(!TS.q||(n.id+' '+(n.isel||[]).join(' ')).toLowerCase().includes(TS.q))",_srch),
  ('id="tq" placeholder="Find a paper or item (e.g., Lynott, food)"','id="tq" placeholder="Search all columns (e.g., Lynott, food, verbs)"')]:
    assert t.count(_a)==1,(_a[:60],t.count(_a)); t=t.replace(_a,_b)
# v40: table column named "Citation community" (consistent terminology)
_a="['community','Community']"; assert t.count(_a)==1; t=t.replace(_a,"['community','Citation community']")
# v41: Citation community column removed from the table (and from the table search)
for _a,_b in [(",['community','Citation community']",""),
  ("<td class=\"n\">${n.community??'–'}</td>",""),
  (",...(n.isel||[]),n.community].join(' ')",",...(n.isel||[])].join(' ')")]:
    assert t.count(_a)==1,(_a[:50],t.count(_a)); t=t.replace(_a,_b)
# v42: communities without an assignment use the same light gray as categories without one
_a="`var(--k${Math.min(COMMS.indexOf(n.community)+1,5)})`:'var(--text-muted)'"; assert t.count(_a)>=1; t=t.replace(_a,"`var(--k${Math.min(COMMS.indexOf(n.community)+1,5)})`:'var(--c7)'")
_a='<circle r="5" fill="var(--text-muted)"/></svg>Not assigned (no reference list'; assert t.count(_a)==1; t=t.replace(_a,'<circle r="5" fill="var(--c7)"/></svg>Not assigned (no reference list')
# v43: paper name links to the paper (DOI or web page, new tab); small "Data" link(s) under it where the data are openly available
_a="rows.map(n=>`<tr><td>${n.id}${"
assert t.count(_a)==1
t=t.replace(_a,"rows.map(n=>`<tr><td>${/^https?:/.test(n.link||'')?`<a href=\"${(n.link.match(/https?:\\/\\/\\S+/)||[''])[0]}\" target=\"_blank\" rel=\"noopener\">${n.id}</a>`:n.id}${(n.dlinks||[]).length?'<br>'+n.dlinks.map((u,i)=>`<a class=\"dlink\" href=\"${u}\" target=\"_blank\" rel=\"noopener\">Data${n.dlinks.length>1?' '+(i+1):''}</a>`).join(' '):''}${",1)
t=t.replace('.lbl{','#tbl a.dlink{font-size:.85em}\n.lbl{',1)
# v44: Details section "How the table entries were extracted" (text approved by the author 2026-12-03), between the search section and "How the network was built"
_a='<h3 class="fh">How the network was built</h3>'; assert t.count(_a)==1
t=t.replace(_a,'''<h3 class="fh">How the table entries were extracted</h3>
<p>The column Item selection describes which words were rated in each dataset and how they were chosen: where the words came from, the selection criteria and exclusions, and the composition of the set (e.g., semantic categories or word classes). Only rated words are described; fillers and pseudowords that were not rated are left out. For experimental studies that rated a larger pool of words to select their stimuli, both the rated pool and the selected subset are described.</p>
<p>The descriptions were extracted from the Stimuli or Materials sections of the papers with the help of an AI assistant (Claude Opus 5.5, Anthropic) and spot-checked by the authors. Where a paper does not say where its words came from, the entry reads „source not reported“. This means that nothing was found in the Methods section after a search of the full text; supplementary materials were not checked. Four datasets could not be checked against a full text: for two, no full text was available, one is described only in a conference abstract, and one only through its rating instructions.</p>
'''+_a,1)
# v45: Paper link in the Selected paper panel opens in a new tab and uses the first URL only (as in the table)
_a='<p><a href="${n.link}">Paper link</a></p>'; assert t.count(_a)==1
t=t.replace(_a,'<p><a href="${(n.link.match(/https?:\\/\\/\\S+/)||[\'\'])[0]}" target="_blank" rel="noopener">Paper link</a></p>')
# v46: the main-category rule is dropped everywhere (author 2027-01-01): color switch, table column, search, tooltip and panel show all categories
for _a,_b,_c in [
  ('data-v="cluster">Main category</button>','data-v="cluster">Categories</button>',1),
  ('Pies return in the "Main category" view.','Pies return in the "Categories" view.',1),
  ("['cluster','Main category'],","['cats','Categories'],",1),
  ("<td>${n.cluster}${n.cats?'<br><span class=\"muted\">all: '+n.cats+'</span>':''}","<td>${(n.pie||[]).length?n.pie.map(([k,s])=>CL[k-1]+(s==='border'?' (border)':'')).join('<br>'):n.cluster}",1),
  (",n.language,n.cluster,n.cats,",",n.language,...(n.pie||[]).map(([k])=>CL[k-1]),n.cats,",1),
  ("${n.language} · ${n.cluster}${n.cats?' (all: '+n.cats+')':''}","${n.language} · ${n.cats?((n.pie||[]).length>1?'Categories ':'Category ')+n.cats:n.cluster}",2)]:
    assert t.count(_a)==_c,(_a[:50],t.count(_a)); t=t.replace(_a,_b)
# v47: heatmap of datasets per language x category under the network (author 2027-01-01).
# Built at every update from the current table (data/sensorimotor_norms_table.xlsx, written by build_table.py before this step),
# so new datasets and languages appear automatically.
import openpyxl as _ox, matplotlib as _mpl, html as _h
_ws=_ox.load_workbook(_os.path.join(_os.environ.get('SMN_ROOT',_os.path.dirname(_os.getcwd())),'data','sensorimotor_norms_table.xlsx'),read_only=True)['Sensorimotor norms']
_rows=list(_ws.iter_rows(values_only=True)); _hd=list(_rows[0])
_cc=[c for c in _hd if c and c[:2] in ('1 ','2 ','3 ','4 ','5 ','6 ')]; _li=_hd.index('Language')
_cnt={}; _tot={}
for _r in _rows[1:]:
    if not _r or not _r[_li]: continue
    _lg=str(_r[_li]).split(' (')[0].strip(); _tot[_lg]=_tot.get(_lg,0)+1
    for _c in _cc:
        if _r[_hd.index(_c)] not in (None,''): _cnt[(_lg,_c)]=_cnt.get((_lg,_c),0)+1
_langs=sorted(_tot,key=lambda l:(-_tot[l],l)); _vmax=max(_cnt.values()) if _cnt else 1
_cm=_mpl.colormaps['YlOrBr']
def _cell(v):
    if not v: return '<td class="z">0</td>'
    x=(v/_vmax)**0.5; bg=_mpl.colors.to_hex(_cm(x)); fg='#fff' if x>0.62 else '#000'
    return f'<td style="background:{bg};color:{fg}">{v}</td>'
_short=['1<br>Global<br>sensory','2<br>Experience<br>per sense','3<br>Perceptual<br>features','4<br>Bodily<br>involvement','5<br>Specific<br>effector','6<br>Body-object<br>interaction']
_hm=('<div class="hmbox"><h3 class="fh">Datasets per language and category</h3>'
     f'<p class="muted">{sum(_tot.values())} datasets in {len(_langs)} languages. A dataset counts in every category that one of its scales belongs to, so a row\'s cells can add up to more than its total in the last column. Darker cells hold more datasets (square-root scale).</p>'
     '<div class="hmwrap"><table class="hm"><thead><tr><th scope="col">Language</th>'
     + ''.join(f'<th scope="col" title="{_h.escape(c)}">{s}</th>' for c,s in zip(_cc,_short)) + '<th scope="col">Total<br>datasets</th></tr></thead><tbody>'
     + ''.join(f'<tr><th scope="row">{_h.escape(l)}</th>' + ''.join(_cell(_cnt.get((l,c),0)) for c in _cc) + f'<td class="tot">{_tot[l]}</td></tr>' for l in _langs)
     + '</tbody></table></div></div>')
_a='<div class="cards" id="cards"></div>\n</section>'
assert t.count(_a)==1; t=t.replace(_a,'<div class="cards" id="cards"></div>\n'+_hm+'\n</section>')
_a='</style>'
assert t.count(_a)>=1
t=t.replace(_a,'.hmbox{margin-top:1.6em}.hmwrap{overflow-x:auto}table.hm{border-collapse:separate;border-spacing:2px;font-size:.85em;width:auto;margin:0}table.hm th,table.hm td{border:none}table.hm thead th{text-align:center}table.hm thead th:first-child{text-align:right}'
  'table.hm th{font-weight:normal;padding:2px 6px;vertical-align:bottom;line-height:1.25}table.hm tbody th{text-align:right;white-space:nowrap}'
  'table.hm td{text-align:center;min-width:4.2em;padding:4px 2px;font-variant-numeric:tabular-nums}table.hm td.z{background:#fffbe9;color:#6b6b6b}'
  'table.hm td.tot{text-align:left;padding-left:8px}\n'+_a,1)
# v48: all text blocks in black (author 2027-01-01): light-mode primary text #000, and notes, captions, labels and
# table headers use the primary text colour instead of the grey secondary/muted tones (button states keep theirs)
_a='--text-primary:#0b0b0b'
assert t.count(_a)==1; t=t.replace(_a,'--text-primary:#000')
t=t.replace('</style>','.viz-root .sub,.viz-root .muted,.viz-root summary,.viz-root .panel .meta,.viz-root .card .k,.viz-root th,.viz-root .pchecks .pdesc,.viz-root .pchecks .pgrp,.viz-root .plist .pk,.viz-root .ptag,.viz-root .lbl,.viz-root .zhint{color:var(--text-primary)}\n</style>',1)
