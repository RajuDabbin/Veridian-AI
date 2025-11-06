# predict.py
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

# Define class names in same order as during training
class_names = [
    'Amaranth', 'Basale', 'Curry', 'Drumstick', 'Guava', 'Jasmine',
    'Karanda', 'Lemon', 'Mint', 'Neem', 'Oleander', 'Peepal',
    'Pomegranate', 'Tulsi'
]

# ✅ Path to the trained model (.keras file)
model_path = r"F:\Biochem\plant_identifier_model.keras"

# ✅ Load the trained model
model = tf.keras.models.load_model(model_path)
print("✅ Model loaded successfully.")

# ✅ Path to the image you want to predict
test_image_path = r"F:\Biochem\dataset\test\DrumStick\MO-S-060.jpg"

# ✅ Load and preprocess the image (128x128 as per training)
img = image.load_img(test_image_path, target_size=(128, 128))
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)  # (1, 128, 128, 3)
img_array = img_array / 255.0  # Normalization as used in training

# ✅ Make prediction
predictions = model.predict(img_array)
predicted_index = np.argmax(predictions)
predicted_class = class_names[predicted_index]

# ✅ Show result
print(f"🪴 Predicted Plant: {predicted_class}")
