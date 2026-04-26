# Easy Radar – Data Visualization & Manipulation (Backend APIs)

Simple platform for radar data visualization and manipulation.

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