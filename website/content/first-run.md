## Your first sign-in

Open `http://127.0.0.1:5000` on the computer running Hanami and use the administrator account created during installation. There is no shared default password. A phone's `localhost` points to that phone, not your computer; remote access requires a deliberately configured host address and HTTPS deployment.

## Set the business context

Review your business details in Settings and the environment configuration. The example defaults to the **Asia/Manila** display timezone and **PHP** currency. Review email sender details, templates, automation preferences, and document wording before using real client information.

## Choose a clean start or a demo

A new installation has its schema and seeded templates, not your clients or a preconfigured live business. Optional `seed-demo` data is fictional, labeled, and intended only for a fresh development database. Do not mix it into an existing real workspace. Keep a separate installation/database for evaluation.

## Follow one small workflow

1. Record a lead and review its qualification and follow-up information.
2. Deliberately convert the lead to a client.
3. Create a project and inspect its fourteen stages.
4. Add a small scope item, milestone, and task; inspect the task board and calendar.
5. Review one document template and generate a PDF.
6. Create an email draft to yourself, review it, approve it, and queue it in **test mode**.
7. Keep the scheduler running and check that the outcome is explicitly simulated.

This verifies the shape of the workflow without claiming real payment collection, email delivery, or website deployment. Continue with the [user guide](../learn/user-guide.html).

## Confirm both processes are running

The web server serves the interface. The separate scheduler processes scheduled jobs and approved queues. Closing its terminal, shutting down the host, or pausing automations stops scheduled processing. The interface can still load while the scheduler is off.

For local use, run each process in its own terminal from the same repository and virtual environment. For persistent operation, follow the [process supervision instructions](../learn/operations.html#scheduler-process).

## Prepare for real client work

- Review the [included features and service boundaries](../requirements.html#included-software-separate-services).
- Confirm that PDF exports render your actual business characters correctly.
- Create a backup and restore it into a separate instance before relying on the backup process.
- Review live email setup and verify actual mailbox receipt when you choose to enable SMTP.
- Use the production guide before making the workspace accessible beyond your local machine.

## Stop and restart locally

Use **Ctrl+C** in each local terminal to stop the web server and scheduler. This stops the processes; it does not erase the database. To resume, reactivate the same environment in each terminal and restart the same commands. Do not rerun demo seeding as a restart step.

## Update an existing installation

Review the release notes, back up the existing instance, and stop the web and scheduler processes. Update the source to the reviewed release, install its requirements in the same virtual environment, and run `flask --app run:create_app db upgrade`. Restart both processes and verify representative records and pending email queues. Never overwrite your `.env` with a fresh example during an update. The [operations guide](../learn/operations.html) covers migration and recovery details.
