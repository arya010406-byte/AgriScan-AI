
import requests

url = "http://127.0.0.1:8000/api/diagnosis/predict/"

image_path = r"C:\Users\arya patel\Documents\AgriScan-AI\datasets\splits\test\wheat\mildew\Mildew68.png"
data = {
    "crop": "wheat"
}

with open(image_path, "rb") as image:
    files = {
        "image": image
    }

    response = requests.post(
        url,
        data=data,
        files=files
    )

print("Status Code:", response.status_code)
print("AI Diagnosis Result:")
print(response.json())
