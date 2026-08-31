    # patient id -137767893
    # practitioner id - 137767593
import json
import requests
from upload_fhir_resources import post_resource as post_resource

# Public FHIR R4 Server (No auth required)
BASE_URL = "https://hapi.fhir.org/baseR4"
HEADERS = {"Content-Type": "application/fhir+json"}


def load_json_file(file_path):
    """Utility to load local JSON payload files."""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def run_update_observation_workflow():    
    
    observation_data = load_json_file("observation.json")

    practitioner_id = "137767593"  # Replace with the actual Practitioner ID
    patient_id = "137767893"  # Replace with the actual Patient ID
    
    if not practitioner_id or not patient_id:
        print("\n❌ Aborting Observation upload due to prior errors.")
        return

    # 3. Dynamically link Practitioner and Patient IDs inside Observation payload
    print("\n--- Step 3: Linking References & Uploading Observation ---")
    observation_data["subject"] = {"reference": f"Patient/{patient_id}"}
    
    # # Ensure performer array exists and link the Practitioner
    observation_data["performer"] = [{"reference": f"Practitioner/{practitioner_id}"}]

    # 4. Post linked Observation
    observation_id = post_resource("Observation", observation_data)

    # 5. Verify by querying back the Observation
    if observation_id:
        print("\n--- Step 4: Querying Created Observation ---")
        query_url = f"{BASE_URL}/Observation?subject=Patient/{patient_id}"
        query_resp = requests.get(query_url)
        
        if query_resp.status_code == 200:
            bundle = query_resp.json()
            total = bundle.get("total", 0)
            print(f"✅ Query successful! Found {total} observation(s) linked to Patient/{patient_id}.")



if __name__ == "__main__":
    run_update_observation_workflow()