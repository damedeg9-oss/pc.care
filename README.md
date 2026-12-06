# PC Care

PC Care is a desktop application for managing computer maintenance.

## Run

Use Python with Tkinter available. Configure the login credentials in the
environment before starting the login window:

```powershell
$env:PC_CARE_USERNAME = "your-username"
$env:PC_CARE_PASSWORD = "your-strong-password"
python login.py
```

The login is disabled when either environment variable is missing. Do not
hard-code real credentials in the source.
