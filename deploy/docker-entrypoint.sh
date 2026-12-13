#!/bin/sh
# Database SQLite disimpan di volume /data supaya tidak hilang saat container dibuat ulang.
# Pada start pertama, salin database awal dari image; app.py selalu membuka /app/tani_sehat.db.
set -e
mkdir -p /data
if [ ! -f /data/tani_sehat.db ]; then
    cp /seed/tani_sehat.db /data/tani_sehat.db
fi
ln -sf /data/tani_sehat.db /app/tani_sehat.db
exec "$@"
