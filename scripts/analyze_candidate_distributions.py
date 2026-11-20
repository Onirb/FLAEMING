"""Compare CNN candidate distributions using the thesis selection-plot bins."""
from __future__ import annotations
import csv, json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT=Path(__file__).resolve().parents[1]
RUN=PROJECT_ROOT/'runs'/'candidate_distribution_v1'

def stats(frame, zcol):
    return {'rows':len(frame),'z_median':float(frame[zcol].median()),'z_p16':float(frame[zcol].quantile(.16)),'z_p84':float(frame[zcol].quantile(.84)),'ipmag_median':float(frame.SC_ip_MAG_APER3.median()),'ipmag_p16':float(frame.SC_ip_MAG_APER3.quantile(.16)),'ipmag_p84':float(frame.SC_ip_MAG_APER3.quantile(.84))}

def main():
    if RUN.exists(): raise FileExistsError(RUN)
    config=json.loads((PROJECT_ROOT/'config'/'paths.local.json').read_text())
    root=Path(config['research_root'])
    pred=pd.read_csv(root/'COMPARISON/Predictions32.csv')
    cosmos=pd.read_csv(root/'cosmos2020/COSMOS2020.csv',usecols=['ID','lp_zBEST','SC_ip_MAG_APER3'])
    sc4k=pd.read_csv(root/'data/REGRESSION/tables/PredictionDATAFRAME.csv',usecols=['ID','redshift','SC_ip_MAG_APER3'])
    full=pred.merge(cosmos,on='ID',how='inner',validate='one_to_one')
    groups=[('SC4K LAE',sc4k,'redshift'),('COSMOS',full,'lp_zBEST'),('CNN p >= 0.5',full[full.pr>=.5],'lp_zBEST'),('CNN p >= 0.9',full[full.pr>=.9],'lp_zBEST')]
    zedges=np.linspace(2,6,5); medges=np.linspace(22,31,5)
    RUN.mkdir(parents=True)
    summary=[]
    for name,frame,zcol in groups:
        summary.append({'group':name,**stats(frame,zcol)})
    pd.DataFrame(summary).to_csv(RUN/'summary.csv',index=False)
    fig,axes=plt.subplots(2,2,figsize=(13,9),sharex=True,sharey=True)
    for ax,(name,frame,zcol) in zip(axes.flat,groups):
        counts,_,_=np.histogram2d(frame[zcol],frame.SC_ip_MAG_APER3,bins=[zedges,medges])
        image=ax.pcolormesh(zedges,medges,counts.T,cmap='cividis',shading='auto')
        for zi in range(4):
            for mi in range(4): ax.text((zedges[zi]+zedges[zi+1])/2,(medges[mi]+medges[mi+1])/2,str(int(counts[zi,mi])),ha='center',va='center',fontsize=8,color='white' if counts[zi,mi]>counts.max()*.45 else 'black')
        fig.colorbar(image,ax=ax,label='Contagem')
        ax.set_title(f'{name} (n={len(frame):,})'); ax.set_xlabel('redshift'); ax.set_ylabel('SC_ip_MAG_APER3'); ax.invert_yaxis(); ax.grid(alpha=.25)
    fig.suptitle('FLAEMING: distribuição redshift × i+ (bins da tese)',y=1.01)
    fig.tight_layout(); fig.savefig(RUN/'redshift_ipmag_2d.png',dpi=180,bbox_inches='tight'); plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(13,4.5))
    for name,frame,zcol in groups: axes[0].hist(frame[zcol],bins=zedges,histtype='step',linewidth=2,label=name)
    for name,frame,zcol in groups: axes[1].hist(frame.SC_ip_MAG_APER3,bins=medges,histtype='step',linewidth=2,label=name)
    axes[0].set(xlabel='redshift',ylabel='Contagem',title='Distribuição de redshift'); axes[1].set(xlabel='SC_ip_MAG_APER3',ylabel='Contagem',title='Distribuição de i+')
    for ax in axes: ax.legend(fontsize=8); ax.grid(alpha=.25)
    axes[1].invert_xaxis(); fig.tight_layout(); fig.savefig(RUN/'histograms_1d.png',dpi=180); plt.close(fig)
    (RUN/'README.md').write_text('# Candidate distribution v1\n\nSame bins as the thesis selection notebook: redshift 2--6 in four bins and i+ 22--31 in four bins. Counts are raw and panels retain separate color scales; they are descriptive, not population-normalized.\n',encoding='utf-8')
    print(json.dumps({'run':str(RUN),'groups':summary},ensure_ascii=False,indent=2))
if __name__=='__main__': main()
