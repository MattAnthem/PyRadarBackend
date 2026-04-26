
cd ..
#Activate the virtual environment and run the application
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
venv\Scripts\Activate.ps1
cd PyRadarBackend
$env:ENV="dev"; python run.py