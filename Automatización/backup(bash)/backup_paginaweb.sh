#!/bin/bash

BACKUP_DIR="/backups/paginaweb"
DB_NAME="paginaweb"
FECHA=$(TZ="Europe/Madrid" date +"%Y-%m-%d_%H-%M")
PASS_FILE="/root/.backup_pass"
BACKUP_PASS=$(< "$PASS_FILE")
mkdir -p $BACKUP_DIR

# 1�Backup BDD
mysqldump -u "$usuario" -p"$BACKUP_PASS" $DB_NAME > $BACKUP_DIR/${DB_NAME}_$FECHA.sql

# 2�Comprimir
gzip $BACKUP_DIR/${DB_NAME}_$FECHA.sql

# 3�Cifrar
gpg --batch --yes --passphrase "$BACKUP_PASS" -c $BACKUP_DIR/${DB_NAME}_$FECHA.sql.gz

# 4�Borrar archivo sin cifrar
rm $BACKUP_DIR/${DB_NAME}_$FECHA.sql.gz

# 5�Mantener solo 2 copias locales
ls -1t $BACKUP_DIR/*.gpg | tail -n +2 | xargs -r rm --

# 6�Subir a MEGA
rclone sync $BACKUP_DIR mega:backups_paginaweb
