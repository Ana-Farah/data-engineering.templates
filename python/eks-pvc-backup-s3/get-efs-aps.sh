#!/bin/bash
#kubectl get pv -o jsonpath='{.items[*].spec.csi.volumeHandle}' | tr ' ' '\n' | grep -i 'fsap-*' | awk -F "::" '{print $2}' | sed 's/$/,/' > all_access_points.csv
kubectl get pv -o json | jq -r '.items[] | select(.spec.claimRef.name | contains("efs-claim-")) | .spec.csi.volumeHandle' | awk -F "::" '{print $2}' | sed 's/$/,/' > all_access_points.csv