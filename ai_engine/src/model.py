
import torch
import torch.nn as nn
from torchvision import models


class AgriScanModel(nn.Module):

    def __init__(self, num_classes):
        super().__init__()

        self.model_name = "MobileNetV3 Small"

        # Load pretrained MobileNetV3
        self.model = models.mobilenet_v3_small(
            weights=models.MobileNet_V3_Small_Weights.DEFAULT
        )

        # Replace final classification layer
        input_features = self.model.classifier[3].in_features

        self.model.classifier[3] = nn.Linear(
            input_features,
            num_classes
        )

    def forward(self, x):
        return self.model(x)


if __name__ == "__main__":

    model = AgriScanModel(num_classes=5)

    print("================================")
    print("       AGRISCAN AI MODEL")
    print("================================")
    print("Model created successfully!")
    print("Architecture:", model.model_name)
    print("PyTorch version:", torch.__version__)
    print("Number of output classes:", 5)
