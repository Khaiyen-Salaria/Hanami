## What is Hanami CRM?

**CRM means customer relationship management.** Hanami CRM is a self-hosted business management workspace for freelance web developers and small studios. It connects the client relationship to the work: inquiries, project delivery, commercial records, communication, and ongoing support.

You install the application on your own computer or server and use it in a web browser. This public website explains the product; your installed workspace is a separate application with its own administrator sign-in.

## System requirements

| Component | What you need |
| --- | --- |
| Python | **Python 3.12**, the version documented and validated by the repository. The installation guide installs this version explicitly. |
| Operating system | Linux or macOS for the web application and scheduler. On Windows, use **WSL 2 with Ubuntu** for the complete workflow. |
| Browser | A current desktop or mobile browser for the web interface. The browser connects to the computer running Hanami. |
| Database | SQLite, accessed through Python and SQLAlchemy. No separate database server is required for the default setup. |
| Installation tools | Git and internet access to download the source and dependencies. The website guide uses uv to obtain Python 3.12 without replacing your system Python. |
| Storage | A writable local disk for the database, uploaded files, generated exports, and backups. Keep room for growth and separate backup copies. |
| Processes | One web process and one separate scheduler for each application instance. Scheduled work needs the scheduler and its host to remain running. |
| Network | Local HTTP for evaluation. Persistent hosting needs HTTPS, a production web server, and a reverse proxy. Live email needs access to your SMTP provider. |

**Hardware sizing has not been benchmarked.** The repository does not publish a verified minimum CPU, RAM, disk size, or concurrent-user capacity. Evaluate a representative workload on your intended host, including PDFs, uploads, and backups. SQLite is intended for one application instance with modest write concurrency.

Node.js, Docker, a GPU, and a separate database service are not required by the documented default installation. There is no official Docker setup in this repository.

## What is included after installation?

These capabilities are included in the source application. Business information starts with what you enter; fictional sample records are an optional development step.

| Area | Included capabilities | What you still provide |
| --- | --- | --- |
| Leads and clients | Leads, inquiries, contacts, qualification, conversion, client history, and archival | Your actual clients, contact details, and reviewed qualification decisions |
| Project management | Projects, tasks, dependencies, milestones, calendar, scope estimates, and change requests | Deliverables, dates, estimates, priorities, and acceptance criteria |
| Website lifecycle | Fourteen stages from acquisition through maintenance, with checklists, approvals, and completion checks | Client decisions, evidence, and your deliberate stage-completion actions |
| Proposals and contracts | Proposal versions, contract records, templates, and PDF exports | Reviewed terms and evidence of acceptance or contract execution |
| Invoices and money records | Invoices, payment reports, independent payment verification, expenses, and operational summaries | External payment collection, banking records, and verification evidence |
| Design and quality assurance | Design submissions, revisions, approval records, test cases, executions, and defects | The designs, testing work, results, and approval of the actual version |
| Launch and handover | Launch plans, authorization, deployment evidence, handover records, and training decisions | Your hosting/deployment tools, production checks, account transfers, and training |
| Communication | Editable email templates, drafts, approval, queueing, simulated/live outcomes, and document records | SMTP credentials and configuration for live email; explicit draft approval |
| Maintenance and support | Agreements, renewal details, maintenance tasks, and support tickets | Your service terms and the actual support work |
| Dashboard and reporting | Search, notifications, calendar, analytics, and CSV exports where supported | Enough recorded activity for meaningful summaries |
| Operations | Migrations, administrator CLI, backup/restore, data export, and limited contact anonymization | Host security, updates, offsite backups, recovery practice, and retention decisions |

Read the [user guide](../learn/user-guide.html) for the actual workflows and the [repository README](../learn/readme.html) for the complete project overview and screenshots.

## Included software, separate services

Hanami **records** business and delivery decisions. It does not replace every external service used to run a freelance business.

| Need | Current boundary |
| --- | --- |
| Client portal or granular team permissions | Not included. Access is administrator-only; every active administrator has full business-record access. |
| Card or bank payments | Not processed by Hanami. Record and verify payments from your chosen provider. |
| Electronic signatures | Not collected as an e-signature service. Store evidence of execution from your existing process. |
| Deploying a client website | Not executed by Hanami. Record the deployment you perform through your hosting tools. |
| Accounting or tax filings | Operational financial records are included; a full accounting or tax system is not. |
| Production hosting and domains | Not provisioned automatically. Arrange the server, domain, HTTPS, and supervision yourself. |
| Live email account | Not supplied. Default sending is simulated until both test-mode settings are disabled and SMTP is configured. |
| Inbound mailbox synchronization | Not a full email inbox. The documented workflow is outbound draft, review, queue, and delivery tracking. |

## PDF documents and language coverage

ReportLab generates PDFs without a system HTML renderer. The current document exporter looks for DejaVu Sans at `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` and otherwise uses its default fonts. Ubuntu/Debian's `fonts-dejavu-core` package can supply that path. Other distributions and macOS may install fonts elsewhere; installing a font alone does not change this hard-coded lookup. Test representative names, symbols, and languages in your exported documents before relying on their character coverage.

## What changes between a demo and a production workspace?

1. **Evaluation:** localhost, an administrator you create, test-mode email, and an optional fresh database containing fictional demo data.
2. **Your own workspace:** your business identity, timezone, currency, clients, projects, and reviewed templates. Leave demo data in a separate instance.
3. **Persistent hosting:** Waitress behind HTTPS, stable secrets, private data storage, exactly one supervised scheduler, and tested backup/recovery.
4. **Live communication:** configure SMTP, turn off both test modes deliberately, and verify one message to your own address before sending to clients.

Start with [installation](../installation.html), then follow [deployment and operations](../learn/operations.html). The [validation record](../learn/validation.html) distinguishes recorded tests from integrations that have not been verified.
