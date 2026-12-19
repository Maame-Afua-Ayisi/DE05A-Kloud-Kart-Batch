#!/usr/bin/env bash
# Used for the 3x full rebuild on 2026-12-15:  tools/disk_watch.sh work/evidence/volume_3x/disk_used_wap_mib.txt
# Sample disk use every 15 s; stop the rebuild if free space drops below 2 GB.
OUT=$1
cd /home/user/lab05a
while true; do
  read used avail < <(df -BM --output=used,avail / | tail -1 | tr -d M)
  echo "$(date -u +%FT%T) used_mib=$used avail_mib=$avail" >> "$OUT"
  if (( avail < 2048 )); then
    echo "$(date -u +%FT%T) WATCHDOG: under 2 GB free, stopping the rebuild" >> "$OUT"
    docker compose exec -T spark pkill -9 -f "org.apache.spark.deploy.SparkSubmit"
  fi
  sleep 15
done
