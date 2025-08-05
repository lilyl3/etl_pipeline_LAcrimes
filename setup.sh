#!/bin/bash

# install 
brew update
brew install postgresql

# start PostgreSQL service
brew services start postgresql

# wait for PostgreSQL server to start
sleep 5

set -o allexport
source .env
set +o allexport

# run SQL commands to create DB and user
psql postgres <<EOF
CREATE DATABASE $DBNAME;
CREATE USER $DB_USERNAME WITH PASSWORD '$DB_PASSWORD';
GRANT ALL PRIVILEGES ON DATABASE $DBNAME TO $DB_USERNAME;
EOF

echo "PostgreSQL setup completed." 