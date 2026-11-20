# Channel-standardization versus baseline SmoothGrad comparison v1

The frozen baseline and channel-standardization model use the same 664-image
test manifest and CNN. This analysis uses the historical true-class SmoothGrad
settings (`smooth_samples=20`, `smooth_noise=0.20`) and the exact train-only
mean/std saved by the prior controlled run. It compares diagnostic model
attention only; it changes no training, source image or historical artifact.
