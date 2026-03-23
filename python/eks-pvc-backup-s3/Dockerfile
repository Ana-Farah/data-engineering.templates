FROM 707388649197.dkr.ecr.sa-east-1.amazonaws.com/base-images/debian:buster-slim

USER root:root

RUN apt update -y && apt upgrade -y && \
    apt install curl -y && apt install unzip -y && \
    curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" && \
    unzip awscliv2.zip && \
    ./aws/install