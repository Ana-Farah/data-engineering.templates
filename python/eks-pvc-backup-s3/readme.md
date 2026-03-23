# How to execute


-----------------------

- k get ingress -o yaml > ingress_jhub.yaml
- delete ingress
- cd ../eks-pvc-jhub-migration && ./get-usernames.sh
- move user_names.csv to eks-pvc-backup-s3 folder
- ./get-efs-aps.sh
- modify generate-yaml.py to
    -create backup pods
    -create restore pods
    -create the "recreate-all-pvcs" yaml file
- python generate-yaml.py
- k apply -f backup-all-data.yaml
    -after jobs succeed, delete all jobs in "jobs" tab inside lens
- python delete-efs-ap.py
- k apply -f recreate-all-pvcs.yaml
- k apply -f restore-all-data.yaml
    -after jobs succeed, delete all jobs in "jobs" tab inside lens
- k apply -f ingress_jhub.yaml
