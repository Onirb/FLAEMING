# Chapter 4 — Results

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="67" end="80" />
  <thesis_page_start>51</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>results</tag><tag>classification</tag><tag>regression</tag><tag>metrics</tag><tag>hetdex</tag></tags>

## PDF page 67 | thesis page 51

<page pdf="67" thesis_page="51">

Chapter 4 Results This section presents the results obtained from the classification task, along with a detailed analysis of the outcomes from the three approaches applied to the regression models. The performance of these methods is evaluated using their respective metrics, providing a comprehensive view of their effectiveness. Additionally, potential factors influencing these results are discussed, emphasizing the strengths and limitations observed throughout the experiments. 4.1 Classification results The performance comparison between models revealed minimal differences in accuracy, as shown in Figure 3.7. However, their computational requirements varied significantly. Ultimately, the best results were obtained using the custom CNN architecture developed specifically for this task, referred to as my CNN T uned, which achieved an accuracy of 75.9% on the test set, as illustrated in Figure 3.5. The model was then applied to the prediction dataset, which contains 191,826 sources. Using a threshold of 0.5, where 0 corresponds to LAE and 1 to nLAE, a total of 44,295 sources were classified as LAEs. These are candidate LAEs that exhibit similar features to those in the SC4K catalog [1]. Among the predicted LAEs, some sources had already been spectroscopically confirmed in prior studies, particularly in the HETDEX survey [102]. To assess the model’s behavior in such cases, a comparison was conducted using the 45 sources in common between our prediction dataset and HETDEX. The resulting confusion matrix is presented in Figure 4.1. 51

</page>

## PDF page 68 | thesis page 52

<page pdf="68" thesis_page="52">

52 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS In this evaluation, the CNN model ”correctly” identified 21 true LAEs and 2 true nLAEs. However, it also misclassified 18 LAEs as nLAEs (false negatives) and ”incorrectly” labeled 4 nLAEs as LAEs (false positives), resulting in an LAE classification precision of 84%. This indicates that while the model is relatively conservative and precise when assigning the LAE label, it may fail to capture some true emitters. It is also important to note that the HETDEX dataset has its own limitations, but this cross-comparison provides a valuable validation step. FIGURE 4.1: Confusion Matrix of the sources spectroscopically confirmed by HETDEX [102] Table 4.1 lists the top 15 most confidently predicted LAEs from the classification model. Each entry includes RA, Dec, the photometric redshift (zphot), i-band magnitude, and the predicted probability. Table 4.2 shows the top 15 predictions from the model that also have spectroscopic redshifts available from HETDEX. This comparison helps identify which predicted LAEs are reinforced by independent observations.

</page>

## PDF page 69 | thesis page 53

<page pdf="69" thesis_page="53">

4. R ESULTS 53 TABLE 4.1: Top 15 most confidently predicted LAEs by the classification model. The table includes each source’s coordinates (RA and Dec), the photometric redshift from COSMOS2020 ( zphot), the i-band magnitude, and the prediction probability (0: LAE, 1: nLAE). Complete table available at: [https://github.com/Onirb/Tese/blob/main/ Tables/tabela completa com probabilidades.csv]. RA Dec zphot i band mag prob 149.5775 1.6949 2.3068 25.8649 0.0112 150.5346 2.6408 2.6965 24.9943 0.0110 149.6809 1.9943 2.6065 26.2841 0.0100 150.7449 2.7667 2.1973 25.9406 0.0095 150.6682 1.7012 2.7230 26.1638 0.0090 150.3735 2.2066 2.7508 25.6328 0.0087 149.9902 1.9977 2.5024 25.6428 0.0082 150.7423 2.2091 2.0528 25.9492 0.0082 150.1451 2.6124 2.1346 25.6657 0.0063 149.5119 2.1461 2.5392 24.3433 0.0051 149.7642 2.5542 2.2889 24.9029 0.0035 150.7462 2.7659 2.4634 27.4887 0.0022 150.7421 2.7697 2.8810 26.2006 0.0016 149.8030 1.6994 2.2579 26.5433 0.0005 149.6052 2.5349 2.0841 25.9542 0.0003 TABLE 4.2: Top 15 predicted LAEs with spectroscopic matches from HETDEX. The table includes RA, Dec, COSMOS2020 photometric redshift ( zphot), HETDEX spectroscopic redshift ( zHETDEX), and model prediction probability(0: LAE, 1: nLAE).Complete table available at: https://github.com/Onirb/Tese/blob/main/ Tables/tabela HETDEX com probabilidades.csv. RA Dec zphot zHETDEX prob 150.2482 2.2772 2.7034 2.8796 0.0440 150.1269 2.3682 2.7841 2.6753 0.1210 150.1157 1.9195 3.2152 3.3174 0.1248 150.2782 2.2524 2.8423 2.6113 0.1254 150.2658 2.3661 2.3766 2.5523 0.1337 150.1989 2.2578 2.6410 2.6106 0.1412 150.1359 2.3131 2.4953 2.6007 0.1616 150.2562 2.3822 2.4029 2.3188 0.1668 150.2027 2.2003 2.5988 2.6330 0.1893 150.1205 2.1923 2.7757 2.6916 0.1926 150.1211 2.2354 2.3764 2.4348 0.1974 149.8765 1.9346 2.1508 2.3867 0.2458 150.2009 2.2258 2.8700 2.4815 0.2594 150.0683 2.2165 2.2655 3.2560 0.3257 150.2540 2.2338 2.0128 0.0000 0.3451 4.2 Regression results The regression approach involved multiple attempts to optimize the prediction of astrophysical parameters of LAEs. These attempts included joint regression with single CNN,

</page>

## PDF page 70 | thesis page 54

<page pdf="70" thesis_page="54">

54 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS independent models for each feature, and an integrated approach using redshift predictions as inputs to luminosity. 4.2.1 Independent CNN models for each target Independent CNNs were developed for each individual target: redshift, equivalent width (log10(EW0)), and Lyman-α luminosity. This modular approach led to good performance metrics across most outputs, as each model could specialize in learning the specific patterns relevant to its target. The Figures 4.2-4.7 illustrate the results for each of the three models. The redshift CNN achieved a test loss (MAE) of 0.263 and a Root Mean Squared Error (RMSE) of 0.352. By analyzing the training evolution shown in Figure 4.2, one might infer that extending the number of epochs could lead to further improvements. However, another interpretation is that the network architecture may lack sufficient complexity or information to enhance performance beyond this point. Despite these limitations, the model predictions remain close to the true redshift values, as illustrated in the histogram of Figure 4.3. FIGURE 4.2: Performance of the redshift CNN trained independently in the second attempt. The plot shows the training and validation MAE over epochs.

</page>

## PDF page 71 | thesis page 55

<page pdf="71" thesis_page="55">

4. R ESULTS 55 FIGURE 4.3: Histogram of the redshift predictions generated by the independent CNN model in the second and third attempts. For the log 10(EW0), the model achieved a test loss (MAE) of 0.266 and an RMSE of 0.315, indicating strong predictive performance for equivalent width. As shown in Figure 4.4, the training, validation, and test metrics are already closely aligned, suggesting that further improvements may only be possible by modifying the architecture or providing additional input features. Furthermore, Figure 4.5 demonstrates that the predicted values are well aligned with the true labels, reinforcing the model’s reliability. FIGURE 4.4: Performance of the log 10(EW0) model in the second attempt. The figure presents the MAE evolution during training and validation.

</page>

## PDF page 72 | thesis page 56

<page pdf="72" thesis_page="56">

56 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 4.5: Histogram of the predicted equivalent width values (log 10(EW0)) from the independent CNN in the second and third attempts. The Lyman-α luminosity model showed room for improvement, with a test loss (MAE) of 0.622 and an RMSE of 0.714. As shown in Figure 4.6, the model presents consistently lower training error compared to validation and test metrics, indicating signs of overfitting. This pattern appears early in training and persists throughout, suggesting that while the CNN is able to learn certain features, it fails to generalize effectively to unseen data. Consequently, this model yields the weakest performance among the three regressors. This is further reflected in the distribution shown in Figure 4.7, where the predicted values show larger deviations from the true luminosity values. FIGURE 4.6: Performance of the Lyman-alpha luminosity model in the second attempt. The training and validation MAE curves are shown.

</page>

## PDF page 73 | thesis page 57

<page pdf="73" thesis_page="57">

4. R ESULTS 57 FIGURE 4.7: Histogram of the predicted Lyman- α luminosity values ( LLyα) from the independent CNN in the second and third attempts. 4.2.2 Chained regression using redshift predictions as auxiliary input In this strategy, the CNN trained to predict Lyman-α luminosity received not only image and tabular data, but also the redshift predictions generated by the corresponding independent redshift model from the previous attempt. This chained or ensemble approach aimed to leverage the relatively strong redshift predictions to improve the more challenging task of Lyman-α luminosity estimation. The architecture used for this model remains the same as in the independent setup, ensuring consistency and isolating the effect of the added input feature. The inclusion of redshift as an auxiliary input led to a test loss (MAE) of 0.564 and an RMSE of 0.699, representing a moderate improvement over the independent Lyman-α model discussed in the previous section. As shown in Figure 4.8, the training error continues to decrease while the validation and test errors plateau, suggesting that overfitting remains a concern, likely due to excessive training epochs rather than model capacity. Additionally, Figure 4.9 shows that, although predictions are better aligned with the true luminosity values compared to the previous model, there is still noticeable deviation. This highlights that, despite improvement, Lyman-α luminosity remains the most difficult parameter to predict, and further enhancements may require architectural changes or the incorporation of more discriminative features.

</page>

## PDF page 74 | thesis page 58

<page pdf="74" thesis_page="58">

58 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 4.8: Performance of the Lyman- α luminosity CNN model trained using redshift predictions as auxiliary input. The plot shows training and validation MAE across epochs. FIGURE 4.9: Histogram of the predicted Lyman- α luminosities ( LLyα) produced using redshift predictions as auxiliary input to the regression model. 4.2.3 Joint multi-target regression with a single cnn The final approach involved a single CNN trained to simultaneously predict redshift, Lyman-α luminosity (LLyα), and logarithmic equivalent width (log10(EW0)), as illustrated in Figure 4.10. Despite the architectural complexity required to jointly model three different outputs, this strategy produced the best overall results among all experiments, particularly showing a significant improvement in the LLyα predictions. The mean MAE across all outputs was 0.032, although individual MAEs and RMSEs were not recovered during training due to technical limitations.

</page>

## PDF page 75 | thesis page 59

<page pdf="75" thesis_page="59">

4. R ESULTS 59 FIGURE 4.10: Performance of the CNN trained to jointly predict all target features (Lyman-α luminosity, equivalent width, and redshift) using both imaging and tabular inputs. The y-axis represents the MAE, and the x-axis shows the training progress over epochs. To better understand the model’s behavior, Figures 4.11–4.13 show the histograms of the predicted values for each output variable. The distributions suggest a better alignment between the predicted and true values across all three features, when compared to the previous independent and chained models. These visual results reinforce the conclusion that the joint multi-target regression architecture achieved the most balanced and robust performance. The third attempt represented the most successful approach, using the results of redshift and log 10(EW0) from the second attempt and incorporating predictions from the redshift model into the Lyman α luminosity model. This ensemble strategy allowed the CNN to leverage the redshift predictions as additional inputs, enhancing the accuracy of Lyman-α luminosity predictions.

</page>

## PDF page 76 | thesis page 60

<page pdf="76" thesis_page="60">

60 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 4.11: Histogram of the redshift predictions obtained from the joint multi-target CNN regression model. The distribution reflects the model’s output across the test or prediction set. FIGURE 4.12: Histogram of the predicted values of the logarithmic equivalent width ( log10EW0) from the joint multi-target CNN regression.

</page>

## PDF page 77 | thesis page 61

<page pdf="77" thesis_page="61">

4. R ESULTS 61 FIGURE 4.13: Histogram of the predicted scaled Lyman- α luminosities (LLyα) produced by the joint multi-target regression model.

</page>

## PDF page 78 | thesis page 62

<page pdf="78" thesis_page="62">

62 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 4.2.4 Summary and comparison of regression strategies Three regression strategies were explored to predict the redshift, equivalent width, and Lyman-α luminosity of LAEs using CNNs trained on image and tabular data. The independent models achieved strong results for redshift and equivalent width, but struggled with LLyα. The chained approach, which incorporated redshift predictions into the luminosity model, showed modest improvements, indicating that prior information is valuable. Finally, the joint multi-target CNN achieved the most robust and consistent performance across all outputs. While individual RMSE values could not be extracted for this last model, both training curves and histogram comparisons revealed more accurate and stable predictions, particularly for the Lyman-α luminosity. These results suggest that sharing learned representations across related astrophysical features may help overcome limitations observed in single-output models. To illustrate the outcome of the regression process, Table 4.3 presents a random selection of 15 entries from the prediction dataset, showing the model’s outputs alongside relevant catalog information. Each row corresponds to a galaxy from the COSMOS2020 catalog, including its right ascension (RA), declination (Dec), and original photometric redshift estimate (zphot). The predicted quantities, redshift, Lyman-α luminosity (log10(LLyα)), and equivalent width (log 10(EWLyα)), were generated using the final joint multi-target CNN regression model, which was trained to estimate all three properties simultaneously. A link to the full table will be available in the appendix.

</page>

## PDF page 79 | thesis page 63

<page pdf="79" thesis_page="63">

4. R ESULTS 63 TABLE 4.3: Random 15 predictions generated by the joint multi-target CNN regression model. The table includes each source’s coordinates (RA and Dec), the photometric redshift from COSMOS2020 ( zphot), and both the true and predicted values for redshift, Lyman-α luminosity, and equivalent width, complete Table available in [https: //github.com/Onirb/Tese/blob/main/Tables/Regression Predictions.csv]. RA Dec zphot ztrue zpred log10(LLyα) (true) log10(LLyα) (pred) log10(EW) (true) log10(EW) (pred) 150.1229 2.2246 2.4845 2.5100 2.5251 42.4935 42.4861 1.8261 1.8300 150.0564 2.6180 3.0475 3.4000 3.4086 42.8525 42.8541 3.0590 3.0689 149.7870 2.1277 2.7850 3.0100 3.0205 42.8055 42.8028 1.9295 1.9378 150.7280 1.9997 0.1497 3.4000 3.4127 42.7323 42.7260 1.7639 1.7727 149.9117 2.0689 0.1666 4.4800 4.4861 43.2836 43.2894 1.7750 1.7880 150.2751 1.6679 2.3983 2.5100 2.5236 42.5337 42.5264 2.3088 2.3145 150.1175 2.2315 2.9241 3.0100 3.0222 42.6930 42.6864 1.9436 1.9517 149.8691 1.7411 4.7405 4.8600 4.8775 42.8049 42.8028 1.5887 1.5971 150.2873 2.7654 2.7743 2.8100 2.8202 42.7626 42.7580 1.9960 2.0044 149.4906 1.8574 3.2314 3.4000 3.4096 42.9485 42.9523 1.8045 1.8128 150.5235 2.2009 2.9960 3.1700 3.1819 42.7859 42.7817 1.7984 1.8071 150.1118 2.0467 3.2046 3.4000 3.4120 42.8114 42.8088 1.7621 1.7712 149.7919 2.7342 4.7040 4.7700 4.7786 43.2523 43.2592 2.4005 2.4145 149.5655 1.6457 2.5112 2.8100 2.8181 42.8258 42.8243 2.3867 2.3946 149.8819 1.7261 0.8306 5.7000 5.7171 42.9270 42.9306 3.0019 3.0147

</page>

## PDF page 80 | thesis page 64

<page pdf="80" thesis_page="64">



</page>
