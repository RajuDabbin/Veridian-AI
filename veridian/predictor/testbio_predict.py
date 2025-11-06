import json
import sys
import os
from rdkit import Chem
from rdkit.Chem import AllChem, DataStructs

# ------------------------ CONFIGURATION ------------------------
COMPOUND_DB = "compounds_db.json"
DRUG_LIBRARY_PATH = os.path.join("testbio", "data", "fingerprint_Approveddrugslibrary.txt")
TOP_K = 5  # Number of top results

# ------------------ SMILES to Fingerprint -----------------------
def smiles_to_fingerprint(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        print(f"❌ Invalid SMILES: {smiles}")
        return None
    try:
        fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius=2, nBits=2048)
        return fp
    except Exception as e:
        print(f"❌ Error creating fingerprint: {e}")
        return None

# ------------------ Load Drug Fingerprints -----------------------
def load_drug_library(path):
    library = []
    with open(path, "r") as f:
        for line in f:
            if "::" not in line:
                continue
            name, smiles = line.strip().split("::")
            fp = smiles_to_fingerprint(smiles)
            if fp:
                library.append((name, fp))
    return library

# ------------------ Prediction Logic -----------------------
def predict_therapeutics(plant_name):
    if not os.path.exists(COMPOUND_DB):
        print(f"❌ compounds_db.json not found at: {COMPOUND_DB}")
        return

    with open(COMPOUND_DB, "r") as f:
        compounds_data = json.load(f)

    if plant_name not in compounds_data:
        print(f"❌ Plant '{plant_name}' not found in compounds_db.json")
        return

    print(f"🔍 Finding therapeutic similarity for: {plant_name}")

    library = load_drug_library(DRUG_LIBRARY_PATH)
    if not library:
        print("❌ No valid drug fingerprints loaded.")
        return

    for compound in compounds_data[plant_name]:
        compound_name = compound["compound"]
        smiles = compound["smiles"]

        print(f"\n🧪 Compound: {compound_name}")
        print(f"SMILES: {smiles}")

        query_fp = smiles_to_fingerprint(smiles)
        if not query_fp:
            continue

        similarities = []
        for drug_name, drug_fp in library:
            score = DataStructs.TanimotoSimilarity(query_fp, drug_fp)
            similarities.append((drug_name, score))

        similarities.sort(key=lambda x: x[1], reverse=True)

        print(f"🎯 Top {TOP_K} Predicted Therapeutic Matches:")
        if not similarities:
            print(" - No matches found.")
        else:
            for drug, score in similarities[:TOP_K]:
                print(f" - {drug}: {score:.4f}")

# ------------------ Main Entry -----------------------
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python testbio_predict.py <PlantName>")
        sys.exit(1)

    predict_therapeutics(sys.argv[1])
