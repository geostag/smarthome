#!/bin/sh

PWFILE=/mosquitto/pwfile

rm -f $PWFILE
touch $PWFILE
mosquitto_passwd -b $PWFILE "$USERNAME" "$PASSWORD"

chown mosquitto:mosquitto $PWFILE
chmod 600 $PWFILE

exec mosquitto -c /mosquitto/config/mosquitto.conf
