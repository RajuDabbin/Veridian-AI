# full_pipeline.py

import os
import sys
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
from django.conf import settings
from .compound_lookup import lookup_compounds
from .therapeutic_predictor import load_bioactivities, predict_therapeutic_uses


# ✅ Class names (must match your training order)
class_names = [
    'Amaranth', 'Basale', 'Curry', 'Drumstick', 'Guava', 'Jasmine',
    'Karanda', 'Lemon', 'Mint', 'Neem', 'Oleander', 'Peepal',
    'Pomegranate', 'Tulsi'
]

# ✅ Load the trained CNN model
MODEL_PATH = os.path.join(settings.BASE_DIR, "predictor", "plant_identifier_model.keras")
model = tf.keras.models.load_model(MODEL_PATH)
print("✅ Model loaded.")

# ✅ Load bioactivities
BIOACTIVITY_PATH = os.path.join(settings.BASE_DIR, "predictor", "data", "bioactivities.txt")
bioactivities = load_bioactivities(BIOACTIVITY_PATH)

def predict_plant_species(img_path):
    """Returns predicted plant name given an image"""
    img = image.load_img(img_path, target_size=(128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0
    preds = model.predict(img_array)
    predicted_index = np.argmax(preds)
    return class_names[predicted_index]

def run_pipeline(img_path):
    print(f"\n🖼️ Input Image: {img_path}")
    
    # STEP 1: Predict Plant
    plant_name = predict_plant_species(img_path)
    print(f"\n🌿 Predicted Plant Species: {plant_name}")

    # STEP 2: Lookup Compounds
    compounds = lookup_compounds(plant_name)
    if not compounds:
        print("❌ No phytochemicals found for this plant.")
        return

    print(f"\n🔬 Found {len(compounds)} compounds of {plant_name}:")
    for compound in compounds:
        compound_name = compound['compound_name']
        smiles = compound['smiles']
        print(f"\n➡  Compound: {compound_name}")
        print(f"   SMILES Notation: {smiles}")

        # STEP 3: Predict Therapeutic Uses
        predicted_uses = predict_therapeutic_uses(compound_name, bioactivities)

        if predicted_uses:
            print(f"   \n   🩺 Therapeutic Uses of {compound_name} are:")
            for use in predicted_uses:
                print(f" \t▪️  {use}")
        else:
            print("   ❌ No therapeutic use predicted.")
        print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python full_pipeline.py <image_path>")
        sys.exit(1)

    input_image_path = sys.argv[1]
    if not os.path.exists(input_image_path):
        print(f"❌ Image not found at {input_image_path}")
        sys.exit(1)

    run_pipeline(input_image_path)

def get_prediction_json(img_path):
    """Returns the result in a JSON-serializable dictionary"""
    if not os.path.exists(img_path):
        return {"error": f"Image not found: {img_path}"}

    plant_name = predict_plant_species(img_path)
    compounds = lookup_compounds(plant_name)

    result = {
        "input_image": img_path,
        "status": "success",
        "predicted_species": plant_name,
        "compounds": []
    }

    for compound in compounds:
        compound_name = compound['compound_name']
        smiles = compound['smiles']
        therapeutic_uses = predict_therapeutic_uses(compound_name, bioactivities)

        result["compounds"].append({
            "name": compound_name,
            "smiles": smiles,
            "therapeutic_uses": therapeutic_uses or []
        })

    return result
