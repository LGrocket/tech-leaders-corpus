"""Excel export of the tech vs non-tech results: results/TECH_VS_NONTECH_data.xlsx (findings, all measures,
by-show rates, speakers, group sizes). Reads reference/outputs/format_matched/*.csv."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
D = str(ROOT / 'reference/outputs/format_matched') + '/'
c=pd.read_csv(D+'contrasts.csv'); sg=pd.read_csv(D+'significance.csv'); sp=pd.read_csv(D+'speakers.csv'); cs=pd.read_csv(D+'cell_sizes.csv')
W={'Ferriss':38,'Decoder':24,'CWT':12,'Lex':5}; WS=sum(W.values())
c['tech_rate']=sum(c[s+'_tech']*w for s,w in W.items())/WS
c['nontech_rate']=sum(c[s+'_nontech']*w for s,w in W.items())/WS
m=c.merge(sg,on='measure')
F=Font(name='Arial'); B=Font(name='Arial',bold=True); H=PatternFill('solid',start_color='DDE4EE')
wb=Workbook()
def sheet(title, headers, rows, widths=None, first=False):
    ws=wb.active if first else wb.create_sheet()
    ws.title=title
    ws.append(headers)
    for r in rows: ws.append(r)
    for cell in ws[1]: cell.font=B; cell.fill=H; cell.alignment=Alignment(wrap_text=True,vertical='top')
    for row in ws.iter_rows(min_row=2):
        for cell in row: cell.font=F
    for i,h in enumerate(headers,1):
        ws.column_dimensions[get_column_letter(i)].width=(widths or {}).get(h, max(10,min(40,len(str(h))+2)))
    ws.freeze_panes='A2'
    return ws
# README
ws=sheet('README',['Tech vs non-tech leaders: format-matched comparison (DRAFT, descriptive)'],[
 ['Source: results/TECH_VS_NONTECH.md in the private repo. Reference corpora only; the study roster is unchanged.'],
 ['Design: tech vs non-tech business leaders interviewed by the same host on the same show (Tim Ferriss, Decoder, Conversations with Tyler, Lex Fridman); pooled across shows. ECW = Economic Club of Washington stage interviews (one interviewer), analysed separately as a second format.'],
 ['Rates are per 10,000 words of the speaker\'s own speech (past_share and others_minds are percentages).'],
 ['Pooled rate = show-weighted mean of speaker means (weights = smaller group\'s speaker count per show: Ferriss 38, Decoder 24, CWT 12, Lex 5).'],
 ['Ratio column = tech rate / non-tech rate (formula).'],
 ['95% CI = speaker-level bootstrap (B = 2000) on the pooled difference.'],
 ['p (permutation) = tech/non-tech labels shuffled across speakers within each show, 10,000 times; two-sided.'],
 ['Holm p = family-wise correction across 24 measures (strict). BH q = Benjamini-Hochberg false-discovery-rate correction.'],
 ['Cohen\'s d = pooled within-show standardized difference (0.2 small, 0.5 medium, 0.8 large).'],
 ['Industry labels in the Speakers sheet are DRAFT assignments. Lexicons are DRAFT and not yet pruned by Lucas.'],
],widths={'Tech vs non-tech leaders: format-matched comparison (DRAFT, descriptive)':140},first=True)
# Key findings
KF=[(1,'hedges','Hedging'),(2,'machine_work','Machine as subject of a work verb'),(3,'human','"Human/humanity"'),(4,'female','Female referents'),
    (5,'limbs_torso','Body: limbs and torso'),(6,'emotion','Emotion words'),(7,'past_share','Past share of tensed verbs (%)'),(8,'totalisers','Totalisers (always/never/everything/nothing)')]
def verdict(r):
    if r.p_holm<.05: return 'significant, survives both corrections'
    if r.q_bh<.05: return 'significant under FDR (BH) only'
    return 'not significant on podcasts'
rows=[]
for i,(n,k,lab) in enumerate(KF):
    r=m[m.measure==k].iloc[0]; x=i+2
    rows.append([n,lab,round(r.tech_rate,2),round(r.nontech_rate,2),f'=C{x}/D{x}',r.pooled_diff_x,r.pooled_lo,r.pooled_hi,r.cohens_d,r.p_perm,r.p_holm,r.q_bh,verdict(r),r.ECW_tech,r.ECW_nontech,r.ecw_p_perm])
hd=['#','finding','tech rate','non-tech rate','ratio (tech/non-tech)','difference','95% CI low','95% CI high',"Cohen's d",'p (permutation)','Holm p','BH q','verdict','ECW tech','ECW non-tech','ECW p']
ws=sheet('Key findings',hd,rows,widths={'finding':42,'verdict':38})
for row in ws.iter_rows(min_row=2):
    row[4].number_format='0.00'
    for j in (9,10,11,15): row[j].number_format='0.0000'
# All measures
hd=['measure','label','family','tech rate','non-tech rate','ratio (tech/non-tech)','difference','95% CI low','95% CI high','shows same sign',"Cohen's d",'p (permutation)','Holm p','BH q','ECW tech','ECW non-tech','ECW difference','ECW 95% CI low','ECW 95% CI high','ECW p']
rows=[]
for i,r in enumerate(m.itertuples()):
    x=i+2
    rows.append([r.measure,r.label,r.family,round(r.tech_rate,2),round(r.nontech_rate,2),f'=IFERROR(D{x}/E{x},"")',r.pooled_diff_x,r.pooled_lo,r.pooled_hi,"'"+r.shows_same_sign if False else r.shows_same_sign,r.cohens_d,r.p_perm,r.p_holm,r.q_bh,r.ECW_tech,r.ECW_nontech,r.ECW_diff,r.ECW_lo,r.ECW_hi,r.ecw_p_perm])
ws=sheet('All measures',hd,rows,widths={'label':40})
for row in ws.iter_rows(min_row=2):
    row[5].number_format='0.00'
    for j in (11,12,13,19): row[j].number_format='0.0000'
# Per show
rows=[]
for r in c.itertuples():
    for s in list(W)+['ECW']:
        rows.append([r.measure,s,getattr(r,s+'_tech'),getattr(r,s+'_nontech'),getattr(r,s+'_diff'),getattr(r,s+'_lo'),getattr(r,s+'_hi')])
sheet('By show',['measure','show','tech rate','non-tech rate','difference','95% CI low','95% CI high'],rows)
# Speakers
sp['format']=sp.shows.map(lambda s:'stage (ECW)' if s=='ECW' else 'podcast')
sp=sp.sort_values(['format','group','speaker'],key=lambda col: col.str.lower() if col.name=='speaker' else col, ascending=[False,False,True])
sheet('Speakers',['speaker','group','industry (DRAFT)','format','show(s)','docs','tokens'],
      [[r.speaker,'tech' if r.group=='tech' else 'non-tech',r.industry,r.format,r.shows,r.docs,r.tokens] for r in sp.itertuples()],
      widths={'speaker':28,'industry (DRAFT)':44,'show(s)':22})
wb['Speakers'].column_dimensions['G'].width=12
for row in wb['Speakers'].iter_rows(min_row=2): row[6].number_format='#,##0'
# Cell sizes
ws=sheet('Group sizes',['show','group','speakers','docs','tokens'],[[r.show,'tech' if r.cls=='tech' else 'non-tech',r.speakers,r.docs,r.tokens] for r in cs.itertuples()])
for row in ws.iter_rows(min_row=2): row[4].number_format='#,##0'
wb.save(ROOT / 'results/TECH_VS_NONTECH_data.xlsx')
