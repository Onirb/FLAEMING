"""Build P(lp_zBEST bin | historical SC4K selection stratum)."""
from __future__ import annotations
import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT=Path(__file__).resolve().parents[1]
RUN=PROJECT/'runs'/'sc4k_photoz_calibration_matrix_v1'

def main():
    if RUN.exists(): raise FileExistsError(RUN)
    cfg=json.loads((PROJECT/'config'/'paths.local.json').read_text())
    root=Path(cfg['research_root'])
    df=pd.read_csv(root/'data/REGRESSION/tables/PredictionDATAFRAME.csv',usecols=['ID','Band','redshift','lp_zBEST']).dropna(subset=['lp_zBEST'])
    edges=np.arange(2.0,6.0001,.25)
    slices=sorted(df.redshift.unique())
    counts=np.vstack([np.histogram(df.loc[df.redshift==z,'lp_zBEST'],bins=edges)[0] for z in slices])
    proportions=counts/counts.sum(axis=1,keepdims=True)
    RUN.mkdir(parents=True)
    pd.DataFrame(proportions,index=[f'z_SC4K={z:.1f} (n={int((df.redshift==z).sum())})' for z in slices],columns=[f'{edges[i]:.2f}-{edges[i+1]:.2f}' for i in range(len(edges)-1)]).to_csv(RUN/'conditional_photoz_by_sc4k_slice.csv')
    fig,ax=plt.subplots(figsize=(13,5.5))
    image=ax.imshow(proportions,aspect='auto',cmap='magma',vmin=0,vmax=proportions.max())
    ax.set(yticks=np.arange(len(slices)),yticklabels=[f'{z:.1f}' for z in slices],xticks=np.arange(len(edges)-1),xticklabels=[f'{(edges[i]+edges[i+1])/2:.2f}' for i in range(len(edges)-1)],xlabel='lp_zBEST (centro do bin)',ylabel='rótulo de slice SC4K',title='P(lp_zBEST | estrato histórico SC4K)')
    for y in range(len(slices)):
        for x in range(len(edges)-1):
            if counts[y,x]: ax.text(x,y,f'{proportions[y,x]:.2f}',ha='center',va='center',fontsize=7,color='white' if proportions[y,x]>.14 else 'black')
    fig.colorbar(image,ax=ax,label='Proporção dentro da slice SC4K'); fig.tight_layout(); fig.savefig(RUN/'conditional_photoz_by_sc4k_slice.png',dpi=200); plt.close(fig)
    summary=df.groupby('redshift').agg(n=('ID','size'),photoz_median=('lp_zBEST','median'),photoz_p16=('lp_zBEST',lambda x:x.quantile(.16)),photoz_p84=('lp_zBEST',lambda x:x.quantile(.84))).reset_index()
    summary.to_csv(RUN/'slice_summary.csv',index=False)
    (RUN/'README.md').write_text('# Matriz descritiva photo-z / SC4K\n\nAs linhas são estratos históricos de seleção SC4K, criados manualmente a partir de `Band` no notebook de seleção; não são redshifts individuais de referência. Cada linha soma um. Esta é P(lp_zBEST bin | estrato SC4K), não uma probabilidade posterior P(slice | lp_zBEST) nem uma calibração física.\n',encoding='utf-8')
    print(json.dumps({'rows_with_photoz':len(df),'slices':len(slices),'run':str(RUN)},ensure_ascii=False))
if __name__=='__main__': main()
