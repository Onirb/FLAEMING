   #  flaeming
The model was trained with images. (JPG), 
The images should be RGB composed by the filters gp, rp and ip from subaru.
gp as blue
rp as green
ip as red
SELECTION - first notebook, data selection, tables preprocessing, and preparing the data
RGBGeneration - second notebook, image construction, training validation, and testing division
CLASS- classification notebook, is the third notebook
REG -  Forth notebook, regression convolutional neural network


to Generate the files for the models is necessary to use the selection notebook and create the tables "sample.pkl" for the NonLAE sample (3316 sources) "SC4K_COSMOS2020.pkl for the LAE sample(3316) and "COSMOS2020.pkl" for the NonLAE general sources(191826 sources) after excluding the sample ones and apply the constraints. After generating these 3 one should go over RGBGeneration notebook to download the filters files from subaru, create the RGB files and divide them into train test and validation. CLASS and REG are the CNN, class for classifictaion, and REG for regression.

The NonLAE general was bigger than the limit size, but it is not necessary to train the cnns, only for the predictions, but still it can be generated using the SELECTION notebook.
