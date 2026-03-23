#!/bin/sh

export ENV=dev
export TF_LOG=debug
export TF_LOG_PATH=./terraform.log
export TF_VAR_REPO=`echo "${PWD##*/}"`

terraform -chdir=templates/aws/secrets init -backend=true -backend-config="key=$ENV/$TF_VAR_REPO.tfstate" -backend-config="access_key=$AWS_ACCESS_KEY_ID" -backend-config="secret_key=$AWS_SECRET_ACCESS_KEY"
terraform -chdir=templates/aws/secrets destroy -auto-approve -input=false -var-file="tfvars/$ENV.tfvars"