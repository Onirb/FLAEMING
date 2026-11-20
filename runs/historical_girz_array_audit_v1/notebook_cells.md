## FLAEMING_sortSource.ipynb — cell 15
```python
#making rgb image with samples from above

from astropy.visualization import make_lupton_rgb


crossmatch= [ ]
for j in range (0,len(source_data)):
    matched=CROSMATCHMAPAmatched['MatchedPSFNumber'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/'+filtro+'/crossmatch/'+str(j)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/'+filtro+'/crossmatch/'+str(j)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
   
    file_nameip=base_path + '/data/'+filtro+'/crossmatch/'+str(j)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    g = fits.open(g_name)[0].data
    r = fits.open(r_name)[0].data
    i = fits.open(i_name)[0].data
    filename='test.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    fig, ax = pl.subplots()
    im = ax.imshow(rgb_default, origin='lower')
    pl.savefig(base_path + '/data/RGB_GIR/crossmatch/'+str(j)+'_CROSSMATCH_SUB_RGB_'+str(texto)+'.jpg')
    pl.close(fig)
    test=str(j)+'_CROSSMATCH_SUB_RGB_'+str(texto)+'.jpg'
    crossmatch.append(test)

sc4klist= pd.DataFrame (crossmatch,columns = ['ID'])
sc4klist
```

## RGBGeneration.ipynb — cell 40
```python
#filter_list=['gp','ip','rp','zp']
#filter_list=['zp']
#filtro=str(filter_list[i])
crossmatch= [ ]
for j in range (0,len(source_data)):
    matched=CROSMATCHMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= source_data['SC4K'].iloc[j]    
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)

        
    filtro= 'gp'
    file_namegp = base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'   
    gp = fits.open(file_namegp)[0].data
    filtro= 'ip'
    file_nameip = base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    ip = fits.open(file_nameip)[0].data
    filtro= 'rp'
    file_namerp = base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    rp = fits.open(file_namerp)[0].data
    filtro= 'zp'
    file_namezp = base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    zp = fits.open(file_namezp)[0].data


    array4d= np.array([
                        gp,ip,rp,zp               
    ])

    hdul = fits.HDUList()
    hdul.append(fits.PrimaryHDU())

    for data in array4d:
        hdul.append(fits.ImageHDU(data))
    nameip= fits.open(file_nameip)
    hdul[0].header.update(nameip[0].header)
    
    hdul.writeto(base_path + '/data/Array_GIRZ/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_ARRAY_'+str(texto)+'.fits',overwrite=True)
    test=str(j)+'_'+str(ID)+'_CROSSMATCH_ARRAY_'+str(texto)+'.fits'
    crossmatch.append(test)

sc4klistARRAY= pd.DataFrame (crossmatch,columns = ['ID'])
sc4klistARRAY.to_csv('sc4klistARRAY.csv')
sc4klistARRAY
```

## RGBGeneration.ipynb — cell 41
```python
COSMOS= [ ]
for j in range (0,len(sample)):
    matched=sample_selectionMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= sample['ID'].iloc[j]   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)

        
    filtro= 'gp'
    file_namegp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits' 
    gp = fits.open(file_namegp)[0].data
    filtro= 'ip'
    file_nameip=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    ip = fits.open(file_nameip)[0].data
    filtro= 'rp'
    file_namerp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    rp = fits.open(file_namerp)[0].data
    filtro= 'zp'
    file_namezp = base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    zp = fits.open(file_namezp)[0].data
    
    array4d= np.array([
                        gp,ip,rp,zp               
    ])

    hdul = fits.HDUList()
    hdul.append(fits.PrimaryHDU())

    for data in array4d:
        hdul.append(fits.ImageHDU(data))
    nameip= fits.open(file_nameip)
    hdul[0].header.update(nameip[0].header)
    
    hdul.writeto(base_path + '/data/Array_GIRZ/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_ARRAY_'+str(texto)+'.fits',overwrite=True)
    test=str(j)+'_'+str(ID)+'_COSMOS_ARRAY_'+str(texto)+'.fits'
    COSMOS.append(test)

COSMOSlistARRAY= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlistARRAY.to_csv('COSMOSlistARRAY.csv')
COSMOSlistARRAY
```

## RGBGeneration.ipynb — cell 46
```python
#generating rgb images using the fits data and saving a list with the name of each file
#
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave
import matplotlib.pyplot as plt

COSMOS =[ ]
for j in range (0,len(target_table)):
    matched=sample_selectionMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= target_table['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    r_name=base_path + '/data/64x64/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'_obj.fits'
    
    filtro='gp'
    
    g_name=base_path + '/data/64x64/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'_obj.fits'
    #g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    i_name=base_path + '/data/64x64/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'_obj.fits'
    #i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/64x64/GRI/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    plt.imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist.to_csv('64x64SEXListNAMES.csv')
COSMOSlist
```

## RGBGeneration.ipynb — cell 48
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample)):
    matched=sampleMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= sample['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist.to_csv('COSMOSlist32.csv')
COSMOSlist
```

## RGBGeneration.ipynb — cell 51
```python
#same step for sc4k 
#making rgb image with samples from above

from astropy.visualization import make_lupton_rgb
from matplotlib.image import imsave

crossmatch= [ ]
for j in range (0,len(source_data)):
    matched=CROSMATCHMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= source_data['ID'].iloc[j]
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
   
    file_nameip=base_path + '/data/32x32/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)
     
    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/crossmatch/'+str(j)+'_'+str(ID)+'_CROSSMATCH_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red


    filename = base_path + '/data/32x32/LAE/' + str(j) + '_' + str(ID) + '_CROSSMATCH_SUB_RGB_' + str(texto) + '.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    
    # Save the image directly
    imsave(filename, rgb_default)
    
    test = str(j) + '_' + str(ID) + '_CROSSMATCH_SUB_RGB_' + str(texto) + '.jpg'
    crossmatch.append(test)

sc4klist = pd.DataFrame(crossmatch, columns=['ID'])
sc4klist.to_csv('sc4klist32.csv')
sc4klist
```

## RGBGeneration.ipynb — cell 53
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave
#tetando default values
#Testando2 Q=10, stretch =0.5
#Testando3 Q=4, stretch =0.5
#Testando4 Q=10, 
#Testando5 Q=10, stretch=5
#Testando6 Q=10, stretch=2
COSMOS =[ ]
for j in range (0,6):
    matched=sampleMAPAmatched['MatchedPSFNumber'].iloc[j]
    ID= sample['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/imagens analise/Testando6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g,Q=10, stretch=2,  filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist= pd.DataFrame (COSMOS,columns = ['ID'])
#COSMOSlist.to_csv('COSMOSlist7575.csv')
COSMOSlist
```

## RGBGeneration.ipynb — cell 75
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample1)):
    matched=sampleMAPAmatched1['MatchedPSFNumber'].iloc[j]
    ID= sample1['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample1/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample1/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample1/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample1/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist1= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist1.to_csv('COSMOSlist32_1.csv')
COSMOSlist1
```

## RGBGeneration.ipynb — cell 81
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample2)):
    matched=sampleMAPAmatched2['MatchedPSFNumber'].iloc[j]
    ID= sample2['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample2/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample2/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample2/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample2/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist2= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist2.to_csv('COSMOSlist32_2.csv')
COSMOSlist2
```

## RGBGeneration.ipynb — cell 88
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample3)):
    matched=sampleMAPAmatched3['MatchedPSFNumber'].iloc[j]
    ID= sample3['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample3/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample3/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample3/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample3/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist3= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist3.to_csv('COSMOSlist32_3.csv')
COSMOSlist3
```

## RGBGeneration.ipynb — cell 92
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample4)):
    matched=sampleMAPAmatched4['MatchedPSFNumber'].iloc[j]
    ID= sample4['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample4/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample4/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample4/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample4/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist4= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist4.to_csv('COSMOSlist32_4.csv')
COSMOSlist4
```

## RGBGeneration.ipynb — cell 96
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample5)):
    matched=sampleMAPAmatched5['MatchedPSFNumber'].iloc[j]
    ID= sample5['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample5/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample5/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample5/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample5/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist5= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist5.to_csv('COSMOSlist32_5.csv')
COSMOSlist5
```

## RGBGeneration.ipynb — cell 100
```python
#generating rgb images using the fits data and saving a list with the name of each file
from astropy.visualization import make_lupton_rgb
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from matplotlib.image import imsave

COSMOS =[ ]
for j in range (0,len(sample6)):
    matched=sampleMAPAmatched6['MatchedPSFNumber'].iloc[j]
    ID= sample6['ID'].iloc[j]
   
    if matched<=9:
        texto='00'+str(matched)
    elif matched<=99:
        texto='0'+str(matched)
    else:
        texto=str(matched)
    filtro='rp'
    
    file_namerp=base_path + '/data/32x32/pertubation/sample6/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    r_name = get_pkg_data_filename(file_namerp)

    filtro='gp'
    
    file_namegp=base_path + '/data/32x32/pertubation/sample6/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    g_name = get_pkg_data_filename(file_namegp)

    filtro='ip'
    
    file_nameip=base_path + '/data/32x32/pertubation/sample6/'+filtro+'/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    i_name = get_pkg_data_filename(file_nameip)

    #filtro='zp'
    
    #file_namezp=base_path + '/data/'+filtro+'/CSNONLA/REDSHIFT 2 -6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+filtro+'_'+str(texto)+'.fits'
    #z_name = get_pkg_data_filename(file_namezp)

    

    g = fits.open(g_name)[0].data  #blue
    r = fits.open(r_name)[0].data  #green
    i = fits.open(i_name)[0].data  #red
    #z = fits.open(z_name)[0].data  #red
    #x=(i+z)/2 # Red
    filename=base_path + '/data/32x32/pertubation/sample6/NONLAE/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    rgb_default = make_lupton_rgb(i, r, g, filename=filename)
    imsave(filename, rgb_default)
    #pl.savefig(base_path + '/data/RGB-GRI-128/CSNONLA/REDSHIFT2-6/'+str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg')
    
    
    test=str(j)+'_'+str(ID)+'_COSMOS_SUB_'+str(texto)+'.jpg'
    COSMOS.append(test)

    

COSMOSlist6= pd.DataFrame (COSMOS,columns = ['ID'])
COSMOSlist6.to_csv('COSMOSlist32_6.csv')
COSMOSlist6
```
