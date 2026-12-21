import re, csv, io
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
src=open('/home/user/workspace/projects/heuristics-YR3CKizPRa2MIBAOzjbcRQ/files/14_PAPER_DRAFT_v2.md').read()
def table_after(head):
    i=src.index(head); lines=src[i:].splitlines()[1:]
    rows=[];started=False
    for l in lines:
        if l.startswith('|'): started=True; rows.append(l)
        elif started: break
    rows=[r for r in rows if not re.match(r'^\|[-| ]+\|$',r)]
    cells=[[c.strip() for c in r.strip('|').split('|')] for r in rows]
    return pd.DataFrame(cells[1:],columns=cells[0])
rs=table_after('**Table 3. Factorial response surface')
fam={0.05:table_after('**Table 4. Tuned stabiliser families'),0.03:table_after('### Table 4a.'),0.07:table_after('### Table 4b.')}
prim=table_after('**Sensitivity to the operating point')
t1=table_after('**Table 1. Primary confirmatory test')
out='pkg/data/'
rs.to_csv(out+'response_surface_far0.05.csv',index=False)
for k,v in fam.items(): v.to_csv(out+f'family_metrics_far{k}.csv',index=False)
t1.to_csv(out+'primary_test_far0.05.csv',index=False); prim.to_csv(out+'primary_sensitivity_far0.03_0.07.csv',index=False)
def ci(s):
    s=s.replace('\u2212','-')
    m=re.match(r'([-+\d.]+)\s*\[([-\d.]+),\s*([-\d.]+)\]',s); return tuple(map(float,m.groups())) if m else (float(s),np.nan,np.nan)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.linewidth':0.6})
# Fig 1 heatmaps
ms=[0,0.05,0.1,0.2]; ks=[1,2,3,5,10]
E=np.full((4,5),np.nan);F=E.copy();N=E.copy()
for _,r in rs.iterrows():
    i=ms.index(float(r['m']));j=ks.index(int(r['k']));E[i,j]=float(r['Excess / seq']);F[i,j]=float(r['FRR']);N[i,j]=int(r['n'])
fig,ax=plt.subplots(1,2,figsize=(170/25.4,72/25.4),constrained_layout=True)
for a,M,t,cm,fmt in [(ax[0],E,'(a) Mean excess transitions per sequence','Blues','{:.2f}'),(ax[1],F,'(b) Mean false-rejection rate','Oranges','{:.3f}')]:
    im=a.imshow(np.ma.masked_invalid(M),cmap=cm,aspect='auto')
    a.set_xticks(range(5),ks);a.set_yticks(range(4),[str(m) for m in ms]);a.set_xlabel('Dwell k (consecutive frames)');a.set_ylabel('Margin m (normalised score units)');a.set_title(t,fontsize=8)
    for i in range(4):
        for j in range(5):
            if np.isnan(M[i,j]): a.text(j,i,'infeasible',ha='center',va='center',fontsize=6,color='0.4')
            else:
                v=M[i,j]; col='white' if v>np.nanmax(M)*0.6 else 'black'
                a.text(j,i,fmt.format(v)+f"\nn={int(N[i,j])}",ha='center',va='center',fontsize=6,color=col)
    cb=fig.colorbar(im,ax=a,shrink=0.85);cb.ax.tick_params(labelsize=7)
fig.savefig('pkg/figures/Figure1_response_surface.png',dpi=600);fig.savefig('pkg/figures/Figure1_response_surface.pdf');plt.close(fig)
# Fig 2 stability-lockout plane
fig,a=plt.subplots(figsize=(170/25.4,100/25.4),constrained_layout=True)
d5=fam[0.05]; mk=['o','s','^','D','v','P','X','*','h','<']
for idx,(_,r) in enumerate(d5.iterrows()):
    name=r['Mechanism'];x,xl,xh=ci(r['FRR']);y,yl,yh=ci(r['Excess / seq'])
    pts=[]
    for far in (0.03,0.05,0.07):
        rr=fam[far][fam[far]['Mechanism']==name].iloc[0]; pts.append((ci(rr['FRR'])[0],ci(rr['Excess / seq'])[0]))
    a.plot([p[0] for p in pts],[p[1] for p in pts],color='0.75',lw=0.6,zorder=1)
    a.errorbar(x,y,xerr=[[x-xl],[xh-x]],yerr=[[y-yl],[yh-y]],fmt=mk[idx],ms=5,capsize=2,lw=0.7,label=name,zorder=3)
a.set_xlabel('False-rejection rate (participant-level mean, test data)');a.set_ylabel('Excess state transitions per sequence')
a.legend(fontsize=6.5,ncol=2,frameon=False,loc='upper right');a.grid(alpha=0.25,lw=0.4)
fig.savefig('pkg/figures/Figure2_stability_lockout_plane.png',dpi=600);fig.savefig('pkg/figures/Figure2_stability_lockout_plane.pdf');plt.close(fig)
# Fig 3 primary FRR difference across operating points
rows=[(0.05,'H vs D',0.074,0.032,0.119,0.688),(0.05,'H vs M',0.030,-0.008,0.069,0.688)]
for _,r in prim.iterrows():
    v=ci(r['FRR diff [95% CI]']); rows.append((float(r['Target FAR']),r['Comparison'],v[0],v[1],v[2],float(r['Holm p'])))
rows.sort()
fig,a=plt.subplots(figsize=(170/25.4,70/25.4),constrained_layout=True)
labels=[];ys=[]
for i,(far,c,m,l,h,p) in enumerate(rows):
    a.errorbar(m,i,xerr=[[m-l],[h-m]],fmt='o' if 'D' in c else 's',color='black' if 'D' in c else '0.45',ms=4,capsize=2,lw=0.8)
    labels.append(f"FAR {far:.2f}: vs {'dwell only' if 'D' in c else 'margin only'} (Holm p = {p:.3f})");ys.append(i)
a.axvline(0,color='0.5',lw=0.6);a.axvline(0.02,color='firebrick',lw=0.8,ls='--');a.text(0.0215,-0.75,'non-inferiority margin (+0.02)',color='firebrick',fontsize=6.5,va='bottom')
a.set_ylim(len(rows)-0.4,-1.1)
a.set_yticks(ys,labels,fontsize=6.5);a.set_xlabel('Paired FRR difference: composition minus comparator (95% bootstrap CI)');a.grid(axis='x',alpha=0.25,lw=0.4)
fig.savefig('pkg/figures/Figure3_primary_frr_noninferiority.png',dpi=600);fig.savefig('pkg/figures/Figure3_primary_frr_noninferiority.pdf');plt.close(fig)
print(rows)
