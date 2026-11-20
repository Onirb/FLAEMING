# Chapter 6 — Conclusion and future directions

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="99" end="100" />
  <thesis_page_start>83</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>conclusion</tag><tag>future-work</tag><tag>limitations</tag><tag>classification</tag><tag>regression</tag></tags>

## PDF page 99 | thesis page 83

<page pdf="99" thesis_page="83">

Chapter 6 Conclusion and future directions This work developed and tested Deep Learning models to identify and extract physical properties of Lyman- α emitters, using only broadband photometric data. Through the application of CNNs to RGB images constructed from g, r, and i bands, it was possible to classify sources as LAEs or nLAEs, and predict features such as redshift, Lyman- α luminosity, and equivalent width. The classification model achieved an average accuracy of 75.84%, demonstrating the feasibility of detecting LAEs similar to those in the SC4K sample using limited photometric information. The regression models predicted redshift and Lyman- α luminosity (with robust scaling) and equivalent width (with log scaling) with competitive performance, achieving average MAE as low as 0.032. These results highlight the importance of preprocessing strategies and input representation in optimizing model outcomes. A comparison between multiple known CNN architectures and custom models showed that task-specific designs can outperform general-purpose deep networks when data is limited in spectral depth or resolution. Despite working with just three photometric bands, the CNNs effectively learned spatial patterns that distinguish LAEs from nLAEs. The perturbation analysis, conducted by training seven CNNs with identical architectures but varied nLAE datasets, revealed the robustness of the model predictions. A total of 24,640 sources were consistently classified as LAEs across all models, and performance metrics such as F1-score remained stable, with an average value of 75.51%. This confirms that the models are largely insensitive to small changes in the negative class sampling. Analysis of saliency maps revealed that the models focus strongly on the central region of LAEs, usually compact and bright, while nLAEs show more diffuse or peripheral activation. This spatial pattern is consistent with physical expectations and literature reports 83

</page>

## PDF page 100 | thesis page 84

<page pdf="100" thesis_page="84">

84 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS that LAEs tend to be more compact than typical nLAEs [103]. Catastrophic classification errors further support this conclusion: most occurred when an LAE had saliency maps resembling nLAEs (i.e., lacking central activation) or vice versa. These findings reinforce the conclusion that the CNNs are not merely ”black boxes” but instead learn physically interpretable features, such as spatial size and central brightness. Nevertheless, misclassifications suggest that some information necessary for perfect separation may be missing from the limited gri bands or lost during preprocessing. Although the saliency analysis was only applied to the classification models, extending this approach to the regression networks could yield additional insight into how the CNN estimates continuous physical parameters and where these predictions may fail. Future directions: To enhance the classification and regression capabilities, future efforts could focus on several aspects. First, integrating additional photometric bands or constructing composite features that preserve RGB format could enrich the input information. Second, improving background calibration (e.g., black-level subtraction) and exploring different image resolutions may help capture finer features. Third, applying and comparing multiple saliency methods, could further elucidate the model’s decisionmaking. Finally, the generalizability of these models to new surveys, such as Euclid [31] or MOON [104], should be tested. These CNNs may serve as a foundation for scalable candidate selection and first-guess characterization in large photometric datasets. In conclusion, this study demonstrates the potential of deep learning models to extract meaningful astrophysical information from minimal data. With careful model design and interpretation, CNNs can become powerful tools in the search and study of high-redshift galaxies in current and upcoming surveys.

</page>
