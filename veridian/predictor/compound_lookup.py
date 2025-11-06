# compound_lookup.py
import json
import sys

def load_compounds():
    with open("compounds_db.json", "r") as file:
        return json.load(file)

def lookup_compounds(plant_name):
    data = load_compounds()
    return data.get(plant_name, [])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a plant name as a command line argument.")
    else:
        plant = sys.argv[1]
        compounds = lookup_compounds(plant)
        if compounds:
            print(f"Found compounds for {plant}:")
            for c in compounds:
                print(f" - {c['compound_name']} : {c['smiles']}")
        else:
            print(f"No data available for {plant}")
