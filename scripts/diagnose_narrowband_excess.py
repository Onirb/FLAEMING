"""Exploratory narrowband-excess proxy; not a calibrated line-flux estimate."""
from __future__ import annotations
import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT=Path(__file__).resolve().parents[1]
RUN=PROJECT/'runs'/'narrowband_excess_proxy_v1'
# central wavelength labels in nm; columns are the preserved COSMOS names
FILTERS=[('IA427',427,'SC_IB427_MAG_APER3'),('IA464',464,'SC_IB464_MAG_APER3'),('IA484',484,'SC_IA484_MAG_APER3'),('IA505',505,'SC_IB505_MAG_APER3'),('IA527',527,'SC_IA527_MAG_APER3'),('IA574',574,'SC_IB574_MAG_APER3'),('IA624',624,'SC_IA624_MAG_APER3'),('IA679',679,'SC_IA679_MAG_APER3'),('IA709',709,'SC_IB709_MAG_APER3'),('IA738',738,'SC_IA738_MAG_APER3'),('IA767',767,'SC_IA767_MAG_APER3'),('IA827',827,'SC_IB827_MAG_APER3'),('NB711',711,'SC_NB711_MAG_APER3'),('NB816',816,'SC_NB816_MAG_APER3')]
BY_BAND={name:(wave,col) for name,wave,col in FILTERS}
ORDER=sorted(FILTERS,key=lambda x:x[1])

def valid(series): return series.notna() & series.between(0,40)
def excess(frame,target):
    wave,col=BY_BAND[target]; index=[x[0] for x in ORDER].index(target)
    left=ORDER[index-1] if index else None; right=ORDER[index+1] if index<len(ORDER)-1 else None
    if left is None or right is None: return pd.Series(np.nan,index=frame.index)
    wl,cl=left[1],left[2]; wr,cr=right[1],right[2]
    ok=valid(frame[col])&valid(frame[cl])&valid(frame[cr])
    cont=frame[cl]+(frame[cr]-frame[cl])*(wave-wl)/(wr-wl)
    return (cont-frame[col]).where(ok) # positive: target filter brighter than local continuum

def main():
    if RUN.exists(): raise FileExistsError(RUN)
    cfg=json.loads((PROJECT/'config'/'paths.local.json').read_text()); root=Path(cfg['research_root'])
    cols=['ID','Band']+[x[2] for x in FILTERS]
    sc4k=pd.read_csv(root/'data/REGRESSION/tables/PredictionDATAFRAME.csv',usecols=cols)
    pred=pd.read_csv(root/'COMPARISON/Predictions32.csv',usecols=['ID','pr'])
    cosmos=pd.read_csv(root/'cosmos2020/COSMOS2020.csv',usecols=['ID','lp_zBEST']+[x[2] for x in FILTERS])
    cand=pred.merge(cosmos,on='ID',how='inner',validate='one_to_one'); cand=cand[cand.pr>=.9].copy()
    observed=121.567*(1+cand.lp_zBEST) # nm; only selects nearest available filter label
    cand['candidate_filter']=[min(FILTERS,key=lambda x:abs(x[1]-w))[0] for w in observed]
    cand['excess_proxy_mag']=np.nan
    for band in BY_BAND: cand.loc[cand.candidate_filter==band,'excess_proxy_mag']=excess(cand.loc[cand.candidate_filter==band],band)
    sc4k['excess_proxy_mag']=np.nan
    for band in BY_BAND: sc4k.loc[sc4k.Band==band,'excess_proxy_mag']=excess(sc4k.loc[sc4k.Band==band],band)
    RUN.mkdir(parents=True)
    cand.to_csv(RUN/'p_ge_0_9_narrowband_excess_proxy.csv',index=False)
    sc4k[['ID','Band','excess_proxy_mag']].to_csv(RUN/'sc4k_narrowband_excess_proxy.csv',index=False)
    fig,ax=plt.subplots(figsize=(9,5));
    for label,frame,color in [('SC4K known LAE',sc4k,'#3ca370'),('CNN p >= 0.9',cand,'#c55a45')]: ax.hist(frame.excess_proxy_mag.dropna(),bins=np.linspace(-3,3,61),density=True,histtype='step',linewidth=2,label=f'{label} (n={frame.excess_proxy_mag.notna().sum():,})',color=color)
    ax.axvline(0,color='black',linewidth=1); ax.set(xlabel='continuum proxy − target-filter magnitude',ylabel='Densidade',title='Diagnóstico exploratório de excesso narrowband'); ax.legend(); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(RUN/'excess_proxy_comparison.png',dpi=200); plt.close(fig)
    report={'candidate_total':len(cand),'candidate_usable':int(cand.excess_proxy_mag.notna().sum()),'sc4k_total':len(sc4k),'sc4k_usable':int(sc4k.excess_proxy_mag.notna().sum()),'definition':'positive values indicate target filter brighter than linearly interpolated neighbouring-filter magnitude','limitations':['NB392 and NB501 magnitude columns are absent from the copied COSMOS table and are excluded.','Filter labels were used as approximate central wavelengths.','No transmission curve, zero-point, extinction correction, uncertainty propagation or calibrated flux conversion was used.','Candidate filter comes from lp_zBEST and is therefore a photo-z-guided hypothesis, not a confirmed line association.']}
    (RUN/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n'); print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__': main()
