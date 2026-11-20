# Chapter 5 — Discussion

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="81" end="98" />
  <thesis_page_start>65</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>discussion</tag><tag>limitations</tag><tag>catastrophic-failures</tag><tag>perturbation</tag><tag>interpretability</tag><tag>saliency</tag></tags>

## PDF page 81 | thesis page 65

<page pdf="81" thesis_page="65">

Chapter 5 Discussion This chapter discusses the interpretation of findings, model limitations, and their scientific implications. 5.1 Catastrophic failures In the analysis of the classification results, the top 5 catastrophic failures for each category were identified in the first dataset and subsequent datasets. These errors represent instances in which the model made incorrect predictions with the highest confidence, making them critical points for evaluation. Since we used 7 models, generated with the same architecture but varying the nLAE dataset, we obtained 35 catastrophic errors for each class. This analysis was performed over the test split of each dataset, enabling consistent comparison with the original values. The most significant classification errors for nLAEs in the first dataset are detailed in Table 5.1. These errors were identified by their high confidence deviation, calculated as the absolute difference between the predicted probability and the true label. Ideally, this value should be 0.0 for a perfect LAE prediction and 1.0 for a perfect nLAE prediction. 65

</page>

## PDF page 82 | thesis page 66

<page pdf="82" thesis_page="66">

66 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS TABLE 5.1: Top 5 catastrophic errors with original class nLAE and predicted class LAE, displaying the COSMOS2020 ID, the predicted probability, predicted class, and original class. ID Predicted probability Predicted class Original class 449920 0.0027 LAE (0.0) nLAE (1.0) 1088508 0.008 LAE (0.0) nLAE (1.0) 1429856 0.0135 LAE (0.0) nLAE (1.0) 238435 0.0182 LAE (0.0) nLAE (1.0) 646115 0.0296 LAE (0.0) nLAE (1.0) (A) ID: 449920 (B) ID: 1088508 (C) ID: 1429856 (D) ID: 238435 (E) ID: 646115 FIGURE 5.1: RGB images of the Top catastrophic errors for nLAEs. Each subfigure represents a significant classification error, their true label is nLAE and were predicted as LAE. All five sources appear to be central galaxies with compact morphologies. Additionally, some exhibit blue central emission, which may have contributed to misclassification. Given the limited background in these images, the black-level calibration applied during preprocessing may not have been sufficient, potentially affecting the contrast and features the CNN relies on.

</page>

## PDF page 83 | thesis page 67

<page pdf="83" thesis_page="67">

5. D ISCUSSION 67 TABLE 5.2: Additional characteristics for the catastrophic failures in nLAEs, all features are from COSMOS2020, in order ID, photometric redshift ( zphot), I-band magnitude and type of detection ID zphot I-band Magnitude Type 449920 2.33 24.58 Galaxy 1088508 2.77 25.58 Galaxy 1429856 2.09 25.37 Galaxy 238435 2.30 25.72 Galaxy 646115 2.12 25.78 Galaxy We extended this analysis across all seven datasets. Table 5.3 presents the top five nLAE sources with the highest prediction error for each dataset. These are additional examples where the model exhibited high confidence despite incorrect predictions. While the photometric redshifts for these sources vary, a considerable number lie in the expected range of LAEs, which may explain their confusion.

</page>

## PDF page 84 | thesis page 68

<page pdf="84" thesis_page="68">

68 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS TABLE 5.3: catastrophic failures over test set for each dataset. Each row shows source ID from COSMOS2020, dataset, predicted probability, original label, and COSMOS2020 photometric redshift (zphot). ID dataset prob Original label zphot 968126 2 0.113 nLAE 2.3336 261457 2 0.269 nLAE 2.0547 1240532 2 0.270 nLAE 2.4804 1032976 2 0.281 nLAE 2.3999 494835 2 0.287 nLAE 2.3392 780300 3 0.266 nLAE 5.4621 1181647 3 0.275 nLAE 2.8136 1282519 3 0.362 nLAE 2.7588 1421483 3 0.058 nLAE 5.2143 477419 3 0.076 nLAE 3.0536 633107 4 0.289 nLAE 5.3799 286967 4 0.079 nLAE 2.1565 381141 4 0.099 nLAE 2.4715 519387 4 0.109 nLAE 5.2909 1369189 4 0.120 nLAE 2.1170 1283357 5 0.293 nLAE 4.3753 909664 5 0.063 nLAE 3.0547 850212 5 0.116 nLAE 2.2765 604174 5 0.126 nLAE 2.4289 442841 5 0.169 nLAE 3.0767 1284646 6 0.240 nLAE 2.1275 443616 6 0.244 nLAE 2.6799 606823 6 0.095 nLAE 2.3393 594269 6 0.181 nLAE 2.4510 262013 6 0.184 nLAE 2.1163 374764 7 0.085 nLAE 2.3891 750374 7 0.125 nLAE 2.1535 713788 7 0.128 nLAE 2.6965 694188 7 0.149 nLAE 2.2149 1278510 7 0.223 nLAE 2.0857 The top 5 most confident misclassifications for LAEs, where true LAEs were predicted as nLAEs, are presented in Table 5.4. These catastrophic failures are characterized by high

</page>

## PDF page 85 | thesis page 69

<page pdf="85" thesis_page="69">

5. D ISCUSSION 69 predicted probabilities (close to 1.0), which indicate high model confidence in a wrong prediction. TABLE 5.4: Top 5 catastrophic failures for LAEs. The table includes the COSMOS2020 ID, the model’s predicted probability, the assigned class, and the true class label based on the SC4K. ID Predicted probability Predicted class True label 326638 0.9646 nLAE (1.0) LAE (0.0) 1176705 0.9194 nLAE (1.0) LAE (0.0) 1495768 0.8929 nLAE (1.0) LAE (0.0) 1220915 0.8919 nLAE (1.0) LAE (0.0) 511315 0.8764 nLAE (1.0) LAE (0.0) Figure 5.2 displays the RGB images for each of these top LAE misclassifications. These visual inspections help assess whether morphological or photometric properties may have led to the model’s erroneous decisions. (A) ID: 326638 (B) ID: 1176705 (C) ID: 1495768 (D) ID: 1220915 (E) ID: 511315 FIGURE 5.2: RGB images of the top catastrophic failures for LAEs. All shown sources are true LAEs that were confidently misclassified as nLAEs.

</page>

## PDF page 86 | thesis page 70

<page pdf="86" thesis_page="70">

70 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS Upon examining the images, a common trend appears: all five sources seem to be contaminated by nearby or overlapping sources, possibly introducing misleading flux or morphology. Furthermore, as observed in the nLAE analysis, these frames also contain minimal background, which may impair contrast during normalization and feature extraction. Table 5.5 presents additional astrophysical characteristics of these sources, offering further context for their classification difficulty. Notably, none of the sources have x-ray or radio detections, and most possess strong Lyman-α luminosities and equivalent widths, which usually align with LAE characteristics. TABLE 5.5: Additional characteristics for the top 5 catastrophic failures among LAEs. Values include ID from COSMOS2020, Lyman-α luminosity (LLyα), equivalent width (EW0), SC4K redshift, X-ray and radio detection flags, and lastly the photometric redshift from COSMOS2020(zphot), some sources from SC4K do not have a photometric redshift, such as ID:1495768. ID LLyα EW0 zSC4K Radio xRay zphot 326638 42.9917 280.85742 3.9 no no 3.8054 1176705 42.7816 226.30571 3.1 no no 3.0893 1495768 42.8781 57.660590 5.7 no no - 1220915 43.2163 133.32877 4.7 no no 4.2370 511315 42.9980 90.821320 3.1 no no 3.0228 As the LAE dataset remained fixed across all seven training iterations, while the nLAE subset was varied, it is expected that the same LAE sources might reappear in multiple experiments. Table 5.6 compiles the top LAE predictions for each dataset and reveals this expected redundancy. Recurrent sources suggest consistent model behavior across independent trainings, potentially pointing to intrinsic ambiguities in their image morphology or photometric context. For example, source 326638 appears in datasets 2, 3, 4, and 5, while 760745 also reoccurs in those same datasets. This consistency suggests that the model systematically identifies similar feature patterns in these objects, despite varying negative examples. Similarly, source173589 is flagged in four different datasets, reinforcing the notion that certain LAEs lie near the decision boundary, becoming highly sensitive to small variations in the training distribution. These results emphasize the need for more diversified labeled LAE samples to reduce overfitting to specific morphologies or observational artifacts.

</page>

## PDF page 87 | thesis page 71

<page pdf="87" thesis_page="71">

5. D ISCUSSION 71 TABLE 5.6: Top LAE predictions across the seven datasets. Each row contains COSMOS2020 ID, dataset number, prediction probability (prob), Lyman-α luminosity (LLyα), redshift from SC4K (zSC4K), equivalent width (EW0), radio and X-ray detection flags, and the photometric redshift from COSMOS2020 ( zphot)Repetitions indicate model consistency across different training scenarios. ID dataset prob LLyα zSC4K EW0 Radio xRay zphot 166452 2 0.856 42.7748 3.40 89.431940 no no ——– 1232790 2 0.836 42.8919 3.01 692.76923 no no 2.7464 1245590 2 0.834 43.0880 4.08 161.09081 no no 3.9725 326638 2 0.834 42.8317 3.17 82.852780 no no ——– 760745 2 0.857 43.2800 4.48 411.56403 yes no 3.9878 1176705 3 0.887 43.0986 4.60 349.75409 no no 4.4715 326638 3 0.882 42.8317 3.17 82.852780 no no ——– 1232790 3 0.881 42.8919 3.01 692.76923 no no 2.7464 173589 3 0.880 42.6747 3.40 1015.84485 no no ——– 760745 3 0.880 43.2800 4.48 411.56403 yes no 3.9878 173589 4 0.850 42.6747 3.40 1015.84485 no no ——– 1220915 4 0.850 43.3779 4.48 81.907880 no no ——– 1232790 4 0.850 42.8919 3.01 692.76923 no no 2.7464 1491967 4 0.850 43.0263 4.60 117.25982 no no ——– 326638 4 0.850 42.8317 3.17 82.852780 no no ——– 760745 5 0.970 43.2800 4.48 411.56403 yes no 3.9878 326638 5 0.965 42.8317 3.17 82.852780 no no ——– 1379702 5 0.942 42.7465 3.17 52.309050 no no ——– 1176705 5 0.916 43.0986 4.60 349.75409 no no 4.4715 405686 5 0.915 43.1485 4.77 157.72897 no no 0.5270 1402384 6 0.889 42.8381 5.70 512.16528 no no 0.2544 563030 6 0.888 43.0870 3.74 124.19489 no no 3.5006 173589 6 0.888 42.6747 3.40 1015.84485 no no ——– 1096673 6 0.888 42.9698 4.08 52.64120 no no 3.9718 1410092 6 0.888 42.8734 5.70 380.98660 no no 1.2134 1402384 7 0.949 42.8381 5.70 512.16528 no no 0.2544 371340 7 0.908 42.8034 3.74 66.662250 no no 3.1576 173589 7 0.908 42.6747 3.40 1015.8449 no no ——– 217800 7 0.908 43.2588 4.77 706.83423 no no 0.5950 166452 7 0.904 42.7748 3.40 89.431940 no no ——–

</page>

## PDF page 88 | thesis page 72

<page pdf="88" thesis_page="72">

72 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 5.2 Impact of data perturbations in the model performance To assess the robustness of our CNN, I introduced perturbations by training, validating, and testing on varied datasets with similar but distinct sources. This approach was intended to evaluate the consistency of the model’s predictions across different datasets and to understand how slight variations in input data influence model performance. A total of seven models were generated, resulting in 24,640 sources simultaneously predicted as LAEs across all runs. It is considered as LAE any source in which the prediction value is below 0.5. Table 5.7 displays the distribution of the sources in each bin interval. A total of 45,194 unique LAE prediction after combining the predictions of all models, only marginally different than the 44,295 using only the first dataset model. With a more conservative approach using a threshold of 0.1, the number of unique predictions would have been 915 over the 7 datasets. TABLE 5.7: Distribution of prediction probabilities across 10 bins, based on the median score per source over all seven models. This shows the spread of classification confidence and highlights the proportion of high-confidence LAE candidates. Bin Amount [0.0, 0.1 ) 915 [0.1, 0.2 ) 3185 [0.2, 0.3 ) 6828 [0.3, 0.4 ) 12598 [0.4, 0.5 ) 21668 [0.5, 0.6 ) 26728 [0.6, 0.7 ) 22957 [0.7, 0.8 ) 25928 [0.8, 0.9 ) 65760 [0.9, 1.0 ) 5259 The metrics were similar across the datasets, which shows that even after training different models with varying nLAEs sources, the overall performance was maintained. The average accuracy was 75.84%, as shown in Figure 5.3, and the average F1-score was 75.51%, as shown in Figure 5.4.

</page>

## PDF page 89 | thesis page 73

<page pdf="89" thesis_page="73">

5. D ISCUSSION 73 FIGURE 5.3: Accuracy across all datasets, showing that despite varying nLAEs sources the metrics overall are the same. FIGURE 5.4: F1-score across all datasets. Consistent with the accuracy, all datasets showed similar F1-score values. To further evaluate the performance of the perturbed CNN, the predictions were crossmatched with the HETDEX [102] survey, in a similar approach as in the classification results, which provides spectroscopic confirmation of LAEs. Out of the 45 matched sources, the confusion matrices for each perturbed dataset are shown in Figures 5.5a to 5.5g. The performance varied across the perturbed datasets, with true positive rates ranging from 21 to 26 and false negative rates from 13 to 18.

</page>

## PDF page 90 | thesis page 74

<page pdf="90" thesis_page="74">

74 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS (A) Dataset 1. (B) Dataset 2. (C) Dataset 3. (D) Dataset 4. (E) Dataset 5. (F) Dataset 6. (G) Dataset 7. FIGURE 5.5: Confusion matrices for each of the seven classification datasets, evaluated using 45 crossmatched sources from the HETDEX survey. These visualizations highlight the consistency and variation in classification outcomes across different negative (nLAE) sample configurations.

</page>

## PDF page 91 | thesis page 75

<page pdf="91" thesis_page="75">

5. D ISCUSSION 75 The correlation matrix of predictions across them (Figure 5.6) shows high correlation among the predictions from different datasets, with values ranging from 0.85 to 0.95. This underscores the insensitivity of the models to the perturbations applied. FIGURE 5.6: Correlation matrix of classification probabilities across the seven perturbed datasets. Each cell indicates the Pearson correlation coefficient between the predicted probabilities from different models, revealing strong consistency despite the changes in negative class composition.

</page>

## PDF page 92 | thesis page 76

<page pdf="92" thesis_page="76">

76 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS Table 5.8 compares key metrics among all datasets. Notably, precision remained high across all perturbed datasets, indicating that it is usually correct when the model predicts a source as LAE. However, recall had lower values with range from 53% to 66% while accuracy reaching a maximum of 62%, and F1-score ranging in 65% to 75%. These results show that despite changing the nLAE dataset each models achieve similar results. TABLE 5.8: Summary of classification performance metrics for the original dataset (Dataset 1) and each of the six perturbed datasets over the HETDEX crossmatched sources. The table reports true positives (TP), true negatives (TN), false positives (FP), and false negatives (FN), along with derived metrics: precision, recall, accuracy, and F1score (all in percentage). Despite variations in the nLAE class across datasets, the models maintain high precision and comparable F1-scores, though recall and overall accuracy remain limited due to false negative rates. Dataset TP TN FP FN Precision (%) Recall (%) Accuracy (%) F1-Score (%) 1 21 2 4 18 84.00 53.85 51.11 65.62 2 24 1 5 15 82.76 61.54 55.56 70.59 3 26 2 4 13 86.67 66.67 62.22 75.36 4 22 2 4 17 84.62 56.41 53.33 67.69 5 22 3 3 17 88.00 56.41 55.56 68.75 6 21 4 2 18 91.30 53.85 55.56 67.74 7 21 3 3 18 87.50 53.85 53.33 66.67 Mean – – – – 86.41 57.51 55.24 68.92 • Precision consistency: Across all perturbed datasets, precision remains high, with a maximum of 91.30%. This indicates that the model’s positive predictions are generally accurate, even when trained on different datasets with similar data. • Recall: All datasets had lower values for recall compared with precision, which displays the difficulty in classifying a source as nLAE. • Accuracy: The highest accuracy observed is 62.22% which is in general a low value, and that is caused by the bad nLAE predicitons metrics. • F1-Score: The F1-Score, balancing precision and recall, varies across the datasets, reaching a maximum of 75.36% and a minimum of 65.62%. The analysis of perturbation effects on model predictions reveals the significant impact of training data variability on the stability and reliability of LAE classification. The similarities observed across different datasets underscore the models’ low sensitivity to changes in the input data, more specifically the nLAE data.

</page>

## PDF page 93 | thesis page 77

<page pdf="93" thesis_page="77">

5. D ISCUSSION 77 Furthermore, the cross-match results with the HETDEX [102] survey provide a benchmark for evaluating the models’ real-world applicability. Although some perturbed datasets showed improvements in certain metrics, the overall variability suggests that, despite being precise, the CNN misses some LAEs, and is overall conservative, which could be improved with more LAE sources to train the architecture, or more information encoded as color from other filters, or feature values. 5.3 Interpretability analysis of CNN activations This section presents the interpretability analysis of the CNN used for classification. By leveraging saliency maps, this work aims to uncover the underlying mechanisms by which the CNN makes its predictions. Understanding these mechanisms is essential, as they may correspond to physical conditions that facilitate the escape of Lyman-α photons. Figure 5.7 shows the stacked saliency maps generated from the LAE test set for each dataset. Although the same LAE sources are used across all datasets, each model interprets them slightly differently. However, a common pattern emerges: most maps exhibit strong activation centered on the main source, along with some surrounding activation. This suggests that features related to the central galaxy and its spatial compactness are the primary focus of the model. Figure 5.8 shows the equivalent maps for nLAEs. Although the sources vary across datasets, a similar structure appears. These maps tend to show little or no central activation, with most saliency concentrated in the periphery. This suggests the model bases its classification of nLAEs more on surrounding features or background patterns rather than properties of a central object.

</page>

## PDF page 94 | thesis page 78

<page pdf="94" thesis_page="78">

78 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS (A) Dataset 1 (B) Dataset 2 (C) Dataset 3 (D) Dataset 4 (E) Dataset 5 (F) Dataset 6 (G) Dataset 7 FIGURE 5.7: Stacked saliency maps for LAE sources across all seven datasets. Most show central activation, highlighting the importance of the core region and compact morphology in the CNN’s decision process.

</page>

## PDF page 95 | thesis page 79

<page pdf="95" thesis_page="79">

5. D ISCUSSION 79 (A) Dataset 1 (B) Dataset 2 (C) Dataset 3 (D) Dataset 4 (E) Dataset 5 (F) Dataset 6 (G) Dataset 7 FIGURE 5.8: Stacked saliency maps for nLAE sources across all datasets. Activations are typically off-center, suggesting that classification is based on the presence or absence of peripheral or background features rather than a prominent central source.

</page>

## PDF page 96 | thesis page 80

<page pdf="96" thesis_page="80">

80 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS From these saliency map stacks, one can infer that the CNN primarily relies on spatial structure for its classification decisions. For nLAEs, the model appears to react to missing or diffuse information around the central area, while for LAEs, central compactness and brightness seem to be the key signals. To further explore the classification failures, we examine stacked saliency maps of the top five misclassified sources from each dataset. Figure 5.9 shows the stack of catastrophic nLAE errors that were incorrectly predicted as LAEs. These errors typically exhibit central activations, contrary to most nLAEs, suggesting that the CNN was ”tricked” by sources mimicking LAE-like central brightness.

</page>

## PDF page 97 | thesis page 81

<page pdf="97" thesis_page="81">

5. D ISCUSSION 81 (A) Dataset 1 (B) Dataset 2 (C) Dataset 3 (D) Dataset 4 (E) Dataset 5 (F) Dataset 6 (G) Dataset 7 FIGURE 5.9: Stacked saliency maps of the top catastrophic nLAE misclassifications across all datasets. Although the true label is nLAE, the CNN predicted LAE, likely due to the presence of central activation together with some peripheral activation resembling compact LAEs. Figure 5.10 presents the corresponding maps for LAEs misclassified as nLAEs. These typically show weak or no activation in the center and stronger signals in the surrounding area. This may reflect confusion caused by nearby sources, making the central LAE less distinct to the CNN.

</page>

## PDF page 98 | thesis page 82

<page pdf="98" thesis_page="82">

82 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS (A) Stack dataset 1 (B) Stack dataset 2 (C) Stack dataset 3 (D) Stack dataset 4 (E) Stack dataset 5 (F) Stack dataset 6 (G) Stack dataset 7 FIGURE 5.10: Stacked saliency maps of the top catastrophic LAE misclassifications across all datasets. Although the true label is LAE, the CNN predicted nLAE, often due to a lack of central activation, possibly caused by blending or confusion with nearby sources.

</page>
