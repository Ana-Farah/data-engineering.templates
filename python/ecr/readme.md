# Docker Images Copy
This code copies images from registries to Neon's Data platform private registry. 

Supported sources
- public.ecr.aws
- dockerhub
- <aws_account_id>.dkr.ecr.<aws_region>.amazonaws.com

Supported targets
- <aws_account_id>.dkr.ecr.<aws_region>.amazonaws.com

## Prerequisites
- Docker desktop or docker engine
- your default aws credentials must have permissions to authenticate and pull/push images from ECR. 

## running the code
```bash
python migrate_ecr_image.py
```