## Billdesk C Python Client

BillDesk PG client written in Python

## Prerequisite

# Steps for Setup on windows :- 

1. Download and Install Python (https://www.python.org/downloads/)(It should be **>= 3.8.0**)
2. Verify the python version on command prompt by using command **python -V**.
3. Verify the pip version on command prompt by using command **pip -V**.
4. Install Packaging tool for Python(Pipenv) through command **pip install pipenv**
5. This project is successfully tested on Python Version 3.10.5
   
# Steps for Setup on Linux(Ubuntu):- 

1. Open terminal and run the following commands:- 
   1. sudo apt install python3.8
   2. sudo apt install python3-pip
   3. pip install pipenv
   4. sudo apt install pipenv
2. Verify the python version on terminal through command **python -V** it should be **>= 3.8.0**.
3. Verify the pip version on terminal through command **pip -V**.
4. This project is successfully tested on Python Version 3.8.10

## Configuration

1. Create a new JSON file named config.json in the config folder & copy the content of the config-sample.json file into the newly created config.json file. 
2. Change the value of ClientID, MerchantID & SecretKey with your values in the config.json file. 
3. Change the python_version in the Pipfile as per the installed version on your machine.
   
## Running the code

# Steps for run the code :- 

1. Open command prompt(cmd) in case of windows Or Open terminal in case of Linux.
2. Goto the project directory where you have unzipped the project and execute the following commands:-
   1. pipenv clean
   2. pipenv update
   3. pipenv shell
   4. python BillDeskHMACClient.py  

