# Easy Radar – Data Visualization & Manipulation (Backend APIs)

Simple platform for radar data visualization and manipulation.

---
## Create a virtual environment 
After cloning the project from this repository, create the `venv` in the same folder as the project by running the python command:

```python
   python -m venv venv
```
Your folder should look to something like:

```text
   your_folder/
   |
   ├── venv
   └── PyRadarBackend
```

---

## Install dependencies
Get inside the application folder then:
```python
   pip install -r requirements.txt
```

---

## Application setup

### 1. Environment variables

Create a file in projects root :

- `.env.dev` for development  
- `.env.prod` for production  

---

### Configuration example `.env`

```env
APP_NAME=Prad
ENV=dev
DEBUG=True
APP_PORT=5000
HOST=0.0.0.0
```
## Run the application

### Dev mode (Linux/Mac)

```bash
   ENV:dev python run.py
```
Or

```bash
   chmod +x run_dev.sh
```

### Dev mode (Windows/Powershell)

```PowerShell
   $env:ENV="dev"; python run.py
```
Or

```PowerShell
   ./run_dev.ps1
```