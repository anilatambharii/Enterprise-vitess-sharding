# Set VITESS_HOST/VITESS_PORT for cloud (RDS, Cloud Run, Azure Database, etc.)

import requests
import os

VITESS_HOST = os.getenv("VITESS_HOST", "localhost")
VITESS_PORT = os.getenv("VITESS_PORT", "15001")
ENDPOINT = f"http://{VITESS_HOST}:{VITESS_PORT}/variants"

def write_variant_to_vitess(variant_data):
    response = requests.post(ENDPOINT, json=variant_data)
    response.raise_for_status()
    return response.json()

def lambda_handler(event, context=None):
    for variant in event.get('records', []):
        write_variant_to_vitess(variant)
    return {"status": "success", "count": len(event.get('records', []))}

# Local test
if __name__ == "__main__":
    dummy_event = {"records": [{"patient_id": "pX", "info": "BRCA2"}]}
    print(lambda_handler(dummy_event))
