# FHIR Patient & Observation Workflow

A simple Python script demonstrating to create FHIR R4 resources (`Patient`, `Practitioner`, `Observation`) and link them using reference IDs on a live FHIR server.

## Overview

This project reads local FHIR resource JSON files, uploads them to the public HAPI FHIR server, and sets up relational references between resources.

The workflow consists of two parts:
1. Creating a `Patient` and `Practitioner` to obtain unique server-generated IDs.
2. Injecting those IDs into an `Observation` payload to link vital signs to both the patient (as `subject`) and practitioner (as `performer`).

---

## File Structure

```text
├── patient.json                      # Local Patient JSON file
├── practitioner.json                 # Local Practitioner JSON file
├── observation.json                  # Local Observation JSON file
├── upload_fhir_resources.py          # Posts initial resources to FHIR server
├── update_observation_workflow.py    # Links IDs and posts Observation resource
└── README.md
```

## Prerequisites
- Python 3.x
- requests library

## Install dependencies

```Bash
pip install requests
```

## How to Run

Step 1: Upload Patient and Practitioner

```python
python3 upload_fhir_resources.py
```
Run `upload_fhir_resources.py` to post your local patient and practitioner to the server.

Output: Note down the printed Patient ID and Practitioner ID if posted.

Step 2: Link References and Post Observation

```python3
python update_observation_workflow.py
```

Run `update_observation_workflow.py` with your assigned patient_id and practitioner_id variables:

What happens:

- Loads `observation.json`.

- Overwrites subject with `Patient/{patient_id}`.

- Overwrites performer with `Practitioner/{practitioner_id}`.

- Posts the updated observation to `https://hapi.fhir.org/baseR4/Observation`.

- Queries the endpoint `(/Observation?subject=Patient/{patient_id})` to verify if the record was created and retrieved.

## Technologies and Resources Used

- HL7 FHIR R4 Standard
- Python 3 (requests, json)
- HAPI FHIR Public Server (https://hapi.fhir.org/baseR4)