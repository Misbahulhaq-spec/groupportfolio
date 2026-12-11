# Muhammad Salman — Azure Flask Portfolio Lab

This project is a starter Flask website prepared for deployment to **Azure App Service (Linux, Python 3.12)** through **GitHub Actions**.

## 1. Project structure

```text
Muhammad_Salman_AzureFlaskLab/
├── .github/
│   └── workflows/
│       └── azure-deploy.yml
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── index.html
├── .env.example
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## 2. Run locally on Windows

Open this folder in Visual Studio Code. Open **Terminal → New Terminal**, then run:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, use Command Prompt and run:

```bat
.venv\Scripts\activate.bat
```

Open <http://127.0.0.1:5000> in your browser. The health endpoint is <http://127.0.0.1:5000/health>.

## 3. Create the GitHub repository

Create an empty GitHub repository (do not initialize it with a README, license, or .gitignore if you plan to push this existing folder). In the VS Code terminal, from this project folder:

```powershell
git init
git branch -M main
git add .
git commit -m "Initial Muhammad Salman Flask portfolio"
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with the HTTPS URL of the repository you actually created.

## 4. Create the Azure Web App

Create an Azure App Service Web App with these settings:

- Publish: Code
- Runtime stack: Python 3.12 (if offered)
- Operating system: Linux
- Region: a region available to your subscription
- Pricing: review the displayed price; select a free tier only if Azure offers it for this configuration and your subscription

Choose a globally unique Web App name. The example below is `muhammadsalmanportfolio`; if Azure says it is unavailable, choose another name.

## 5. Configure Azure App Service

In the Web App, add this application setting:

| Name | Value |
|---|---|
| `SCM_DO_BUILD_DURING_DEPLOYMENT` | `1` |

Set the Linux startup command to:

```bash
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

Save the configuration. Azure's build process should install packages from `requirements.txt`.

## 6. Configure GitHub authentication secret

The workflow expects a repository Actions secret named exactly:

`AZURE_CREDENTIALS`

Its value must be the complete JSON credentials object for an Azure service principal, with these fields:

```json
{
  "clientId": "APPLICATION-CLIENT-ID",
  "clientSecret": "CLIENT-SECRET-VALUE",
  "subscriptionId": "AZURE-SUBSCRIPTION-ID",
  "tenantId": "MICROSOFT-ENTRA-TENANT-ID"
}
```

Use your real values in GitHub's secret form only. Never commit this JSON, put it in a source file, or share the client secret in chat. Prefer OpenID Connect (OIDC) federation for production deployments to avoid storing a long-lived client secret.

The service principal needs sufficient permission to deploy to the specific Web App. Assign the narrowest role that supports your deployment process at the Web App scope. Role assignment may require an administrator.

## 7. IMPORTANT: Update the Web App name in the workflow

Open `.github/workflows/azure-deploy.yml` and change:

```yaml
AZURE_WEBAPP_NAME: muhammadsalmanportfolio
```

to the exact name of the Azure Web App you actually created. Save the file.

## 8. Push the workflow and deploy

After configuring Azure and adding the GitHub secret:

```powershell
git add .
git commit -m "Configure Azure deployment workflow"
git push origin main
```

In GitHub, open the repository's **Actions** tab, select the workflow run, and inspect the job logs. A green check means the workflow completed; then test the Web App's default `https://YOUR-WEB-APP-NAME.azurewebsites.net` domain.

## 9. Update the site later

Edit `templates/index.html` or the CSS, save, then run:

```powershell
git add .
git commit -m "Update portfolio homepage"
git push origin main
```

A push to `main` triggers the workflow automatically.

## Troubleshooting notes

- **Workflow does not appear:** confirm the file is at `.github/workflows/azure-deploy.yml` on the `main` branch.
- **Azure login fails:** verify the `AZURE_CREDENTIALS` secret is valid JSON and its IDs and secret value are correct.
- **Authorization fails:** verify the service principal has the required role at the Web App scope.
- **App does not start:** confirm the startup command is `gunicorn --bind=0.0.0.0 --timeout 600 app:app` and `gunicorn` is in `requirements.txt`.
- **Dependencies are missing:** verify `SCM_DO_BUILD_DURING_DEPLOYMENT=1` and inspect deployment/build logs.
- **Web App name differs:** update `AZURE_WEBAPP_NAME` in the workflow to match the exact Azure Web App name.

Do not put Azure credentials, passwords, or secret values in this repository.
