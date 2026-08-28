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
    practitioner_data = load_json_file("practitioner.json")
    patient_data = load_json_file("patient.json")
    observation_data = load_json_file("observation.json")

    # 2. Post Practitioner & Patient to generate server IDs
    print("--- Step 1: Uploading Practitioner ---")
    practitioner_id = post_resource("Practitioner", practitioner_data)

    print("\n--- Step 2: Uploading Patient ---")
    patient_id = post_resource("Patient", patient_data)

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
    run_fhir_workflow()