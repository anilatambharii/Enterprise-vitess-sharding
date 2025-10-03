# Set VITESS_SQL_HOST/VITESS_SQL_PORT for cloud (RDS, Cloud Run, Azure Database, etc.)
# Swap env vars for RDS, GCP CloudSQL, Azure DB endpoints for production/cloud.

import mysql.connector
import os

HOST = os.getenv("VITESS_SQL_HOST", "localhost")
PORT = int(os.getenv("VITESS_SQL_PORT", "3307"))  # vtgate SQL port
USER = os.getenv("VITESS_USER", "vtuser")
PASS = os.getenv("VITESS_PASS", "vtpassword")
DB   = os.getenv("VITESS_DB", "genomics")

def insert_variant(patient_id, variant_info):
    conn = mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASS,
        database=DB
    )
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO variants (patient_id, info) VALUES (%s, %s)",
        (patient_id, variant_info)
    )
    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    insert_variant("patient_XYZ", "BRCA1 variant")
