#!/bin/bash
# Print the jobs of the Spark application currently on :4040 (newest first).
A=$(curl -s localhost:${1:-4040}/api/v1/applications | python3 -c "import json,sys;print(json.load(sys.stdin)[0]['id'])") || exit 1
curl -s "localhost:${1:-4040}/api/v1/applications/$A/jobs" | python3 -c "
import json,sys
for j in json.load(sys.stdin)[:${2:-8}]: print(j['jobId'], j['status'], j['numCompletedTasks'],'/',j['numTasks'], j.get('submissionTime','')[11:19], (j.get('completionTime') or '')[11:19], j['name'][:60])"
