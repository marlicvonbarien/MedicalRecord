# MedicalRecord
A simple private EHR. Right now utilization is minimal, can keep track of a list of medications, track vitals. This was started because I couldn't find another version that I liked that had no connection to the internet. I know there are simpler ways to track this information, and especially for only a handful of people a simple spreadsheet/word document would suffice. This was started as a hobby project to update my coding skills I haven't used since 2004.
Yes, I realize that all the python files are in the same main directory and could be sourced into their own src folder to make things a little better. No I'm not worried about that right now I'm a savage.
## Warning
This is not secure at this time. There is ***ZERO*** safety guides and encryption. ***DO NOT*** put anything in here that you wish to remain private or secure. While it does not connect to the internet all data is currently just stored as text files on your machine. This program was written mostly as an interesting hobby project and at this time has not been security tested or intended for use by anyone other than myself. 
## TODO
- Implement the MariaDB.
- Add a way to update a retrieved vital/medication - Currently can recall. No update Functionality
- Add multiple patient functionality - This is implemented in the note system
    - Add error handling in the note system for no patient found.
- Create a note system - Done: 20261208
- Simplify menu set up.
- Seperate the Menu for cleaner usage - Kind of done can still tweak this.
### Potential
- Add guard rails for entered information
- Add warnings for vitals that are out of "normal."
- Add login information (probably linked with database functionality).
## Installation
If you are running Arch or compatible version:
```
git clone www.github.com/marlicvonbarien/MedicalRecord
cd MedicalRecord
chmod +x install.sh
./install.sh
```
If you are using another distro install maraidb and then run the mariadb code block seperate.
```
source .env
sudo mariadb -e "CREATE DATABASE IF NOT EXISTS \`${DB_NAME}\`;"
sudo mariadb -e "CREATE USER IF NOT EXISTS '${DB_USER}'@'127.0.0.1' IDENTIFIED BY '${DB_PASSWORD}';" 
sudo mariadb -e "GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'127.0.0.1';"
sudo mariadb -e "FLUSH PRIVILEGES;"
```
It is recommended that you change the DB_PASSWORD inside the install.sh file prior to running it to set up a more secure password. If you are runnning it under a different distro then change the values of ${DB_NAME}, ${DB_USER}, and ${DB_PASSWORD} to your preferences for names and passwords.
