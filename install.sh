#!/usr/bin/env bash
sudo pacman -S --noconfirm mariadb python

sudo mariadb-install-db --user=mysql --basedir=/usr --datadir=/var/lib/mysql
sudo systemctl enable --now mariadb
sleep 5

cat << 'EOF' > .env
VITALS_PATH="$HOME/Programming/Python/MyHealth/documents"
MEDICATION_PATH="$HOME/Programming/Python/MyHealth/documents"
NOTES_PATH="$HOME/Programming/Python/MyHealth/documents/notes/"

#Databse Information
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=myhealth_user
DB_PASSWORD=NetworkingHealth2026
DB_NAME=myhealth
EOF

source .env
sudo mariadb -e "CREATE DATABASE IF NOT EXISTS \`${DB_NAME}\`;"
sudo mariadb -e "CREATE USER IF NOT EXISTS '${DB_USER}'@'127.0.0.1' IDENTIFIED BY '${DB_PASSWORD}';" 
sudo mariadb -e "GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'127.0.0.1';"
sudo mariadb -e "FLUSH PRIVILEGES;"

mkdir -p "$HOME/Programming/Python/MyHealth/documants"
mkdir -p "$HOME/Programming/Python/MyHealth/documents/notes"
