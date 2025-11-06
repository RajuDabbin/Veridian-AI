# therapeutic_predictor.py

import os
import sys
from .compound_lookup import lookup_compounds

def load_bioactivities(file_path):
    """
    Loads bioactivities from file into a dict:
    compound_name -> list of therapeutic uses
    """
    bioactivities = {}
    if not os.path.exists(file_path):
        print(f"❌ Bioactivities file not found at {file_path}")
        return bioactivities

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) != 2:
                continue
            compound, use = parts
            bioactivities.setdefault(compound, []).append(use)
    return bioactivities

def predict_therapeutic_uses(compound_name, bioactivities):
    """
    Given a compound name, return list of therapeutic uses
    """
    return bioactivities.get(compound_name, [])

def main():
    if len(sys.argv) < 2:
        print("Usage: python therapeutic_predictor.py <plant_name>")
        return

    plant_name = sys.argv[1]
    print(f"\n🌿 Predicted Plant: {plant_name}")

    # Load compounds from local JSON DB
    compounds = lookup_compounds(plant_name)

    if not compounds:
        print("❌ No compounds found for this plant.")
        return

    print(f"🔬 Found {len(compounds)} compound(s):\n")

    bioactivities_file_path = os.path.join("data", "bioactivities.txt")
    bioactivities = load_bioactivities(bioactivities_file_path)

    if not bioactivities:
        print("❌ Bioactivities data could not be loaded or is empty.")
        return

    for compound in compounds:
        name = compound["compound_name"]
        smiles = compound["smiles"]
        print(f"\n\n➡  Compound found: {name}")
        print(f"   SMILES Notation: {smiles}")
        print("   \n   Predicting therapeutic use...")

        predicted_uses = predict_therapeutic_uses(name, bioactivities)

        if predicted_uses:
            print(f"   \n🩺 Therapeutic Uses of {name} are:")
            for use in predicted_uses:
                print(f" \t▪️  {use}")
        else:
            print("   ❌ No therapeutic use predicted.")
        print()

if __name__ == "__main__":
    main()
