## Before you start

This guide sets up a **new local Hanami workspace** with the web application and scheduler. Use Python **3.12**, as documented by the repository. You will create your own administrator account; no client records or live email account are preconfigured. Review the [system requirements](../requirements.html#system-requirements) first.

The OS-specific commands below prepare Git and the Python installer. The remaining Hanami steps are shared by Linux, macOS, and the Ubuntu shell inside Windows WSL. Run them as your normal user. Use elevated privileges only where an OS preparation step explicitly shows `sudo` or asks for an Administrator terminal.

<div class="callout" markdown="1">
**Already have a workspace?** Follow the [update and backup guidance](../learn/first-run.html#update-an-existing-installation) instead of copying a new environment file or seeding demo records over existing data.
</div>

## 1. Prepare your operating system {#prepare}

<div id="install-selector" class="install-selector" hidden>
  <div><label for="install-os">Operating system</label><select id="install-os"><option value="linux">Linux</option><option value="macos">macOS</option><option value="windows">Windows · WSL 2</option></select></div>
  <div id="distro-field"><label for="install-distro">Linux distribution</label><select id="install-distro"><option value="ubuntu">Ubuntu / Debian / Linux Mint</option><option value="fedora">Fedora</option><option value="arch">Arch / EndeavourOS / Manjaro</option><option value="opensuse">openSUSE</option></select></div>
  <p id="install-selection-status" role="status">Choose your system to see the matching preparation steps.</p>
</div>

<noscript><p>JavaScript is off. All OS preparation sections are shown below. Complete the section for your system, then continue to step 2.</p></noscript>

<section class="platform-panel" data-install-platform="linux" data-install-distro="ubuntu" markdown="1">
### Ubuntu, Debian, or Linux Mint {#ubuntu}

**Terminal: Bash on Linux.** Install Git, curl, and the certificate bundle. The optional DejaVu package supports the document exporter's expected font path.

```bash
sudo apt update
sudo apt install git curl ca-certificates fonts-dejavu-core
```

Different distribution releases ship different Python versions. Step 2 uses uv to install Python 3.12 explicitly; you do not need to replace your distribution's Python or add a third-party Python package repository.
</section>

<section class="platform-panel" data-install-platform="linux" data-install-distro="fedora" markdown="1">
### Fedora {#fedora}

**Terminal: Bash on Linux.** Prepare the download tools, then continue to the shared Python step.

```bash
sudo dnf install git curl ca-certificates
```

Use the managed Python 3.12 environment below even if Fedora's default Python is newer. PDF character coverage can depend on the font location; see the [PDF notes](../requirements.html#pdf-documents-and-language-coverage).
</section>

<section class="platform-panel" data-install-platform="linux" data-install-distro="arch" markdown="1">
### Arch, EndeavourOS, or Manjaro {#arch}

**Terminal: Bash on Linux.** The command below also performs a full system update; review the proposed package changes. Arch-based systems should avoid partial upgrades.

```bash
sudo pacman -Syu --needed git curl ca-certificates
```

The rolling system Python may differ from Hanami's documented version. Use Python 3.12 in the isolated environment below. See the [PDF font-location notes](../requirements.html#pdf-documents-and-language-coverage) if you need extended characters in documents.
</section>

<section class="platform-panel" data-install-platform="linux" data-install-distro="opensuse" markdown="1">
### openSUSE {#opensuse}

**Terminal: Bash on Linux.** Install Git and the download prerequisites using zypper.

```bash
sudo zypper refresh
sudo zypper install git curl ca-certificates
```

Continue with the explicit Python 3.12 environment below. See the [PDF font-location notes](../requirements.html#pdf-documents-and-language-coverage) before relying on extended character coverage in exports.
</section>

<section class="platform-panel" data-install-platform="macos" markdown="1">
### macOS {#macos}

**Terminal: Terminal.app, using zsh or Bash.** If Git is not installed, install [Apple's Command Line Tools](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools/):

```bash
xcode-select --install
```

Complete the installer dialog before continuing. If the tools are already installed, skip that command. Verify Git:

```bash
git --version
```

macOS includes curl. The next step uses uv to select Python 3.12. If you already use Homebrew, `brew install uv` is an alternative to the standalone uv installer in step 2. Use just one uv installation method. Apple Silicon and Intel installations depend on compatible Python/dependency builds; this guide is not a claim of a separate Hanami validation run on each Mac architecture.
</section>

<section class="platform-panel" data-install-platform="windows" markdown="1">
### Windows with WSL 2 {#windows}

**First terminal: PowerShell as Administrator.** Microsoft's current one-command WSL setup requires Windows 11 or Windows 10 version 2004 / build 19041 or later. Follow your organization's device policy if virtualization or installation is managed.

```powershell
wsl --install -d Ubuntu
```

Restart Windows when prompted. Open **Ubuntu** from the Start menu and complete creation of your Linux username and password. If WSL is already installed, use `wsl --list --verbose` to inspect it and `wsl --list --online` to see available distributions. Microsoft documents [WSL installation and troubleshooting](https://learn.microsoft.com/en-us/windows/wsl/install).

**Now switch to the Ubuntu terminal.** Every remaining command in this guide runs inside Ubuntu, not PowerShell. Install the Linux prerequisites:

```bash
sudo apt update
sudo apt install git curl ca-certificates fonts-dejavu-core
```

Use the Linux home directory for the checkout, as shown in step 3. After the web server starts, open `http://localhost:5000` in your Windows browser. If localhost forwarding is unavailable on your setup, check Microsoft's [WSL networking guide](https://learn.microsoft.com/en-us/windows/wsl/networking).

**Why WSL?** The scheduler imports POSIX `fcntl` file locking, which native Windows Python does not provide. Native PowerShell can run the web application, but that alone does not provide the full scheduled automation and email-queue workflow. This guide uses WSL so those features can run together. Windows sleep, shutdown, or a stopped WSL instance also stops scheduled work.
</section>

## 2. Install Python 3.12 {#python}

**Terminal: Linux, macOS, or Ubuntu inside WSL.** Skip the uv installer if `uv --version` already works. The standalone installer below comes from Astral; its [installation documentation](https://docs.astral.sh/uv/getting-started/installation/) also offers package-manager and downloadable-binary alternatives.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
```

Then install the documented Python version:

```bash
uv --version
uv python install 3.12
```

If uv is not found after installation, open a new terminal or use the environment-file path printed by its installer. uv provides a managed Python distribution and leaves your OS Python in place. See its [Python installation guide](https://docs.astral.sh/uv/guides/install-python/).

## 3. Get Hanami and install its dependencies {#dependencies}

These commands create `Hanami` in your home folder. If that folder already exists, use your existing checkout or choose a separate empty location; do not overwrite an established workspace.

```bash
cd ~
git clone https://github.com/Khaiyen-Salaria/Hanami.git
cd Hanami
uv venv --python 3.12 --seed .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
python -m pip check
```

Confirm that `python --version` reports **3.12.x**. `requirements.txt` installs the runtime features, including Flask, the scheduler library, PDF generation, and Waitress. For contribution work, install `requirements-dev.txt` instead to also get the project's test and lint tools. You do not need Node.js to run Hanami.

## 4. Configure your environment {#configuration}

From the repository root, with the virtual environment active:

```bash
cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Open `.env` in your text editor. Paste the generated value after `SECRET_KEY=` and save the file. Keep the key and this file private. Do not use an example key from a website or replace it on every restart.

| Setting | For this local installation |
| --- | --- |
| `APP_ENV` | Keep `development` while evaluating locally. |
| `SECRET_KEY` | Set the generated value from the command above. |
| `DATABASE_URL` | Keep `sqlite:///webdev_crm.sqlite3` unless intentionally using a separate database. |
| `BUSINESS_TIMEZONE` | Review `Asia/Manila`; set the appropriate IANA timezone for your business. |
| `DEFAULT_CURRENCY` | Review `PHP` and set your intended project currency. |
| `SESSION_COOKIE_SECURE` | Keep `false` for local HTTP. Production HTTPS requires `true`. |
| `EMAIL_TEST_MODE` | Keep `true` for evaluation. No real email is sent in test mode. |
| `AUTOMATIONS_PAUSED` | The example uses `false`. Scheduled work still requires the separate scheduler process. |

SMTP credentials are optional for this local test-mode installation. See [live email configuration](../learn/operations.html#email-test-procedure) when you choose to enable real sending.

## 5. Initialize the database and create your account {#account}

```bash
flask --app run:create_app db upgrade
flask --app run:create_app seed-templates
flask --app run:create_app create-admin --email you@example.com --name "Your Name"
```

Replace the email and name with your own. The administrator command prompts for a password of at least **12 characters**. There is no default account or shared login. Schema migrations and templates do not create your actual client records.

## 6. Optional: explore fictional demo data {#demo}

Only on a **fresh development database**, after creating the administrator:

```bash
flask --app run:create_app seed-demo
```

The demo labels its records as fictional and keeps email in test mode. Skip this step for a clean business workspace. Never seed a database containing real client records; use a separate instance for evaluation. This is a one-time optional setup step, not a normal startup command.

## 7. Start the web application {#web}

**Terminal 1**, from `~/Hanami`, with `.venv` active:

```bash
flask --app run:create_app run --host 127.0.0.1 --port 5000
```

Leave this terminal open. Visit **http://127.0.0.1:5000** and sign in with the account you created. In Windows WSL, use **http://localhost:5000** from the Windows browser. This Flask server is for local use; persistent hosting uses the production setup below.

## 8. Start the scheduler {#scheduler}

Open **Terminal 2** in the same OS environment as Terminal 1. On Windows, open a second **Ubuntu** terminal.

```bash
cd ~/Hanami
source .venv/bin/activate
python -m scheduler
```

Run **exactly one scheduler per instance/database**. It uses the same `.env` and database as the web app. Keep both terminals open while testing scheduled jobs. The web app does not launch the scheduler automatically, and scheduled work cannot execute while the process or host is stopped.

## 9. Verify the installation {#verify}

- Sign in and open the dashboard, a client page, project board, and calendar.
- Confirm your timezone, currency, business details, and template content.
- Generate and inspect a PDF, especially names and currency symbols.
- Review and approve a harmless draft to yourself in test mode; queue it and confirm a **simulated** outcome while the scheduler runs.
- In another terminal, `curl http://127.0.0.1:5000/health` should return a JSON object with `"status": "ok"`. This checks the web application/database, not the scheduler or real SMTP delivery.

Continue with [your first workspace](../learn/first-run.html) and the [user guide](../learn/user-guide.html). The [feature overview](../requirements.html#what-is-included-after-installation) explains what is included and what you still configure.

## Moving to persistent hosting {#production}

Before exposing Hanami beyond localhost, follow [deployment and operations](../learn/operations.html). Use Waitress behind an HTTPS reverse proxy, configure production secrets/cookies, supervise the web and scheduler processes separately, and test backup/restore. A domain, server, SMTP account, payment service, and client-website deployment are not provisioned by installation.

## Installation troubleshooting {#troubleshooting}

| Symptom | What to check |
| --- | --- |
| `uv` is not found | Open a new terminal or source the environment file named by the uv installer. |
| Python is not 3.12 | Activate `~/Hanami/.venv`. Verify that this environment was created using `--python 3.12`. |
| `flask` or a package is missing | Activate the environment and rerun `python -m pip install -r requirements.txt`, then `python -m pip check`. |
| Package installation cannot reach the internet | Check your connection, proxy, and certificate configuration. Do not disable certificate validation. |
| `fcntl` is missing on Windows | The scheduler is running in native Windows Python. Use the Ubuntu environment in WSL. |
| Missing database tables | Run `flask --app run:create_app db upgrade` from the same checkout/environment as the web server. |
| Email stays queued | Start the one scheduler for this database, check automation settings, and confirm draft approval. |
| The email result says simulated | That is expected during evaluation. Live delivery needs both test-mode settings disabled and working SMTP. |
| Another scheduler owns the instance | Check for an already running scheduler; use a single worker rather than launching duplicates. |
| Port 5000 is in use | Stop the conflicting local process or start Flask with an unused port such as `--port 5001`, then use that port in the browser and health check. |
| A PDF is missing characters | Check the [exporter's font-location limitation](../requirements.html#pdf-documents-and-language-coverage). |

The installation instructions are assembled from Hanami's documented commands and official platform/tool documentation. They are not a claim that every listed OS release has been independently tested. The [validation record](../learn/validation.html) states the project's recorded test environment and integration limits.
