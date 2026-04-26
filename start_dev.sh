#!/bin/bash

#activate the virtual environment
cd ..
source venv/bin/activate
#get inside the project folder
cd PyRadarBackend
#define the environment variable
export ENV=dev
#run the server
python run.py