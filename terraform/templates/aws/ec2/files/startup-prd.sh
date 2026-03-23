#!/bin/bash
# Update SO
apt update -y

curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "$HOME/awscliv2.zip"
unzip $HOME/awscliv2.zip
sudo $HOME/aws/install

# Set timezone
timedatectl set-timezone America/Sao_Paulo