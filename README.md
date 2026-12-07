# MedicalRecord
A simple private EHR. Right now utilization is minimal, can keep track of a list of medications, track vitals. This was started because I couldn't find another version that I liked that had no connection to the internet. I know there are simpler ways to track this information, and especially for only a handful of people a simple spreadsheet/word document would suffice. This was started as a hobby project to update my coding skills I haven't used since 2004.
## Warning
This is not secure at this time. There is ***ZERO*** safety guides and encryption. ***DO NOT*** put anything in here that you wish to remain private or secure. While it does not connect to the internet all data is currently just stored as text files on your machine. This program was written mostly as an interesting hobby project and at this time has not been security tested or intended for use by anyone other than myself. 
## TODO
- Add database functionality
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
At this point in time there is no script set up to implement and install the required MariaDB. Once that is installed update the required fields in .env inside the parent directory for the database.
As the program is currently written everything is saved as JSON in the documents directory. Inside the .env file make sure you update a location for MEDICATION_PATH, NOTES_PATH, and VITALS_PATH. They all expect to have strings of the path to the folds you are going to use. By default file paths should be documents/medicationlist.json, documents/notes/, and documents/vitals.json respectively. 
The default for the mariadb is:
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=myhealth_user 
DB_PASSWORD=NetworkHealth2026
DB_NAME=myhealth

