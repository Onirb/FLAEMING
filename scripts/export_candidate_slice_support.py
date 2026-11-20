"""Attach empirical SC4K photo-z slice support to CNN candidates.

Support is P(photo-z bin | historical SC4K stratum); it is not P(slice | candidate).
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

PROJECT=Path(__file__).resolve().parents[1]
RUN=PROJECT/'runs'/'candidate_slice_support_v1'
EDGES=np.arange(2.0,6.0001,.25)

def main():
    if RUN.exists(): raise FileExistsError(RUN)
    cfg=json.loads((PROJECT/'config'/'paths.local.json').read_text())
    root=Path(cfg['research_root'])
    sc4k=pd.read_csv(root/'data/REGRESSION/tables/PredictionDATAFRAME.csv',usecols=['redshift','lp_zBEST']).dropna()
    pred=pd.read_csv(root/'COMPARISON/Predictions32.csv',usecols=['ID','pr','class'])
    cosmos=pd.read_csv(root/'cosmos2020/COSMOS2020.csv',usecols=['ID','lp_zBEST'])
    candidates=pred.merge(cosmos,on='ID',how='inner',validate='one_to_one')
    slices=sorted(sc4k.redshift.unique())
    matrix=np.vstack([np.histogram(sc4k.loc[sc4k.redshift==z,'lp_zBEST'],bins=EDGES)[0] for z in slices]).astype(float)
    matrix/=matrix.sum(axis=1,keepdims=True)
    usable=candidates[candidates.lp_zBEST.between(2,6,inclusive='both')].copy()
    indices=np.clip(np.digitize(usable.lp_zBEST,EDGES,right=False)-1,0,len(EDGES)-2)
    for position,z in enumerate(slices): usable[f'support_z_{z:.1f}']=matrix[position,indices]
    support_cols=[f'support_z_{z:.1f}' for z in slices]
    usable['max_support']=usable[support_cols].max(axis=1)
    usable['best_supported_slice']=usable[support_cols].idxmax(axis=1).str.replace('support_z_','',regex=False).astype(float)
    RUN.mkdir(parents=True)
    for name,frame in [('p_ge_0_5',usable[usable.pr>=.5]),('p_ge_0_9',usable[usable.pr>=.9])]:
        frame.to_csv(RUN/f'candidates_{name}_with_slice_support.csv',index=False)
    (RUN/'README.md').write_text('# Candidate slice support v1\n\nEach `support_z_*` column is the empirical frequency P(lp_zBEST bin | historical SC4K selection stratum), derived from 2,150 SC4K sources with photo-z. The SC4K labels were assigned manually by `Band` in the historical selection notebook. This is descriptive compatibility only: no selection-function prior was applied, so it must not be interpreted as P(slice | candidate), a physical redshift, or a confirmed narrowband association.\n',encoding='utf-8')
    print(json.dumps({'input_candidates':len(candidates),'photoz_2_to_6':len(usable),'p_ge_0_5':int((usable.pr>=.5).sum()),'p_ge_0_9':int((usable.pr>=.9).sum()),'run':str(RUN)},ensure_ascii=False))
if __name__=='__main__': main()
