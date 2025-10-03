# Set VITESS_SQL_HOST/VITESS_SQL_PORT for cloud (RDS, Cloud Run, Azure Database, etc.)
# Swap env vars for RDS, GCP CloudSQL, Azure DB endpoints for production/cloud.


import subprocess
import os

VTCTL_PATH = os.getenv("VTCTL_PATH", "vtctl")

def migrate_shard(table, shard_key):
    command = [
        VTCTL_PATH,
        "Reshard",
        "--table", table,
        "--shard-key", shard_key
    ]
    result = subprocess.run(command, check=True)
    print("Migration Complete:", result)

if __name__ == "__main__":
    migrate_shard("variants", "patient_id")
