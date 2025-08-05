#!/bin/bash

set -o allexport
source .env
set +o allexport

echo "$(date) - Running ETL ..."

cd ./src

python3 extract.py
if [ $? -ne 0 ]; then
  echo "Error: extract.py failed!"
  exit 1
fi

python3 transform.py
if [ $? -ne 0 ]; then
  echo "Error: transform.py failed!"
  exit 1
fi

python3 load.py
if [ $? -ne 0 ]; then
  echo "Error: load.py failed!"
  exit 1
fi

echo "$(date) - Finished running ETL ..."
