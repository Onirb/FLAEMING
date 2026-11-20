# Chapter 3 — Methods

<source>
  <source_file>Cópia de thesisBC2025_comments_RCP.pdf</source_file>
  <source_type>master-thesis-pdf</source_type>
  <pdf_pages start="39" end="66" />
  <thesis_page_start>23</thesis_page_start>
  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>
</source>
<tags><tag>methods</tag><tag>deep-learning</tag><tag>cnn</tag><tag>classification</tag><tag>regression</tag><tag>fine-tuning</tag><tag>metrics</tag><tag>saliency</tag><tag>perturbation</tag><tag>interpretability</tag></tags>

## PDF page 39 | thesis page 23

<page pdf="39" thesis_page="23">

Chapter 3 Methods This chapter presents the methodological framework that supports the analysis carried out in this work. The chapter is divided into two main sections. The first, Section 3.1, introduces the core principles of deep learning relevant to this study, including the architecture of CNNs, the activation functions employed, and the evaluation metrics used for both classification and regression tasks. This theoretical foundation is essential to understanding the motivations behind the choices made during model design and training. The second part, Section 3.2, outlines the complete experimental methodology, from the initial classification setup to the regression models developed for predicting key astrophysical properties. Different training strategies, such as fine-tuning, model comparison, and the use of explainability tools like saliency maps, are discussed in detail. Moreover, alternative regression approaches are presented, including single-model multitarget prediction, independent models per target, and a chained regression pipeline using redshift as auxiliary input. Together, these sections provide a comprehensive view of the techniques and reasoning that guided the implementation and evaluation of the models used in this research. The methodological choices were shaped by the specific challenges of working with astronomical image data, such as the need for interpretability, generalization across redshift ranges, and accurate estimation of galaxy properties from limited pixel information. 3.1 Deep learning Machine Learning (ML) is a subset of Artificial Intelligence (AI) that focuses on developing algorithms that enable computers to learn from and make predictions based on 23

</page>

## PDF page 40 | thesis page 24

<page pdf="40" thesis_page="24">

24 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS data [86]. Unlike traditional programming, where explicit instructions are coded, machine learning models are trained on data to recognize patterns and make decisions with minimal human intervention. This approach allows for automating complex tasks and extracting meaningful insights from large datasets. AI is the broader field that encompasses Machine Learning. AI aims to create systems capable of performing tasks that typically require human intelligence, such as understanding natural language, recognizing images, and making decisions [87]. AI includes various subfields, including natural language processing, robotics, computer vision, and more. Machine Learning represents a significant advancement within AI, providing powerful tools for data analysis and prediction. A particularly influential subset of Machine Learning is Deep Learning (DL), which uses neural networks with many layers, known as deep neural networks, to model complex patterns in data [88]. One of the most effective types of DL models for image and spatial data is the CNN. They work by applying convolutional filters to input data, capturing spatial hierarchies and features at different levels of abstraction [89]. They consist of multiple layers, including convolutional layers, pooling layers, and fully connected layers, each playing a crucial role in feature extraction and pattern recognition. The relationship between these fields is illustrated in Figure 3.1, which shows how AI encompasses ML, and within ML, DL forms a specialized subset that focuses on deep neural networks. FIGURE 3.1: Hierarchical relationship between Artificial Intelligence (AI), Machine Learning (ML), and Deep Learning (DL). AI encompasses ML, which focuses on developing algorithms that enable computers to learn from data. Within ML, DL uses deep neural networks to model complex patterns.

</page>

## PDF page 41 | thesis page 25

<page pdf="41" thesis_page="25">

3. M ETHODS 25 3.1.1 Architecture CNNs are a class of deep learning models designed to process data with grid-like topology, such as images [90]. They are composed of multiple layers, each serving a specific purpose and contributing to the overall ability of the network to learn and make predictions. The primary layers in a CNN include convolutional layers, activation functions, pooling layers, and fully connected layers, each playing a distinct role in the feature extraction and classification process. Convolutional Layers are the foundational components of CNNs. These layers apply convolutional filters to the input image to detect local features such as edges, textures, and patterns. The convolution operation involves sliding a filter (or kernel) over the input data and computing dot products between the filter and local regions of the input [90]. This process generates feature maps, which highlight the presence of specific features within the image. By stacking multiple convolutional layers, the network can detect increasingly complex and abstract features. Following the convolutional layers, activation functions are applied to introduce nonlinearity into the model. One of the most commonly used activation functions is the Rectified Linear Unit (ReLU). The ReLU function activates a node only if the input is above a certain threshold, effectively allowing the model to capture and learn more complex patterns in the data. Without these non-linear activation functions, the network would be limited to learning only linear relationships. Pooling layers are used to downsample the feature maps, reducing their dimensionality and computational load while preserving important features. Pooling helps to make the model more robust to variations in the position of the features within the input image. Common pooling methods include max pooling, which selects the maximum value from a pooling window, and average pooling, which calculates the average value. These operations reduce the spatial dimensions of the feature maps, thus condensing the information and mitigating overfitting. Towards the end of the CNN architecture, fully connected layers are employed. These layers function similarly to those in traditional neural networks and serve to combine the features extracted by the convolutional and pooling layers. The output of the final pooling or convolution layer is flattened and fed into one or more fully connected layers, which integrate the features and produce the final output predictions. These layers are crucial for the final decision-making process of the network.

</page>

## PDF page 42 | thesis page 26

<page pdf="42" thesis_page="26">

26 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS Each layer in a CNN has parameters, such as weights and biases, which are learned during the training process. Training a CNN involves adjusting these parameters to minimize the difference between the predicted output and the true labels using a loss function. This optimization is typically achieved through a process called backpropagation [91, 92], where the network propagates the error gradient backward from the output layer to the input layer, updating the parameters to reduce the overall error. Overall, the architecture of CNNs allows for efficient and effective feature extraction, making them particularly well-suited for tasks involving image recognition and other forms of spatial data analysis. By stacking multiple layers, each with a specific function, CNNs can learn and model complex patterns in the data, leading to highly accurate predictions. 3.1.2 Activation functions in neural networks Activation functions are crucial components of neural network architecture, allowing the model to learn and represent complex patterns in data through the introduction of nonlinearity. This subsection provides an overview of four widely used activation functions applied at various stages in this project: ReLU, sigmoid, softmax, and linear. Each function’s definition, mechanism, and application within the layers of a CNN are detailed. 3.1.2.1 ReLU (rectified linear unit) The ReLU activation function is defined as: ReLU(x) = max(0, x). (3.1) Popularized by Nair and Hinton [93], ReLU is favored in CNNs for its simplicity and efficiency. It addresses the vanishing gradient problem, allowing models to converge more quickly and achieve better performance in deep networks. By activating neurons only when the input is positive, ReLU introduces sparsity in the network, enhancing computational efficiency. Typically applied after convolutional layers, ReLU helps the model capture more intricate features by introducing non-linearity, promoting faster training speeds, and mitigating gradient-related issues.

</page>

## PDF page 43 | thesis page 27

<page pdf="43" thesis_page="27">

3. M ETHODS 27 3.1.2.2 Sigmoid The sigmoid activation function is given by: σ(x) = 1 1 + e−x . (3.2) Historically significant, the sigmoid function was widely used in early neural networks [94]. It compresses input values to a range between 0 and 1, making it suitable for binary classification tasks. However, sigmoid functions can suffer from vanishing gradients, which can hinder learning in deeper networks. Often employed in the output layer of binary classifiers, the sigmoid function converts the network’s output into a probability score, indicating class membership and facilitating the interpretation of binary classification predictions. 3.1.2.3 Softmax The softmax activation function is defined as: softmax(xi) = exi ∑j exj . (3.3) Widely used for multi-class classification problems [95], softmax transforms logits (raw prediction scores) into a probability distribution over multiple classes, ensuring that the sum of all probabilities equals one. Applied in the output layer of neural networks designed for multi-class classification, softmax allows the model to produce a probability distribution across different classes. This is crucial for tasks where each instance must be assigned to a single class among many, aiding in decision-making by providing interpretable probability scores. 3.1.2.4 Linear The linear activation function is simply defined as: f (x) = x. (3.4) Used in scenarios where the network’s output should be a continuous value without nonlinear transformation, the linear function, while not an activation function in the traditional sense, is essential for specific prediction types. Commonly utilized in the output layer of regression models, the linear activation function enables the model to produce

</page>

## PDF page 44 | thesis page 28

<page pdf="44" thesis_page="28">

28 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS a wide range of output values, making it suitable for tasks that require continuous and unbounded predictions. Each layer in a CNN, including those utilizing these activation functions, has parameters (weights and biases) that are learned during the training process. Training involves adjusting these parameters to minimize the difference between the predicted output and the true labels using a loss function, often through a process called backpropagation. These activation functions collectively enable CNNs to learn from complex datasets and perform a wide range of tasks, from binary and multi-class classification to continuous value predictions. 3.1.3 Metrics Evaluating the performance of Machine Learning models requires the use of appropriate metrics that offer insights into the models’ effectiveness. This section outlines several commonly used evaluation metrics applied at various stages in our project: accuracy, precision, recall, F1-Score, mean absolute error (MAE), root mean square error (RMSE), and mean squared error (MSE). Each metric is defined and discussed in terms of its strengths, weaknesses, and typical applications. Accuracy is the most straightforward metric and is defined as the ratio of correctly predicted instances to the total number of instances: Accuracy = True Positives + True Negatives Total Instances . (3.5) Accuracy provides a general measure of how often a classifier is correct. Its simplicity makes it popular for balanced datasets, where each class has roughly the same number of instances. However, accuracy can be misleading in imbalanced datasets. For instance, if one class is much more prevalent, a model that always predicts the majority class will achieve high accuracy despite failing to identify the minority class effectively. Precision, or positive predictive value, is defined as the ratio of true positive predictions to the sum of true positive and false positive predictions: Precision = True Positives True Positives + False Positives. (3.6) Precision measures the accuracy of positive predictions made by the model. It is particularly useful when the cost of false positives is high, such as in spam detection where

</page>

## PDF page 45 | thesis page 29

<page pdf="45" thesis_page="29">

3. M ETHODS 29 incorrectly labeling legitimate emails as spam is undesirable. While precision focuses on the reliability of positive predictions, it does not account for false negatives, which can be problematic in scenarios where missing a positive instance is critical. Recall, also known as sensitivity or the true positive rate, is defined as the ratio of true positive predictions to the sum of true positives and false negatives: Recall = True Positives True Positives + False Negatives. (3.7) Recall measures the model’s ability to identify all relevant instances within the dataset. It is crucial in scenarios where identifying all positive instances is essential, such as in medical screenings or fraud detection. High recall often results in a decrease in precision, as the model may generate more false positives to capture all true positives. F1-Score is the harmonic mean of precision and recall, providing a single metric that balances both: F1-Score = 2 · Precision · Recall Precision + Recall. (3.8) The F1-Score is particularly useful in cases of imbalanced class distribution where both precision and recall are important. It combines the strengths of both metrics into a single value, making it valuable when a balance between false positives and false negatives is desired. However, the F1-Score does not differentiate between the relative importance of precision and recall, which may be critical in some applications. For the classification tasks discussed in this thesis, accuracy was primarily used to evaluate the results, given the balanced nature of the dataset. However, other metrics were also computed, and the F1 Score was considered in specific cases. Mean Absolute Error (MAE) is defined as the average of the absolute differences between predicted and actual values: MAE = 1 n n ∑ i=1 |xi − yi|, (3.9) where xi represents the predicted value and yi denotes the actual value for the i-th instance, and n is the total number of instances. MAE is easy to interpret, reflecting the average magnitude of errors in the units of the original data. It treats all errors equally, which may not be ideal when larger errors should be penalized more [96]. Unlike squared error metrics, MAE is less sensitive to outliers.

</page>

## PDF page 46 | thesis page 30

<page pdf="46" thesis_page="30">

30 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS Root Mean Square Error (RMSE) is the square root of the average of the squared differences between predicted and actual values: RMSE = s 1 n n ∑ i=1 (xi − yi)2. (3.10) RMSE provides a measure of the average magnitude of error, heavily penalizing larger deviations. Its sensitivity to large errors makes it suitable for scenarios where large deviations are particularly undesirable. RMSE also shares the same units as the original data, facilitating interpretation [97]. However, its sensitivity to outliers can be a disadvantage when dealing with noisy datasets. Mean Squared Error (MSE) is defined as the average of the squared differences between predicted and actual values: MSE = 1 n n ∑ i=1 (xi − yi)2. (3.11) MSE measures the variance of prediction errors and penalizes larger errors more than smaller ones [98]. It is useful when large errors are particularly detrimental and is also mathematically convenient for optimization due to its differentiability. Like RMSE, MSE is sensitive to outliers and its squared units can make interpretation less intuitive compared to MAE. 3.2 Methodology overview With the steps made in Section-2, the data is ready for classification and regression tasks, Figure 3.2 is a flow chart to clarify the structure of the data until this step.

</page>

## PDF page 47 | thesis page 31

<page pdf="47" thesis_page="31">

3. M ETHODS 31 FIGURE 3.2: Flowchart describing the complete pipeline used in this work. Starting from the SC4K survey and COSMOS2020 catalogs, cross-matching and constraint filtering are applied to define the LAE and nLAE datasets. The nLAE dataset is sampled to match the size, redshift, and magnitude distribution of the LAEs, and this sampling is repeated six times to generate perturbed nLAE datasets for robustness analysis. Sources are then cut from Subaru FITS mosaics in the g, r, and i bands with a size of 32 ×32 pixels. These cutouts are used to generate RGB images in Python, which serve as input for classification and regression models. A separate prediction dataset is built from the remaining COSMOS2020 data, after excluding all LAE and sampled nLAE entries. 3.2.1 Classification The first step in developing the CNN architecture involved importing the necessary data and libraries using Python. This subsection outlines the architecture, training process, and evaluation criteria used for the CNN model and the comparison with other models. 3.2.1.1 Model architecture The CNN architecture created before tuning is depicted in Figure 3.3, while 3.4 displays the tuned.

</page>

## PDF page 48 | thesis page 32

<page pdf="48" thesis_page="32">

32 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 3.3: Initial architecture of the CNN model before hyperparameter tuning. The network consists of two convolutional layers with ReLU activation and max-pooling, followed by a flattening layer and a single fully connected layer with dropout. The final output layer uses softmax activation for binary classification. This configuration was manually defined prior to automated optimization. The CNN model was designed with an input shape of (32, 32, 3), suitable for processing RGB images constructed from Subaru/HSC broadband filters (g+, r+, i+). The architecture includes the following components: 1. Convolutional Layers: Two convolutional layers were used, both with a kernel size of (5, 5). The first layer includes 32 filters, and the second uses 64 filters. The ReLU activation function was chosen for its computational efficiency and ability to introduce non-linearity while mitigating vanishing gradients. The (5, 5) kernel size was selected as a compromise between capturing local spatial features (e.g., compact structures, gradients in brightness) and computational cost. Larger kernels (e.g., 7×7) risk oversmoothing faint features, while smaller kernels (e.g., 3×3) may fail to capture enough structure in low-resolution astrophysical images. The number of filters increases with depth to allow the model to extract a richer hierarchy of features. All convolutional layers include L2 regularization to reduce overfitting. 2. Pooling Layers: Max pooling layers with a pool size of (2, 2) follow each convolutional layer to reduce the spatial dimensions of the feature maps. The (2, 2) pooling size is widely adopted in astrophysical applications, as it balances dimensionality reduction with the preservation of morphological information. This is particularly relevant when working with small input sizes like 32×32 pixels. 3. Flatten Layer: A flatten layer converts the 2D feature maps into a 1D vector, preparing the data for input into the fully connected layers. 4. Dropout Layers : A dropout layer with a rate of 0.2 is applied after flattening. Dropout is a common regularization method that randomly disables a fraction of neurons during training, preventing co-adaptation and reducing overfitting. A rate of 0.2

</page>

## PDF page 49 | thesis page 33

<page pdf="49" thesis_page="33">

3. M ETHODS 33 is widely used in CNNs for image classification and regression tasks, offering a balance between regularization and training stability. 5. Fully Connected Layers : A single fully connected (dense) layer with 128 units is used after the dropout layer. The number of units was chosen empirically to balance representational capacity and computational cost. Higher dimensional dense layers can easily overfit small image datasets, while fewer units may lack the capacity to model the necessary non-linear relationships. The ReLU activation function is again used here for its simplicity and effectiveness in deep learning models. 6. Output Layer: The output layer includes 2 units with a softmax activation function, appropriate for binary classification tasks. In this case, the goal is to distinguish between two galaxy classes (e.g., LAEs and nLAEs), so the softmax outputs the class probabilities. FIGURE 3.4: Final architecture of the CNN model after hyperparameter tuning. The network includes three convolutional blocks with ReLU activations and max-pooling layers, followed by fully connected layers with dropout for regularization. The final dense layer uses a softmax activation for binary classification. The final architecture resulting from the hyperparameter optimization process consists of a deep convolutional neural network designed to classify RGB galaxy images. The input shape is fixed at (32, 32, 3), corresponding to the RGB composites created from Subaru/HSC filters. The architecture includes the following layers: • Convolutional Layers: – First layer: 64 filters, kernel size (5 × 5), ReLU activation – Second layer: 64 filters, kernel size (3 × 3), ReLU activation – Third layer: 128 filters, kernel size (5 × 5), ReLU activation • Pooling Layers: A MaxPooling2D layer with pool size (2 × 2) is applied after each convolutional layer, reducing spatial resolution while preserving salient features. • Flatten Layer: The output of the final convolutional block is flattened into a onedimensional vector to be used by the dense layers.

</page>

## PDF page 50 | thesis page 34

<page pdf="50" thesis_page="34">

34 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS • Fully Connected Layers: – Dense layer with 256 units and ReLU activation, followed by a Dropout layer with a rate of 0.4 – Dense layer with 128 units and ReLU activation, followed by a Dropout layer with a rate of 0.2 – Dense layer with ReLU activation (unit count as optimized) – Final output layer with 2 units and softmax activation for binary classification This architecture was automatically selected during the hyperparameter tuning phase using Keras Tuner [99], and reflects the best-performing configuration discovered for the LAE classification task.

</page>

## PDF page 51 | thesis page 35

<page pdf="51" thesis_page="35">

3. M ETHODS 35 3.2.1.2 Fine-tune The model, named my CNN, was compiled and trained using the Keras package [100]. The training process involved multiple epochs, with the test set used for evaluation. For the evaluation, accuracy was the primary metric due to the balanced nature of the dataset. However, precision, recall, and the F1-score were also tracked to monitor for any unexpected behavior. Inside keras it is possible to use a tuner, we choose to use RandomSearch, with objective validation accuracy, with parameters the number of convolutional layers, kernel size, filters, the value of the regularization L2, number of dense layers, dropouts, as well as its value and learning rate, after we compare both my CNN and get the results for accuracy as in Figure 3.5 and f1 score as in Figure 3.6 FIGURE 3.5: Accuracy comparison between the CNN with and without tune

</page>

## PDF page 52 | thesis page 36

<page pdf="52" thesis_page="36">

36 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 3.6: F1 score comparison between the CNN with and without tune 3.2.1.3 Model comparison To ensure robustness, my CNN was compared against several well-known CNN architectures: VGG19, Xception, Resnet50, densenet121, and ViT 32b. Figure 3.7 presents the evaluation results, showing that my CNN and ViT 32b achieved the highest performance metrics. FIGURE 3.7: Comparison of classification accuracy (left) and F1-score (right) for different CNN architectures. ViT 32b achieved the highest accuracy, followed closely bymy CNN, DenseNet121, and Xception. For the F1-score, ViT 32b again showed the best performance, with my CNN among the top-performing models. Figure 3.8 illustrates the architectural complexity in terms of model size. These comparisons supported the choice of my CNN T uned for the final predictions. Although

</page>

## PDF page 53 | thesis page 37

<page pdf="53" thesis_page="37">

3. M ETHODS 37 FIGURE 3.8: Total number of trainable parameters per architecture. ResNet50 has the highest number of parameters among the CNNs tested, while my CNN has the lowest, indicating a more lightweight and computationally efficient model. several models performed similarly in terms of accuracy and F1-score, the final decision prioritized computational efficiency, making the lightweight architecture ofmy CNN particularly suitable given the available computing resources.

</page>

## PDF page 54 | thesis page 38

<page pdf="54" thesis_page="38">

38 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 3.2.1.4 Perturbation analysis and saliency maps Following model selection, a perturbation analysis was performed usingmy CNN T uned to assess the robustness of the classification performance. This analysis involved generating six additional nLAE samples, in addition to the base nLAE sample, resulting in a total of seven nLAE datasets. Due to the limited number of LAE sources, each of these nLAE datasets was combined with the same LAE dataset, and the CNN was trained separately for each combination. The resulting performances were compared to evaluate the influence of the different negative samples on the model’s behavior and to confirm the consistency of the predictions. To further investigate the decision process of the CNN, saliency maps were generated using the SmoothGrad method [101]. Saliency maps are visualizations that highlight the regions of the input images that most strongly influence the model’s predictions, offering insight into what parts of the image the network attends to during classification. Figure 3.9 shows two examples of saliency maps. In each case, the first row (A) corresponds to a source labeled and predicted as nLAE, and the second row (B) corresponds to a source labeled and predicted as LAE. For both examples, the three columns represent: (1) the original RGB image, (2) the image overlaid with saliency, and (3) the isolated saliency map.

</page>

## PDF page 55 | thesis page 39

<page pdf="55" thesis_page="39">

3. M ETHODS 39 (A) Example of a source labeled and predicted as nLAE. From left to right: original RGB image, RGB image with saliency overlay, and isolated saliency map. (B) Example of a source labeled and predicted as LAE. From left to right: original RGB image, RGB image with saliency overlay, and isolated saliency map. FIGURE 3.9: Saliency maps generated using the SmoothGrad method. Each row corresponds to a different class (A: nLAE, B: LAE), showing how the model identifies classrelevant regions in the images. 3.2.2 Regression In this study, the regression approach involves several key steps to prepare and use the data effectively for predicting the astrophysical parameters of LAEs. The process begins with the preparation and labeling of the dataset, followed by loading the data using Keras and Python. 3.2.2.1 Independent cnn models for each target In this approach, the strategy was to create separate CNNs for each feature. It is illustrated in Figure ??. Each CNN was tailored to predict a specific feature independently: • Independent LLyα model (Figure 2.7a): This model focused solely on predicting LLyα, leveraging a specialized architecture. • Independent redshift model (Figure 2.7b): A distinct model was designed to predict the redshift, with an architecture optimized for this task.

</page>

## PDF page 56 | thesis page 40

<page pdf="56" thesis_page="40">

40 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS • Independent log10(EW0) model (Figure 2.7c): Another separate model was constructed to predict the LogEW, ensuring that the unique characteristics of this feature were addressed. This approach yielded good results for redshift and log 10(EW0), as each CNN could focus on the specific features relevant to its prediction task. However, there was still room for improvement, particularly in the prediction of Lyman-α luminosity. In Section-4.2, the results are presented. The Tables 3.1, 3.2, and 3.3 provide detailed breakdowns of the individual models’ architectures used in the second attempt. Each table includes the type of each layer, the input and output shapes, and the number of parameters for each layer. TABLE 3.1: Describes the structure of the best model for predicting LogEW0, highlighting its layers and the parameter counts, totalizing 191,009 parameters. Layer (type) Output Shape Param # conv2d input (InputLayer) (None, 32, 32, 3) 0 conv2d (Conv2D) (None, 30, 30, 32) 896 max pooling2d (MaxPooling2D) (None, 15, 15, 32) 0 conv2d 1 (Conv2D) (None, 13, 13, 32) 9,248 max pooling2d 1 (MaxPooling2D) (None, 6, 6, 32) 0 flatten (Flatten) (None, 1152) 0 dense (Dense) (None, 128) 147,584 dropout (Dropout) (None, 128) 0 dense 1 (Dense) (None, 256) 33,024 dropout 1 (Dropout) (None, 256) 0 dense 2 (Dense) (None, 1) 257 Total 191,009 These tables illustrate the tailored architectures for each specific feature, allowing for focused learning and improved prediction accuracy compared to the joint model approach. Each model’s parameter count reflects its complexity and capacity to capture the unique characteristics of the feature it was designed to predict.

</page>

## PDF page 57 | thesis page 41

<page pdf="57" thesis_page="41">

3. M ETHODS 41 TABLE 3.2: Summarizes the Lyman- α luminosity model, showing a total of 95,299 parameters. Layer (type) Output Shape Param # conv2d (Conv2D) (None, 28, 28, 32) 2,432 max pooling2d (MaxPooling2D) (None, 14, 14, 32) 0 conv2d 1 (Conv2D) (None, 12, 12, 32) 9,248 max pooling2d 1 (MaxPooling2D) (None, 6, 6, 32) 0 conv2d 2 (Conv2D) (None, 2, 2, 32) 25,632 max pooling2d 2 (MaxPooling2D) (None, 1, 1, 32) 0 flatten (Flatten) (None, 32) 0 dense (Dense) (None, 256) 8,448 dropout (Dropout) (None, 256) 0 dense 1 (Dense) (None, 128) 32,896 dropout 1 (Dropout) (None, 128) 0 dense 2 (Dense) (None, 128) 16,512 dropout 2 (Dropout) (None, 128) 0 dense 3 (Dense) (None, 1) 129 Total 95,299 TABLE 3.3: Outlines the redshift model, with a total of 95,297 parameters. Layer (type) Output Shape Param # conv2d (Conv2D) (None, 28, 28, 32) 2,432 max pooling2d (MaxPooling2D) (None, 14, 14, 32) 0 conv2d 1 (Conv2D) (None, 12, 12, 32) 9,248 max pooling2d 1 (MaxPooling2D) (None, 6, 6, 32) 0 conv2d 2 (Conv2D) (None, 2, 2, 32) 25,632 max pooling2d 2 (MaxPooling2D) (None, 1, 1, 32) 0 flatten (Flatten) (None, 32) 0 dense (Dense) (None, 256) 8,448 dropout (Dropout) (None, 256) 0 dense 1 (Dense) (None, 128) 32,896 dropout 1 (Dropout) (None, 128) 0 dense 2 (Dense) (None, 128) 16,512 dropout 2 (Dropout) (None, 128) 0 dense 3 (Dense) (None, 1) 129 Total 95,297

</page>

## PDF page 58 | thesis page 42

<page pdf="58" thesis_page="42">

42 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS (A) Independent Redshift model (B) Independent log10(EW0) model FIGURE 3.10: Architectures of the CNN models independently trained for redshift and log10(EW0) regression.

</page>

## PDF page 59 | thesis page 43

<page pdf="59" thesis_page="43">

3. M ETHODS 43 FIGURE 3.11: Architecture of the CNN model independently trained for Lyman-alpha luminosity (LLyα) regression.

</page>

## PDF page 60 | thesis page 44

<page pdf="60" thesis_page="44">

44 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS 3.2.2.2 Chained regression using redshift predictions as auxiliary input This involved a more refined approach, integrating predictions from the redsfhit individual model into subsequent models. This approach is depicted in Figure 3.12. The process involved several key steps: 1. Redshift prediction: First, trained a model to predict the redshift independently. 2. Chained prediction for Lyman- α luminosity: The predictions from the redshift model were then used as additional input features for a second CNN designed to predict the Lyman-α luminosity. This integration occurred after the convolutional layers but before the fully connected layers; the input of redshift is not given initially to the model, only after it passes through the convolutional layers. 3. log 10(EW0) prediction: The structure from the independent models was retained for predicting log10(EW0), ensuring consistency and leveraging the previously identified strengths. This approach used the best results of the independent approach and joined together with a new one for the Lyman-α luminosity, with the incorporation of the redshift predictions as input to the Lyman prediction model. The Table 3.4 provides a detailed breakdown of the model architecture used for predicting Lyman-α luminosity. The structure leverages the predictions from the redshift model, concatenating the output with the image features to improve prediction accuracy. The total number of parameters in this model is 441,377. For the log 10(EW0) and redshift predictions, we used the same models described in the independent CNN models, detailed in Tables 3.1 and 3.3, respectively.

</page>

## PDF page 61 | thesis page 45

<page pdf="61" thesis_page="45">

3. M ETHODS 45 TABLE 3.4: Structure of the Model Lyman Ensemble Layer (type) Output Shape Param # image input (InputLayer) (None, 32, 32, 3) 0 conv2d 12 (Conv2D) (None, 30, 30, 32) 896 max pooling2d 10 (MaxPooling2D) (None, 15, 15, 32) 0 conv2d 13 (Conv2D) (None, 13, 13, 32) 9248 max pooling2d 11 (MaxPooling2D) (None, 6, 6, 32) 0 conv2d 14 (Conv2D) (None, 4, 4, 128) 36992 max pooling2d 12 (MaxPooling2D) (None, 2, 2, 128) 0 flatten 5 (Flatten) (None, 512) 0 dropout 14 (Dropout) (None, 512) 0 redshift input (InputLayer) (None, 1) 0 concatenate (Concatenate) (None, 513) 0 dense 21 (Dense) (None, 512) 262656 dropout 15 (Dropout) (None, 512) 0 dense 22 (Dense) (None, 256) 131328 dense 23 (Dense) (None, 1) 257 Total 441,377

</page>

## PDF page 62 | thesis page 46

<page pdf="62" thesis_page="46">

46 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 3.12: Chained regression utilizing the redshift as input to help predicting LLyα.

</page>

## PDF page 63 | thesis page 47

<page pdf="63" thesis_page="47">

3. M ETHODS 47 3.2.2.3 Joint multi-target regression with a single cnn The best results were found when it was aimed to predict the redshift, Lyman- α luminosity, and equivalent width (log10(EW0)) simultaneously using a single CNN. The architecture for this approach is shown in Figure 3.13. In this model, the three features were input together, and the network was trained to predict them concurrently. However, this approach faced significant challenges for the implementation. The input of the features values occurred after the convolutional layers. TABLE 3.5: Structure of the Model Together First Attempt Layer (type) Output Shape Param # input layer 3 (InputLayer) (None, 32, 32, 3) 0 conv2d 7 (Conv2D) (None, 28, 28, 32) 896 max pooling2d 6 (MaxPooling2D) (None, 14, 14, 32) 0 conv2d 8 (Conv2D) (None, 10, 10, 64) 18496 max pooling2d 7 (MaxPooling2D) (None, 5, 5, 64) 0 flatten 3 (Flatten) (None, 1600) 0 dense 12 (Dense) (None, 128) 204928 dropout 8 (Dropout) (None, 128) 0 dense 13 (Dense) (None, 128) 16512 dropout 9 (Dropout) (None, 128) 0 dense 14 (Dense) (None, 256) 33024 dropout 10 (Dropout) (None, 256) 0 dense 15 (Dense) (None, 256) 65792 EWlog (Dense) (None, 1) 257 LyAlpha (Dense) (None, 1) 257 dense 16 (Dense) (None, 256) 65792 redshift (Dense) (None, 1) 257 Total 387,211 The table 3.5 provides a detailed breakdown of the model’s architecture, including the type of each layer, the output shape, and the number of parameters for each layer. The total number of parameters in this model is 387,211. This significant number of parameters reflects the complexity of the model and highlights the challenges faced in training a model to predict three different astrophysical features simultaneously.

</page>

## PDF page 64 | thesis page 48

<page pdf="64" thesis_page="48">

48 UNVEILING THE PHYSICAL CONDITIONS FOR LYMAN -α PHOTONS ESCAPE USING NEURAL NETWORK ACTIVATIONS FIGURE 3.13: Structure of the CNN used in the joint multi-target regression with a single cnn.

</page>

## PDF page 65 | thesis page 49

<page pdf="65" thesis_page="49">

3. M ETHODS 49 3.2.2.4 Performance evaluation To evaluate the performance of the regression models, we focused on the MAE and MSE. These metrics provided a comprehensive assessment of the models’ accuracy and robustness, guiding our iterative improvements and validating the effectiveness of our final approach.

</page>

## PDF page 66 | thesis page 50

<page pdf="66" thesis_page="50">



</page>
