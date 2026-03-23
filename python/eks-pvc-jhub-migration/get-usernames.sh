#!/bin/bash
#kubectl get pvc -n jhub -o jsonpath='{.items[*].metadata.labels.hub\.jupyter\.org/username}' | tr ' ' '\n' | sed 's/$/,/' > user_names.csv
kubectl get pvc -o json | jq -r '.items[] | select(.metadata.name | contains("efs-claim-")) | .metadata.labels."hub.jupyter.org/username"' | sed 's/$/,/' > user_names.csv
#python generate-yaml.py