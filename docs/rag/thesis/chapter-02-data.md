# Chapter 2 — Data

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="29" end="38" />
  <thesis_page_start>13</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>data</tag><tag>catalog</tag><tag>sc4k</tag><tag>cosmos2020</tag><tag>subaru</tag><tag>rgb</tag><tag>data-processing</tag><tag>sampling</tag><tag>preprocessing</tag></tags>

## PDF page 29 | thesis page 13

<page pdf="29" thesis_page="13">

Chapter 2 Data The data used in this study originates from three primary sources: two for tabular data and one for imaging. The SC4K survey [1] and the COSMOS 2020 catalog [63] were selected due to the exceptional data quality, extensive multi-wavelength coverage, and reliable photometric redshift estimates provided by the COSMOS field. The COSMOS dataset is particularly valuable as it hosts the largest, most homogeneous, and consistently defined sample of LAEs available to date making it the optimal environment to study LAEs using machine learning techniques. To ensure model robustness and avoid class imbalance, we constructed a balanced LAE dataset nd seven comparison datasets containing other Star-Forming Galaxies (oSFGs) which we refer to as nLAEs. All datasets contain 3317 sources, mimicking the LAE dataset redshift and i maginitude bin distribution and were used for training, testing, and validation. A separate prediction dataset was also constructed using the remaining sources from COSMOS2020. The details of this procedure are described in Section 2.2. For imaging data, RGB images were generated using observations from the Subaru Suprime-Cam [77], an imaging camera installed on the 8.2m Subaru telescope. The SuprimeCam offers a wide field of view of 1.5 degrees in diameter and is equipped with a variety of filters, including 5 broadband filters (g, r, i, z, y), 4 narrow-band filters, and several medium-band filters. For this work, we specifically used the homogenized broadband filters g+, r+, and i+ from the HSC Subaru to construct RGB images. All tables and the full source code used in this study are openly available at https://github.com/Onirb/Tese, ensuring reproducibility and enabling future research. 13

</page>

## PDF page 30 | thesis page 14

<page pdf="30" thesis_page="14">

14 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 2.1 Catalogs and surveys 2.1.1 Cosmos2020 The COSMOS2020 catalog includes two major photometric versions: Classic and Farmer. While the Farmer catalog provides profile-fitting photometry with higher precision in localized regions, its coverage is limited by mask restrictions and constrained primarily to the UltraVISTA footprint. For this study, the Classic version is adopted, which offers reliable aperture photometry and ensures complete and uniform spatial coverage across the full COSMOS field. This choice facilitates consistent comparison with the SC4K sample, which also spans the full field [63]. The Cosmic Evolution Survey (COSMOS) 2020 [63] is pivotal in extragalactic astronomy, offering a comprehensive view of cosmic evolution. It details the meticulous collection, processing, and analysis of imaging data within the COSMOS field, spanning approximately 2 square degrees. This effort resulted in the creation of a refined reference photometric Redshift catalog, encompassing a vast ensemble of 1.7 million sources. The catalog encompasses a rich array of multi-wavelength photometry data, with nearly 966,000 sources measured across all available broadband data. The photometry extraction process involved the utilization of traditional aperture photometric methods alongside a profile-fitting photometric extraction tool termed ”The Farmer”, developed specifically for that study. Figure 2.1 display the filters of the Cosmos2020 with a brighter color the broadband filters that we choose to work with, the narrow and medium bands filters are normalized with 0.3 and in grey, while the others are normalized in 1 with color.

</page>

## PDF page 31 | thesis page 15

<page pdf="31" thesis_page="15">

2. D ATA 15 FIGURE 2.1: Normalized transmission curves of filters used in the COSMOS2020 and SC4K surveys. Broadband filters are displayed in color and normalized to 1, while narrow- and medium-band filters are shown in gray and normalized to 0.3. The three broadband filters used to construct the RGB images (g+, r+, i+) are highlighted with a thicker black contour and increased opacity. 2.1.2 Sc4k The Slicing the Cosmos 4k (SC4k) [1] selects a total of 3908 LAEs using narrow and medium bands techniques over the COSMOS field, their selection is inside a Redshift range of 2 to 6, passing by the star formation peak, until the re-ionization era. There are two criteria one to select the Lyman break and the other to remove stars or red galaxies that have a strong Balmer break that mimics the Lyman break, in agreement with [78]. The SC4k survey has a total of 12 medium bands and 4 narrow bands, each band has a redshift range, and we use this value to track the redshift of each source table 2.1 shows the number of LAE in each redshift slice, for a total of 3908 LAE, it also display the amount within each redshift slice for the LAE Dataset generated from this survey, a total of 3317. The Figure 2.2 displays the distribution for the Lyman Alpha luminosity and the log10 of Equivalent width for the SC4K survey. The SC4K survey provides a curated selection of LAEs using narrow and mediumband filters, but it only covers specific redshift slices and relies on visual inspection for

</page>

## PDF page 32 | thesis page 16

<page pdf="32" thesis_page="16">

16 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS TABLE 2.1: Adapted from [1], Describe the filter, redshift range, and the number of LAE candidates for each slice, a total of 12 medium bands and 4 narrow bands. Selection Filter Ly α Redshift range # LAE Candidates # LAE Dataset IA427 2.42 – 2.59 741 679 IA464 2.72 – 2.90 311 294 IA484 2.92 – 3.10 483 621 IA505 3.07 – 3.26 478 416 IA527 3.30 – 3.50 641 578 IA574 3.63 – 3.85 98 92 IA624 4.00 – 4.16 124 124 IA679 4.39 – 4.57 79 71 IA709 4.53 – 4.72 176 74 IA738 4.67 – 4.87 90 62 IA767 4.81 – 5.01 99 31 IA827 5.64 – 5.92 55 20 NB392 2.20 – 2.24 159 85 NB501 3.08 – 3.16 159 13 NB711 4.83 – 4.89 78 48 NB816 5.65 – 5.75 192 109 TOTAL 3908 3317 source validation. In contrast, the COSMOS2020 catalog offers continuous multi-band photometry over the entire COSMOS field. This difference in methodology and coverage makes COSMOS2020 an essential complementary dataset for both enriching the LAE feature set and constructing a robust comparison sample of nLAE.

</page>

## PDF page 33 | thesis page 17

<page pdf="33" thesis_page="17">

2. D ATA 17 (A) Histogram of Lyman alpha Luminosity from the sc4k data (B) Histogram of log10(EW0) from the sc4k data FIGURE 2.2: Distributions of Equivalent Width (log 10(EW0)) and Lyman Alpha Luminosity (LLyα) of the sc4k data. 2.2 Data processing The LAE dataset was constructed using the SC4K survey [1] for the initial selection of LAEs, cross-matched with the COSMOS2020 catalog [63] to obtain additional photometric features. The cross-matching was performed using TOPCAT [79], based on Right Ascension (RA) and Declination (Dec), using the Sky algorithm with a maximum error of 1 arcsecond. The matching strategy was symmetric, selecting the best match. This process resulted in 3346 matched sources.

</page>

## PDF page 34 | thesis page 18

<page pdf="34" thesis_page="18">

18 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS To reduce contamination from AGNs, we applied a cut on the ip mag APER 3 magnitude, keeping only sources withip mag APER 3 > 22, following the analysis from Calhau et al. [80]. After this filtering, the final LAE dataset consisted of 3317 sources. These objects retained all SC4K features, now complemented by COSMOS2020 measurements. The dataset was then divided into training, testing, and validation subsets. The last column in the Figure 2.1 displays the number for each readshift bin. The comparison datasets of nLAEs were created from the COSMOS 2020 catalog, specifically, the Classic Catalog, where the photometry aperture is performed on PSFhomogenized images [81], [82]. We excluded all 3317 LAE sources from COSMOS2020 and applied the following selection criteria: photometric redshift in the range 2 < z < 6 and 0 < ip mag APER 3 < 40. These limits prevent the inclusion of sources with invalid magnitudes (e.g., −1 or 99.9, used to encode missing values in astronomical catalogs). To ensure the nLAE datasets had the same redshift and magnitude distributions as the LAE sample, we defined bins in redshift (z) from 2 to 6 with step 1, and inip mag APER 3 from 22 to the LAE maximum, with step 0.5. For each bin combination, we counted the number of LAEs and randomly selected the same number of nLAE sources. This sampling strategy was repeated seven times, generating seven independent nLAE datasets, each with 3317 galaxies and identical distribution profiles to the LAE dataset. The remaining COSMOS2020 sources, after removing the LAE dataset and the first nLAE dataset, were grouped into a prediction dataset containing 191,847 unlabeled sources. Figure 2.3 illustrates the redshift and ip mag distribution for the LAE and the seven nLAE datasets. The LAE sample is shown in green with bars and dots, and each nLAE dataset is represented by a unique color and marker style, with hatched histograms indicating the shared distribution shape. Although three types of datasets are available, LAE, nLAE, and prediction, the regression analysis is conducted exclusively on the LAE dataset, which provides well-constrained target features: redshift, Lyman Alpha Luminosity, and Equivalent Width (EW0). To optimize the performance of the Convolutional Neural Network, appropriate preprocessing is applied: Lyman Alpha Luminosity is scaled using a RobustScaler [83], and the Equivalent Width is log-transformed using base 10. Additionally, three histograms are presented in Figures 2.4 - 2.6 to provide a detailed overview of the distributions of the key physical features used in the regression analysis. Figure 2.4 shows the redshift distribution of LAEs, while Figures 2.5 and 2.6 display

</page>

## PDF page 35 | thesis page 19

<page pdf="35" thesis_page="19">

2. D ATA 19 FIGURE 2.3: The plot shows the distribution of I-band magnitude as a function of redshift for all samples, including 1 LAE and 7 nLAEs. the distributions of the log-transformed equivalent width (log 10(EW0)) and the scaled Lyman-alpha luminosity ( LLyα), respectively. These plots confirm that the LAE dataset spans a wide range of physical properties, with statistically meaningful variation in all parameters.

</page>

## PDF page 36 | thesis page 20

<page pdf="36" thesis_page="20">

20 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 2.4: Redshift Distribution: The histogram shows the distribution of redshift values in the LAE dataset, with prominent peaks around 2.5 and 3.0, and smaller peaks beyond 3.5. FIGURE 2.5: LogEW0 histogram: Displays the distribution of log-transformed Equivalent Width (log10(EW0)) values, which is skewed to the right, indicating a higher number of sources with lower values.

</page>

## PDF page 37 | thesis page 21

<page pdf="37" thesis_page="21">

2. D ATA 21 FIGURE 2.6: LLyα distribution: Illustrates the distribution of scaled Lyman Alpha Luminosity (LyaLum scaled) values after scaling, with a peak around the mean and a long tail towards higher values.

</page>

## PDF page 38 | thesis page 22

<page pdf="38" thesis_page="22">

22 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 2.3 Image construction We choose to work with the broadband GRI, and Homogenized PSF from [77]. The GRI broadband filters were selected because they provide high signal-to-noise ratios in the Subaru images and cover the rest-frame UV and optical regions most relevant to LAE morphology at redshifts 2 to 6. Figure 2.1 provides insight into the range of these filters. Using the python package Astropy [84] cut the fits images by the filter from the mosaic, in sequence, combine them using make lupton [85] and generate the JPG images in RGB with default configuration, size 32x32. We chose a final image size of 32x32 pixels based on empirical testing that showed no performance improvement when using 64x64. The reduced size limits the inclusion of background noise while preserving the key morphological features of the sources. The RGB image construction uses g+ as blue, r+ as green, and i+ as red, following standard astronomical color mapping conventions. The resulting images are shown in Fig 2.7 together with the filters in which the first row is a LAE source while the second contains nLAE source. (A) GP (blue) (B) RP (green) (C) IP (red) (D) LAE: RGB (E) GP (blue) (F) RP (green) (G) IP (red) (H) nLAE: RGB FIGURE 2.7: Example of RGB image used as final input for the CNN models, the first-row are nonLAE sources, while the second are LAE sources

</page>
