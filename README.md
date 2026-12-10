# Automated Error Email Sender

A Python demonstration that counts repeated error codes, builds an **Automated Error Report**, and emails the report using **your own Gmail account**.

The original sample errors, counting logic, report format, subject, recipient prompt, and Gmail SMTP delivery are preserved. Personal email addresses, passwords, and saved notebook outputs have been removed. Credentials now come from your own input or environment, with hidden password entry.

## What it does

Each run:

1. Counts the error codes in the `logs` list.
2. Prints the counts and formatted report.
3. Asks for your sender address, recipient address, and app password.
4. Sends one email with the subject `Automated Error Report`.

The included demonstration produces:

```text
Automated Error Report

ERROR_404: 2
ERROR_500: 3
ERROR_403: 1
ERROR_501: 4
```

This is a sample-list reporting script. It does not watch an application, detect live exceptions, read a log file, run on a schedule, or retry automatically.

## Requirements

- Python 3.10 or newer.
- Your own Gmail account with a supported app password.
- Network access to Gmail's SMTP service.

Only Python's standard library is used; no `pip install` step is needed.

## Set up your own account

1. Follow Google's instructions to create an [app password](https://support.google.com/accounts/answer/185833?hl=en) for your own account. This requires 2-Step Verification; some account configurations and managed accounts may not offer app passwords. Check with your administrator if applicable.
2. Keep that app password private. Enter it at the hidden prompt when running the script; do not paste it into the Python file or README. Do not use your normal Google account password.
3. Choose the recipient who should receive the report. The repository contains no preset recipient.

The script retains the original Gmail SMTP configuration: `smtp.gmail.com`, port `587`, with STARTTLS and certificate verification. See [Gmail's SMTP settings](https://support.google.com/mail/answer/7104828?hl=en). OAuth sign-in is not implemented.

## Download and run

Choose **Code → Download ZIP**, extract it, and open a terminal in the extracted folder. Or clone the repository:

```sh
git clone https://github.com/hashwanthreddy2-ux/Automated-Error-Email-Sender.git
cd Automated-Error-Email-Sender
```

Run in a normal terminal so hidden password entry works:

```sh
python error_email_sender.py
```

Use `python3` or `py` if that is your Python command. Enter **your own** sender Gmail address, the intended recipient's address, and your app password. The password is not displayed or saved by the script.

**Running this script sends a real email after you provide those details.** It keeps the original send-on-run behavior and has no preview-only switch or extra send confirmation. To verify the project without sending anything, run the tests below.

## Use your own error codes

Edit the `logs` list in `error_email_sender.py`. For example:

```python
logs = ["ERROR_404", "ERROR_500", "ERROR_404"]
```

The counting function handles repeated strings and keeps the order in which error codes first appear. Use error codes or sanitized messages; do not place customer data, passwords, tokens, or private logs in a public source file. Adding live application or log-file integration would be a separate extension.

## Optional environment settings

| Variable | Purpose | If absent |
| --- | --- | --- |
| `SMTP_SENDER` | Your sender Gmail address | Asked interactively |
| `SMTP_PASSWORD` | Your own Gmail app password | Asked at a hidden prompt |

`.env.example` lists these variable names with empty values. **The script does not automatically read `.env` files.** Use your terminal's environment or a protected secret store if you choose this option. The recipient is still requested interactively on every run, preserving the original workflow; this version is not fully unattended.

## Tests without sending email

```sh
python -m unittest discover -s tests -v
```

The tests verify the original sample counts, empty input, exact report content, use of user-supplied credentials, and invalid-recipient handling. The SMTP server is simulated, so no real email is sent and no account credentials are required.

## Changes made for public sharing

- Removed the author's email and app password from the code.
- Excluded the original notebook, saved cell outputs, and private local files.
- Added hidden credential prompts and optional environment settings.
- Added an import guard so importing `count_errors` does not send email.
- Added basic address checks, a connection timeout, verified TLS, automatic connection cleanup, and errors that do not print SMTP credentials.
- Preserved the original demonstration input, counting and reporting behavior, email subject, recipient prompt, and Gmail server.

The project does not write credentials or reports to disk. Local `.env` files, notebooks, logs, and generated Python files are ignored by Git. Always review your staged changes before sharing; ignore rules do not protect data embedded in tracked source files.

## Troubleshooting

- **Authentication failed:** check your own Gmail address and app password, account eligibility, and administrator restrictions.
- **Connection failed:** check your network and access to `smtp.gmail.com:587`.
- **No email in the inbox:** check spam and Gmail limits. The success message means the SMTP server accepted the message, not that inbox delivery is guaranteed.
- **A send attempt failed:** check whether the message arrived before retrying, to avoid duplicate reports.

## Files

```text
error_email_sender.py           Original reporting workflow, sanitized
tests/test_error_email_sender.py
.env.example                    Empty environment-setting reference
.gitignore                      Private and generated file exclusions
README.md
```
