from lib.config import settings
from pathlib import Path
import json, hashlib, os, sys

# check and update config-hash
hash_old = ""
file = Path(f"{settings.secret_dir}/config-hash")
if file.is_file() and os.access(file, os.R_OK):
    with open(f"{settings.secret_dir}/config-hash", "r") as f:
        hash_old = f.read()

allconfig = settings.to_dict()
serialized = json.dumps(allconfig,sort_keys=True,separators=(",", ":"),default=str,)
hash = hashlib.sha256(serialized.encode('utf-8')).hexdigest()
if hash != hash_old:
    with open(f"{settings.secret_dir}/config-hash", "w") as f:
        f.write(hash)

    with open(f"{settings.secret_dir}/env-mqtt.sh", "w") as f:
        f.write(f"USERNAME='{settings.mqtt.username}'\n")
        f.write(f"PASSWORD='{settings.mqtt.password}'\n")

    with open(f"{settings.secret_dir}/env-influxdb.sh", "w") as f:
        f.write(f"INFLUXDB_INIT_USERNAME='{settings.influx.username}'\n")
        f.write(f"INFLUXDB_INIT_PASSWORD='{settings.influx.password}'\n")
        f.write(f"INFLUX_TOKEN='{settings.influx.token}'\n")
        f.write(f"INFLUX_ORG='{settings.influx.org}'\n")
        f.write(f"INFLUX_BUCKET='{settings.influx.bucket}'\n")
        f.write(f"INFLUX_RETENTION='{settings.influx.retention}'\n")
        f.write(f"INFLUX_DERIVED_BUCKET='{settings.influx.derived_bucket}'\n")
        f.write(f"INFLUX_DERIVED_RETENTION='{settings.influx.derived_retention}'\n")
        f.write(f"INFLUX_LONGRANGE_BUCKET='{settings.influx.longrange_bucket}'\n")
        f.write(f"INFLUX_LONGRANGE_RETENTION='{settings.influx.longrange_retention}'\n")

    with open(f"{settings.secret_dir}/env-sensors.sh", "w") as f:
        sl = " ".join(settings.sensors)
        f.write(f"SENSORS='{sl}'\n")
        f.write(f"INFLUX_URL='{settings.influx.url}'\n")
        f.write(f"INFLUX_TOKEN='{settings.influx.token}'\n")
        f.write(f"INFLUX_ORG='{settings.influx.org}'\n")
        f.write(f"INFLUX_BUCKET='{settings.influx.bucket}'\n")
        f.write(f"INFLUX_LONGRANGE_BUCKET='{settings.influx.longrange_bucket}'\n")

    with open(f"{settings.secret_dir}/.env", "w") as f:
        f.write(f"USERID='{settings.grafana.userid}'\n")
        f.write(f"INFLUX_TOKEN='{settings.influx.token}'\n")
        f.write(f"INFLUX_ORG='{settings.influx.org}'\n")
        f.write(f"INFLUX_BUCKET='{settings.influx.bucket}'\n")
        f.write(f"INFLUX_RETENTION='{settings.influx.retention}'\n")
        f.write(f"INFLUXDB_INIT_USERNAME='{settings.influx.username}'\n")
        f.write(f"INFLUXDB_INIT_PASSWORD='{settings.influx.password}'\n")

    print("config updated - restart docker containers to apply changes")
    sys.exit(1)


