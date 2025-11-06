from rdkit import Chem
from rdkit.Chem import MACCSkeys

# Clean data: name, SMILES
data = [
    ("Aspirin", "CC(=O)OC1=CC=CC=C1C(=O)O"),
    ("Paracetamol", "CC(=O)NC1=CC=C(C=C1)O"),
    ("Ibuprofen", "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O"),
    ("Amoxicillin", "CC1(C(=O)NC(=O)N1C2=CC=C(C=C2)O)CNC(=O)C(C3=CC=CC=C3)S"),
    ("Ciprofloxacin", "CC1=C2C(=CN=C1)N(C(=O)C2=O)C3=CC=CC=C3F"),
    ("Doxycycline", "CC1=C(C(=O)C2=C(C1=O)C(=C(C=C2O)O)C(=O)N)O"),
    ("Erythromycin", "CC(C)C1CCC2(C(C1)CC(O2)(C)C)OC3C(C(C(C(O3)CO)O)O)O"),
    ("Metformin", "N=C(N)N=C(N)N"),
    ("Prednisolone", "CC12CCC3C(C1CCC2=O)CCC4=CC(=O)CC(=C4C3)O"),
    ("Simvastatin", "CC(C)CCC=C(C)C1CCC2C1(CCC3C2(C4CCC(CC4)O3)C)COC(=O)C"),
    ("Atorvastatin", "CC(C)C1=CC=C(C=C1)C2=CC(=O)N(C2=O)CC3=CC=C(C=C3)OCCN4CCN(CC4)C"),
    ("Losartan", "CC1=CC=C(C=C1)C2=NC=C(C=N2)C3=CC(=CC=C3Cl)OC(=O)N"),
    ("Amlodipine", "CC(C)COC(=O)C1=CC=CC=C1C(=O)NC(C2CCC(C2)O)CN"),
    ("Salbutamol", "CC(C)(CO)NC1=CC(=C(C=C1)O)C(C)O"),
    ("Ranitidine", "CN(C)C=C(C1=CC=CC=C1)CN=C(N)N"),
    ("Lisinopril", "CC(C)CC(N)C(=O)N1CCCC1C(=O)N"),
    ("Omeprazole", "COC1=CC=CC=C1C2=NC(=NO2)C3=CC=CC=C3"),
    ("Levothyroxine", "NC1=C(C=C(C=C1)I)C2=CC(=C(C=C2)I)I"),
    ("Clopidogrel", "CCOC(=O)C1=CC=CC=C1OC(C)CN=C(C)C"),
    ("Warfarin", "CC(=O)C1=CC=C(C=C1)C2=CC=CC=C2O"),
    ("Hydroxychloroquine", "CC(C)NCC1=CC=C(C=C1)NC2=NC=CC=C2Cl"),
    ("Naproxen", "CC1=CC=C(C=C1)C(C)C(=O)O"),
    ("Tamoxifen", "CC1=CC=C(C=C1)C2=CC=C(C=C2)C(C)(C)O"),
    ("Fluoxetine", "CCC(C1=CC=C(C=C1)F)NCCOC"),
    ("Sildenafil", "CC(C1=CC=CC=C1)N2C=NC3=C2N=C(N=C3)N")
]

# Output file
with open("data/fingerprint_Approveddrugslibrary.txt", "w") as f:
    for name, smiles in data:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            fp = MACCSkeys.GenMACCSKeys(mol)
            bitstring = fp.ToBitString()  # Always 167 bits
            f.write(f"{name}\t{smiles}\t{bitstring}\n")
        else:
            print(f"⚠️ Invalid SMILES for {name}")
