#!/bin/sh
# Create or update the latency probe Lambda in every catalog region.
#   AWS_PROFILE=... sh src/latency_probe/deploy.sh          deploy or update
#   AWS_PROFILE=... sh src/latency_probe/deploy.sh delete   remove the functions and the role
set -eu
cd "$(dirname "$0")"
NAME=bedrock-latency-probe
REGIONS=$(python3 -c 'import json;print(" ".join(json.load(open("../../docs/data/catalog.json"))["regions"]))')
if [ "${1:-}" = delete ]; then
  for r in $REGIONS; do aws lambda delete-function --region "$r" --function-name $NAME 2>/dev/null && echo "deleted $r" || true; done
  aws iam delete-role-policy --role-name $NAME --policy-name bedrock 2>/dev/null || true
  aws iam detach-role-policy --role-name $NAME --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole 2>/dev/null || true
  aws iam delete-role --role-name $NAME 2>/dev/null || true
  exit 0
fi
if ! ROLE=$(aws iam get-role --role-name $NAME --query Role.Arn --output text 2>/dev/null); then
  ROLE=$(aws iam create-role --role-name $NAME --query Role.Arn --output text --assume-role-policy-document \
    '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"lambda.amazonaws.com"},"Action":"sts:AssumeRole"}]}')
  aws iam attach-role-policy --role-name $NAME --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
  sleep 10  # a new role takes a few seconds before Lambda can assume it
fi
# Marketplace actions: newer third-party and Anthropic models check the subscription on first call
aws iam put-role-policy --role-name $NAME --policy-name bedrock --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["bedrock:InvokeModel","bedrock:InvokeModelWithResponseStream","aws-marketplace:ViewSubscriptions","aws-marketplace:Subscribe"],"Resource":"*"}]}'
ZIP=$(mktemp -d)/probe.zip
zip -qj "$ZIP" handler.py
for r in $REGIONS; do
  if aws lambda get-function --region "$r" --function-name $NAME >/dev/null 2>&1; then
    aws lambda update-function-code --region "$r" --function-name $NAME --zip-file "fileb://$ZIP" >/dev/null && echo "updated $r"
  else
    aws lambda create-function --region "$r" --function-name $NAME --runtime python3.13 --architectures arm64 \
      --handler handler.handler --role "$ROLE" --zip-file "fileb://$ZIP" --memory-size 256 --timeout 300 >/dev/null && echo "created $r"
  fi
done
