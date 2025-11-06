from rdkit import Chem
from rdkit.Chem import rdFingerprintGenerator
from rdkit import DataStructs
import os

# -------------------------------
# Load known drug fingerprints
# -------------------------------
def load_fingerprints(file_path):
    fingerprints = {}
    with open(file_path, 'r') as file:
        for line in file:
            parts = line.strip().split('\t')
            if len(parts) != 3:
                continue
            name, smiles, bitstring = parts
            mol = Chem.MolFromSmiles(smiles)
            if mol:
                gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=len(bitstring))
                fp = gen.GetFingerprint(mol)
                fingerprints[name] = (smiles, fp)
    return fingerprints

# -------------------------------
# Load therapeutic info
# -------------------------------
def load_therapeutic_data(bio_file, targets_file):
    bio_dict = {}
    target_dict = {}

    if os.path.exists(bio_file):
        with open(bio_file, 'r', encoding='utf-8') as f:
            for line in f:
                if '\t' in line:
                    name, info = line.strip().split('\t', 1)
                    bio_dict[name.lower()] = info

    if os.path.exists(targets_file):
        with open(targets_file, 'r', encoding='utf-8') as f:
            for line in f:
                if '\t' in line:
                    name, info = line.strip().split('\t', 1)
                    target_dict[name.lower()] = info

    return bio_dict, target_dict

# -------------------------------
# Predict therapeutic properties
# -------------------------------
def predict_therapeutic_uses(smiles_input, fingerprint_db, bio_dict, target_dict, top_k=3):
    mol = Chem.MolFromSmiles(smiles_input)
    if not mol:
        print("❌ Invalid SMILES input.")
        return []

    gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
    input_fp = gen.GetFingerprint(mol)

    results = []
    for drug, (drug_smiles, fp) in fingerprint_db.items():
        # Ensure both fingerprints are same length
        if input_fp.GetNumBits() != fp.GetNumBits():
            continue
        similarity = DataStructs.TanimotoSimilarity(input_fp, fp)
        results.append((drug, similarity))

    results.sort(key=lambda x: x[1], reverse=True)
    top_matches = results[:top_k]

    output = []
    for drug, similarity in top_matches:
        bio = bio_dict.get(drug.lower(), "N/A")
        target = target_dict.get(drug.lower(), "N/A")
        output.append({
            'drug': drug,
            'similarity': round(similarity * 100, 2),
            'therapeutic_uses': bio,
            'targets': target
        })

    return output

# -------------------------------
# Main execution
# -------------------------------
if __name__ == "__main__":

    smiles_input = "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O"  # Ibuprofen


    # File paths
    fp_file = "data/fingerprint_Approveddrugslibrary.txt"
    bio_file = "data/bioactivities.txt"
    targets_file = "data/targets.txt"

    # Load all data
    fingerprints = load_fingerprints(fp_file)
    bio_dict, target_dict = load_therapeutic_data(bio_file, targets_file)

    # Predict
    predictions = predict_therapeutic_uses(smiles_input, fingerprints, bio_dict, target_dict)

    # Display
    print("Predicted therapeutic uses:")
    for pred in predictions:
        print(f"🧪 Drug: {pred['drug']}")
        print(f"🔗 Similarity: {pred['similarity']}%")
        print(f"💊 Therapeutic Uses: {pred['therapeutic_uses']}")
        print(f"🎯 Targets: {pred['targets']}\n")
