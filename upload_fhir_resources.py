import json
import requests

# Public FHIR R4 Server (No auth required)
BASE_URL = "https://hapi.fhir.org/baseR4"
HEADERS = {"Content-Type": "application/fhir+json"}


def load_json_file(file_path):
    """Utility to load local JSON payload files."""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def post_resource(resource_type, payload):
    """Posts a FHIR resource to the server and returns its newly assigned server ID."""
    url = f"{BASE_URL}/{resource_type}"
    response = requests.post(url, data=json.dumps(payload), headers=HEADERS)

    if response.status_code == 201:
        created_resource = response.json()
        server_id = created_resource["id"]
        print(f"✅ Successfully created {resource_type}! ID: {server_id}")
        return server_id
    else:
        print(f"❌ Failed to create {resource_type}: Status {response.status_code}")
        print(response.text)
        return None


def run_fhir_workflow():
    # 1. Load your local JSON files
    #practitioner_data = load_json_file("practitioner.json")
    patient_data = load_json_file("patient.json")
    

    # 2. Post Practitioner & Patient to generate server IDs
    #print("--- Step 1: Uploading Practitioner ---")
    #practitioner_id = post_resource("Practitioner", practitioner_data)

    print("\n--- Step 2: Uploading Patient ---")
    patient_id = post_resource("Patient", patient_data)

if __name__ == "__main__":
    run_fhir_workflow()