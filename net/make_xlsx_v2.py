import json,openpyxl
from openpyxl.styles import Font
nodes=json.load(open('nodes.json')); E=json.load(open('edges.json')); R=json.load(open('results.json')); RJ=json.load(open('rejected.json'))
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Papers'
ws.append(['Paper','Year','Language','Categories','Study type','Rater type','Reference list available','Citation community','Cited by','Could cite it','Cites','Paper link'])
for n in sorted(nodes,key=lambda n:n['id']): ws.append([n['id'],n['year'],n['language'],n['cats'],n['study'],n['rater'],'yes' if n['has_reference_list'] else 'no',n.get('community'),n['cited_by'],n['potential_citers'],n['cites'],n['link']])
ws2=wb.create_sheet('Links'); ws2.append(['Citing paper','Cited paper','Cited paper is newer','Decision','Method','Reference entry (excerpt)'])
for e in sorted(E,key=lambda e:(e['citing'],e['cited'])): ws2.append([e['citing'],e['cited'],'yes' if e.get('cited_is_newer') else '',e['decision'],e['method'],(e.get('context') or '')[:500]])
ws3=wb.create_sheet('Rejected candidates'); ws3.append(['Citing paper','Cited paper','Reason'])
for e in RJ: ws3.append([e['citing'],e['cited'],e.get('reason','')])
ws4=wb.create_sheet('Communities'); ws4.append(['Community','Papers','Categories (papers with a scale in each)','Study types','Most cited (cited by)','Mean pairwise co-assignment (100 runs)','Runs with all members together'])
for c,d in R['communities'].items(): ws4.append([int(c),d['size'],'; '.join(f"{a}: {b}" for a,b in d['categories']),'; '.join(f"{a}: {b}" for a,b in d['study']),'; '.join(f"{a} ({b})" for a,b in d['top']),d['mean_coassign'],d['together_all']])
ws5=wb.create_sheet('Summary')
for k in ['n_nodes_graph','n_edges','n_nodes_community','n_edges_community','modularity_best','stability_mean_ARI','stability_min_ARI','NMI_vs_study','ARI_vs_study','NMI_vs_language','ARI_vs_language','oNMI_vs_categories','oNMI_vs_study','oNMI_vs_language','oNMI_categories_null_mean','oNMI_categories_null_p99','oNMI_categories_null_max','edges_shared_category','newer_cited_edges']:
    ws5.append([k,R[k]])
# check for research groups: links between papers sharing an author removed, communities rerun
for k in ['shared_author_links','noshared_edges','noshared_n_nodes','noshared_n_communities','noshared_n_unassigned','noshared_modularity','noshared_stability_mean_ARI','noshared_stability_min_ARI','noshared_oNMI_vs_categories','noshared_oNMI_vs_study','noshared_oNMI_vs_language','noshared_oNMI_null_p99']:
    if k in R: ws5.append([k,R[k]])
for s in wb.worksheets:
    for c in s[1]: c.font=Font(bold=True)
    s.freeze_panes='A2'
    for col in s.columns: s.column_dimensions[col[0].column_letter].width=min(60,max(10,max(len(str(c.value or '')) for c in col[:50])*0.9))
wb.save('citation_network_v2.xlsx'); print('ok')
