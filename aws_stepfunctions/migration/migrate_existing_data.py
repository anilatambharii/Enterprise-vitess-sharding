# Set VITESS_SQL_HOST/VITESS_SQL_PORT for cloud (RDS, Cloud Run, Azure Database, etc.)
# Swap env vars for RDS, GCP CloudSQL, Azure DB endpoints for production/cloud.
# All connection configs tunable for local or cloud DB endpoints.

import mysql.connector
import os

def migrate_data(old_db_cfg, new_db_cfg):
    old_conn = mysql.connector.connect(**old_db_cfg)
    old_cursor = old_conn.cursor(dictionary=True)
    old_cursor.execute("SELECT * FROM variants")
    variants = old_cursor.fetchall()

    new_conn = mysql.connector.connect(**new_db_cfg)
    new_cursor = new_conn.cursor()

    for variant in variants:
        new_cursor.execute(
            "INSERT INTO variants (patient_id, info) VALUES (%s, %s)",
            (variant["patient_id"], variant["info"])
        )
    new_conn.commit()
    old_cursor.close()
    old_conn.close()
    new_cursor.close()
    new_conn.close()

if __name__ == "__main__":
    old_db_cfg = {
        "host": os.getenv("OLD_DB_HOST", "localhost"),
        "port": int(os.getenv("OLD_DB_PORT", "3307")),
        "user": os.getenv("OLD_DB_USER", "old_user"),
        "password": os.getenv("OLD_DB_PASS", "old_pass"),
        "database": os.getenv("OLD_DB_NAME", "legacy_genomics")
    }
    new_db_cfg = {
        "host": os.getenv("VITESS_SQL_HOST", "localhost"),
        "port": int(os.getenv("VITESS_SQL_PORT", "3307")),
        "user": os.getenv("VITESS_USER", "vtuser"),
        "password": os.getenv("VITESS_PASS", "vtpassword"),
        "database": os.getenv("VITESS_DB", "genomics")
    }
    migrate_data(old_db_cfg, new_db_cfg)
