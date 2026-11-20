# Front matter, abstract and contents

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="1" end="16" />
  <thesis_page_start>front matter</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>abstract</tag><tag>scope</tag><tag>lae</tag><tag>cnn</tag><tag>sc4k</tag><tag>cosmos2020</tag></tags>

## PDF page 1 | thesis page n/a

<page pdf="1" thesis_page="n/a">

Unveiling the physical conditions for Lyman-α photons escape using Neural Network Activations Bruno Cerqueira Master in Astronomy and Astrophysics Department of Physics and Astronomy Faculty of Sciences of the University of Porto 2025

</page>

## PDF page 2 | thesis page n/a

<page pdf="2" thesis_page="n/a">

Unveiling the physical conditions for Lyman- α photons escape using Neural Network Activations Bruno Cerqueira Dissertation carried out as part of the Master in Astronomy and Astrophysics Department of Physics and Astronomy 2025 Supervisor Dr. Ana Paulino-Afonso, Researcher, Instituto de Astrofísica e Ciências do Espaço, Universidade do Porto Co-supervisor Dr. José Fonseca, Researcher, Instituto de Astrofísica e Ciências do Espaço, Universidade do Porto

</page>

## PDF page 3 | thesis page n/a

<page pdf="3" thesis_page="n/a">



</page>

## PDF page 4 | thesis page n/a

<page pdf="4" thesis_page="n/a">



</page>

## PDF page 5 | thesis page n/a

<page pdf="5" thesis_page="n/a">

Acknowledgements First and foremost, I would like to express my deepest gratitude to Dra. Ana PaulinoAfonso, Dr. Jos ´e Fonseca, and Dr. Andrew Humphrey for their unwavering support and invaluable guidance throughout this journey. A special thanks to MSc. Afonso Vale, whose technical assistance and continuous encouragement were truly appreciated. I am also immensely thankful to my parents, Jose Cicero and Cleonildes and my brother, Daniel, for giving me the opportunity to pursue this path and for their unwavering emotional support along the way. A special mention goes to my cat, Banguela, and my dog, Orion, who probably know better than anyone how many hours I spent researching instead of brushing them. My sincere thanks also go to the IA/CAUP team for their insightful discussions and collaborative environment, and to the professors and staff at FCUP , whose dedication helped shape a rigorous and inspiring academic experience. I, Bruno Barbosa Cerqueira, acknowledge funding by Fundac ¸ ˜ao para a Ci ˆencia e a Tecnologia (FCT) through the research grants UIDB/04434/2020 and UIDP/04434/2020, and in the form of an exploratory project with the EXPL/FIS-AST/1085/2021 reference (PI: Paulino-Afonso). This research used COSMOS2020: A panchromatic view of the Universe to z - 10 from two complementary catalogues, Weaver et al. (2022). Based on observations collected at the European Southern Observatory under ESO programme ID 179.A-2005 and on data products produced by CALET and the Cambridge Astronomy Survey Unit on behalf of the UltraVISTA consortium. HETDEX is led by the University of Texas at Austin McDonald Observatory and Department of Astronomy with participation from the Ludwig-Maximilians-Universit ¨at M ¨unchen, Max-Planck-Institut f ¨ur Extraterrestrische Physik (MPE), Leibniz-Institut f ¨ur Astrophysik Potsdam (AIP), Texas A&M University, Pennsylvania State University, Institut f ¨ur Astrophysik G ¨ottingen, The University of Oxford, Max-Planck-Institut f ¨ur Astrophysik (MPA), The University of Tokyo and Missouri University of Science and Technology. Observations for HETDEX were obtained with the Hobby-Eberly Telescope (HET),

</page>

## PDF page 6 | thesis page n/a

<page pdf="6" thesis_page="n/a">

which is a joint project of the University of Texas at Austin, the Pennsylvania State University, Ludwig-Maximilians-Universit¨at M ¨unchen, and Georg-August-Universit ¨at G ¨ottingen. The HET is named in honor of its principal benefactors, William P . Hobby and Robert E. Eberly. The Visible Integral-field Replicable Unit Spectrograph (VIRUS) was used for HETDEX observations. VIRUS is a joint project of the University of Texas at Austin, Leibniz-Institut f ¨ur Astrophysik Potsdam (AIP), Texas A&M University, MaxPlanck-Institut f¨urExtraterrestrische Physik (MPE), Ludwig-Maximilians-Universit¨at M¨unchen, Pennsylvania State University, Institut f ¨ur Astrophysik G ¨ottingen, University of Oxford, and the Max-Planck-Institut fur Astrophysik (MPA). The authors acknowledge the Texas Advanced Computing Center (TACC) at The University of Texas at Austin for providing high performance computing, visualization, and storage resources that have contributed to the research results reported within this paper. URL: http://www.tacc.utexas.edu Funding for HETDEX has been provided by the partner institutions, the National Science Foundation, the State of Texas, the US Air Force, and by generous support from private individuals and foundations. Finally, I extend my appreciation to the SC4K team [1] for making their catalog publicly available, an essential resource that made this work possible.

</page>

## PDF page 7 | thesis page n/a

<page pdf="7" thesis_page="n/a">

UNIVERSIDADE DO PORTO Abstract Faculdade de Ciˆencias da Universidade do Porto Departamento de F´ısica e Astronomia MSc. Astronomy and Astrophysics Unveiling the physical conditions for Lyman-α photons escape using Neural Network Activations by Bruno CERQUEIRA Understanding the conditions that allow Lyman-α photons to escape from galaxies is essential for studying galaxy evolution and the early Universe. Traditional LAE (Lymanα emitter) selection methods, such as narrow-band imaging or spectroscopic follow-up, limit the efficiency and scalability of identifying these objects in large photometric surveys. This thesis investigates whether deep learning models, specifically convolutional neural networks (CNNs), can identify LAEs and estimate their emission properties using only broadband imaging. RGB composite images were built from broadband photometry using sources from the SC4K and COSMOS2020 catalogs. A CNN was trained to classify LAEs and nLAEs, while separate regression models were developed to estimate redshift, Lyman-α luminosity, and equivalent width. The classifier achieved an overall accuracy of ∼75.84%, with a F1-score of 75.51% across perturbed datasets. Cross-matching with HETDEX sources showed the model maintained a high mean precision of 86.41%. The regression models achieved an average absolute error (MAE) of 0.032 for redshift, for log equivalent width, and for Lyman- α luminosity. Saliency maps and perturbation analysis revealed that the models primarily focus on compact, central regions of the sources, consistent with known properties of LAEs. This suggests that CNNs can learn physical features relevant to Lyman-α escape. This work shows that deep learning can complement traditional LAE selection, enabling scalable analysis of photometric data and supporting future applications in surveys like Euclid and MOONS. Keywords: galaxy, Lyman-α emitters, Lyman-α escape, broadband photometry, convolutional neural networks, high redshift, saliency maps, SC4K

</page>

## PDF page 8 | thesis page n/a

<page pdf="8" thesis_page="n/a">



</page>

## PDF page 9 | thesis page n/a

<page pdf="9" thesis_page="n/a">

UNIVERSIDADE DO PORTO Resumo Faculdade de Ciˆencias da Universidade do Porto Departamento de F´ısica e Astronomia Mestrado Astronomia e Astrof´ısica Desvendando as condi¸ c˜ oes f´ ısicas para a fuga de f´ otons Lyman-α usando Ativa¸ c˜ oes de Redes Neurais por Bruno CERQUEIRA Compreender as condic ¸˜oes que permitem a fuga de f ´otons de Lyman-α das gal ´axias ´e essencial para o estudo da evoluc ¸˜ao gal ´actica e do Universo primordial. M ´etodos tradicionais de selec ¸˜ao de LAEs (emissores de Lyman- α), como imageamento com filtros de banda estreita ou acompanhamento espectrosc ´opico, limitam a efici ˆencia e a escalabilidade na identificac ¸˜ao desses objetos em grandes levantamentos fotom ´etricos. Esta dissertac ¸˜ao investiga se modelos de aprendizado profundo, especificamente redes neurais convolucionais (CNNs), podem identificar LAEs e estimar suas propriedades de emiss˜ao utilizando apenas imagens em banda larga. Imagens RGB compostas foram constru ´ıdas a partir de fotometria em banda larga usando fontes dos cat´alogos SC4K e COSMOS2020. Uma CNN foi treinada para classificar LAEs e nLAEs, enquanto modelos de regress ˜ao independentes foram desenvolvidos para estimar redshift, luminosidade de Lyman- α e largura de linha equivalent. O classificador alcanc ¸ou uma acur´acia global de aproximadamente 75.84%, com uma mediana de F1-score de 75.51% entre os diferentes conjuntos de dados perturbados. O cruzamento com fontes do cat ´alogo HETDEX demonstrou que o modelo manteve uma precis ˜ao m´edia elevada de 86.41%. Os modelos de regress ˜ao obtiveram um erro absoluto m ´edio (MAE) de 0.032 para redshift, log da largura de linha equivalente, e luminosidade de Lyman- α. Mapas de sali ˆencia e an ´alises de perturbac ¸˜ao revelaram que os modelos concentram-se principalmente nas regi˜oes centrais e compactas das fontes, em concord ˆancia com as propriedades conhecidas de LAEs. Isso sugere que as CNNs conseguem aprender caracter ´ısticas f´ısicas relevantes para a fuga de f ´otons de Lyman-α. Este trabalho mostra que o uso de deep learning pode complementar a selec ¸˜ao

</page>

## PDF page 10 | thesis page n/a

<page pdf="10" thesis_page="n/a">

tradicional de LAEs, permitindo uma an´alise escal´avel de dados fotom´etricos e apoiando aplicac ¸˜oes futuras em levantamentos como o Euclid e o MOONS. Palavras-chave: gal´axias, emissores de Lyman- α, escape de Lyman- α, fotometria de bandas largas, redes neurais convolucionais, alto redshift , mapas de saliˆencia, SC4K

</page>

## PDF page 11 | thesis page n/a

<page pdf="11" thesis_page="n/a">

Contents Acknowledgements i Abstract iii Resumo v Contents vii List of Figures ix List of Tables xi 1 Introduction 1 2 Data 13 2.1 Catalogs and surveys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 2.1.1 Cosmos2020 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 2.1.2 Sc4k . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15 2.2 Data processing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17 2.3 Image construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22 3 Methods 23 3.1 Deep learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 3.1.1 Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 3.1.2 Activation functions in neural networks . . . . . . . . . . . . . . . . . 26 3.1.2.1 ReLU (rectified linear unit) . . . . . . . . . . . . . . . . . . . 26 3.1.2.2 Sigmoid . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27 3.1.2.3 Softmax . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27 3.1.2.4 Linear . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27 3.1.3 Metrics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28 3.2 Methodology overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 3.2.1 Classification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31 3.2.1.1 Model architecture . . . . . . . . . . . . . . . . . . . . . . . . 31 3.2.1.2 Fine-tune . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35 3.2.1.3 Model comparison . . . . . . . . . . . . . . . . . . . . . . . . 36 3.2.1.4 Perturbation analysis and saliency maps . . . . . . . . . . . 38 3.2.2 Regression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39 vii

</page>

## PDF page 12 | thesis page n/a

<page pdf="12" thesis_page="n/a">

viii UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 3.2.2.1 Independent cnn models for each target . . . . . . . . . . . 39 3.2.2.2 Chained regression using redshift predictions as auxiliary input . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44 3.2.2.3 Joint multi-target regression with a single cnn . . . . . . . . 47 3.2.2.4 Performance evaluation . . . . . . . . . . . . . . . . . . . . . 49 4 Results 51 4.1 Classification results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51 4.2 Regression results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53 4.2.1 Independent CNN models for each target . . . . . . . . . . . . . . . . 54 4.2.2 Chained regression using redshift predictions as auxiliary input . . . 57 4.2.3 Joint multi-target regression with a single cnn . . . . . . . . . . . . . 58 4.2.4 Summary and comparison of regression strategies . . . . . . . . . . . 62 5 Discussion 65 5.1 Catastrophic failures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65 5.2 Impact of data perturbations in the model performance . . . . . . . . . . . . 72 5.3 Interpretability analysis of CNN activations . . . . . . . . . . . . . . . . . . . 77 6 Conclusion and future directions 83 Bibliography 85

</page>

## PDF page 13 | thesis page n/a

<page pdf="13" thesis_page="n/a">

List of Figures 1.1 An example of narrow-band selected Ly α emitter at z ≈ 6.6 ) . . . . . . . . . 4 1.2 An example of Ly α emitter candidate . . . . . . . . . . . . . . . . . . . . . . . 5 2.1 Normalized filters from COSMOS2020 and SC4K highlighting selected broadband filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15 2.2 Sc4k LLyα and log10(EW0) distributions . . . . . . . . . . . . . . . . . . . . . 17 2.3 Distribution of I-band Magnitude vs. Redshift . . . . . . . . . . . . . . . . . 19 2.4 LAE dataset redshift distribution . . . . . . . . . . . . . . . . . . . . . . . . . 20 2.5 LAE dataset log 10(EW0) distribution . . . . . . . . . . . . . . . . . . . . . . . 20 2.6 LAE dataset LLyα scaled distribution . . . . . . . . . . . . . . . . . . . . . . . 21 2.7 Example of RGB image used as final input for the CNN . . . . . . . . . . . . 22 3.1 Hierarchical Relationship between Artificial Intelligence, Machine Learning, and Deep Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24 3.2 Preprocessing and modeling pipeline for LAEs and nLAEs . . . . . . . . . . 31 3.3 Initial CNN architecture before tuning . . . . . . . . . . . . . . . . . . . . . . 32 3.4 Final tuned CNN architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . 33 3.5 Accuracy comparison between the CNN with and without tune . . . . . . . 35 3.6 F1 score comparison between the CNN with and without tune . . . . . . . . 36 3.7 Comparison Accuracy and F1-score across architectures . . . . . . . . . . . . 36 3.8 Number of parameters per compiled model . . . . . . . . . . . . . . . . . . . 37 3.9 Examples of saliency maps for LAE and nLAE sources . . . . . . . . . . . . 39 3.10 Independent CNN models for Redshift and LogEW 0 . . . . . . . . . . . . . . 42 3.11 Independent CNN model for LLyα . . . . . . . . . . . . . . . . . . . . . . . . 43 3.12 Chained LLyα regression using redshift as auxiliary input . . . . . . . . . . . 46 3.13 Joint multi-target regression single cnn . . . . . . . . . . . . . . . . . . . . . . 48 4.1 Confusion Matrix of the sources spectroscopically confirmed by HETDEX [102] . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52 4.2 Redshift model performance (independent CNN) . . . . . . . . . . . . . . . 54 4.3 Redshift prediction histogram (independent CNN) . . . . . . . . . . . . . . . 55 4.4 log 10(EW0) model performance (independent CNN) . . . . . . . . . . . . . . 55 4.5 log 10(EW0) prediction histogram (independent CNN) . . . . . . . . . . . . . 56 4.6 Lyman- α luminosity model performance (independent CNN) . . . . . . . . 56 4.7 Lyman- α luminosity prediction histogram (independent CNN) . . . . . . . 57 4.8 Lyman- α model performance with redshift input . . . . . . . . . . . . . . . . 58 4.9 Lyman- α luminosity prediction histogram with redshift input . . . . . . . . 58 4.10 Performance of the joint multi-target regression using a single CNN . . . . . 59 ix

</page>

## PDF page 14 | thesis page n/a

<page pdf="14" thesis_page="n/a">

x UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 4.11 Histogram of redshift predictions from the multi-target model . . . . . . . . 60 4.12 Histogram of log10EW0 predictions from the multi-target model . . . . . . 60 4.13 Histogram of LLyα predictions from the multi-target model . . . . . . . . . . 61 5.1 Top catastrophic errors for nLAEs RGB images . . . . . . . . . . . . . . . . . 66 5.2 Top catastrophic failures for LAEs RGB images . . . . . . . . . . . . . . . . . 69 5.3 Accuracy across all datasets . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73 5.4 F1-score across all datasets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73 5.5 Confusion matrices for perturbed datasets compared with HETDEX . . . . 74 5.6 Correlation matrix of predictions across datasets . . . . . . . . . . . . . . . . 75 5.7 Stacked saliency maps for LAE sources . . . . . . . . . . . . . . . . . . . . . 78 5.8 Stacked saliency maps for nLAE sources . . . . . . . . . . . . . . . . . . . . . 79 5.9 Stacked saliency maps of catastrophic nLAE misclassifications . . . . . . . . 81 5.10 Stacked saliency maps of catastrophic LAE misclassifications . . . . . . . . . 82

</page>

## PDF page 15 | thesis page n/a

<page pdf="15" thesis_page="n/a">

List of Tables 2.1 Adapted from [1], Describe the filter, redshift range, and the number of LAE candidates for each slice, a total of 12 medium bands and 4 narrow bands. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16 3.1 Structure of the independent log 10(EW0) . . . . . . . . . . . . . . . . . . . . . 40 3.2 Structure of the independent LLyα model . . . . . . . . . . . . . . . . . . . . . 41 3.3 Structure of the independent redshift model . . . . . . . . . . . . . . . . . . . 41 3.4 Structure of the Model Lyman Ensemble . . . . . . . . . . . . . . . . . . . . . 45 3.5 Structure of the Model Together First Attempt . . . . . . . . . . . . . . . . . 47 4.1 Top 15 LAE predictions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53 4.2 Top 15 LAE predictions over HETDEX . . . . . . . . . . . . . . . . . . . . . . 53 4.3 Random 15 regression predictions from the joint CNN . . . . . . . . . . . . . 63 5.1 Top Catastrophic errors for nLAEs . . . . . . . . . . . . . . . . . . . . . . . . 66 5.2 Additional characteristics for catastrophic failures in nLAEs . . . . . . . . . 67 5.3 Top 5 nLAE catastrophic failures over test set for each dataset. . . . . . . . . 68 5.4 Top 5 catastrophic failures for LAEs. . . . . . . . . . . . . . . . . . . . . . . . 69 5.5 Additional characteristics for LAE catastrophic failures. . . . . . . . . . . . . 70 5.6 Top LAE predictions across datasets . . . . . . . . . . . . . . . . . . . . . . . 71 5.7 Distribution of prediction scores across LAE probability bins . . . . . . . . . 72 5.8 Comparison of model performance across datasets over HETDEX crossmatched sources . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 76 xi

</page>

## PDF page 16 | thesis page n/a

<page pdf="16" thesis_page="n/a">



</page>
