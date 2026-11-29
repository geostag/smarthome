#!/bin/sh

# wait until configuration is initialized
while [ ! -f /etc/smarthome-secrets/env-mqtt.sh ]; do
    echo "Waiting for /etc/smarthome-secrets/env-mqtt.sh to be created..."
    sleep 1
done
. /etc/smarthome-secrets/env-mqtt.sh

PWFILE=/mosquitto/pwfile

rm -f $PWFILE
touch $PWFILE
mosquitto_passwd -b $PWFILE "$USERNAME" "$PASSWORD"

chown mosquitto:mosquitto $PWFILE
chmod 600 $PWFILE

exec mosquitto -c /mosquitto/config/mosquitto.conf
