# Automated Error Email Sender

Count repeated error codes and email a short report from **your own Gmail account**. The original sample errors, counting logic, report text, subject, recipient prompt, and Gmail delivery behavior are preserved. You supply your own email address and app password.

The script reports on the sample `logs` list. It does not automatically monitor an application or read live log files.

## 1. Download the project

1. Install a currently supported Python 3 release from [python.org](https://www.python.org/downloads/) if you do not already have it. This project has been tested with Python 3.14.
2. On this repository's page, select **Code → Download ZIP**.
3. Extract the ZIP. Open a terminal in the folder containing `error_email_sender.py`. On Windows 11, right-click an empty area inside that folder and choose **Open in Terminal**.

Check Python:

```sh
python --version
```

If needed, use `py` on Windows or `python3` on macOS/Linux instead of `python`. No extra Python packages are needed.

## 2. Create your own Gmail app password

An **app password** lets this script send through your account. Use it instead of your normal Gmail password.

1. Sign in to the Google account you want to send from.
2. [Turn on 2-Step Verification](https://support.google.com/accounts/answer/185839?hl=en) under **Security & sign-in** in your Google Account.
3. Open [Google App Passwords](https://myaccount.google.com/apppasswords). Create one for this script, using a name you recognize if asked.
4. Copy the generated 16-character password. Enter it at the script's hidden password prompt, without display spaces.

**Lost it?** Google only shows it once. Create a new one and remove the unused old one. **Option missing?** Some managed accounts, security-key-only setups, and Advanced Protection accounts cannot use app passwords. See [Google's app-password help](https://support.google.com/accounts/answer/185833?hl=en).

Keep the password private. Never put it in a source file, README, screenshot, issue, or chat. This script has no Google sign-in/OAuth flow; do not disable account security to make it work.

## 3. Run the report

```sh
python error_email_sender.py
```

The script first prints the report, then asks for:

| Prompt | What you enter |
| --- | --- |
| Your sender Gmail address | Your own Gmail address, matching the account used in step 2 |
| Enter recipient email | The person to receive the report; use your own address for a first test |
| Your Gmail app password | The app password created in step 2 |

At the password prompt, **no letters or dots appear while you type or paste**. Use a regular terminal, enter the password, and press Enter. This is normal; the script does not save it.

**The script sends a real email after these details are entered.** It preserves the original send-on-run behavior, with no extra confirmation or preview-only switch. To check it without sending email, use the tests below.

The email subject is `Automated Error Report`. The included sample produces this message:

```text
Automated Error Report

ERROR_404: 2
ERROR_500: 3
ERROR_403: 1
ERROR_501: 4
```

The Gmail connection settings are already included: `smtp.gmail.com`, port `587`, and encrypted STARTTLS with certificate verification. See [Gmail's SMTP reference](https://support.google.com/mail/answer/7104828?hl=en). Check the recipient's inbox and spam folder; the success message means the server accepted the email, not that inbox delivery is guaranteed.

## Use your own error codes

Edit the `logs` list in `error_email_sender.py`. For example:

```python
logs = ["ERROR_404", "ERROR_500", "ERROR_404"]
```

That list produces two `ERROR_404` entries and one `ERROR_500`. The report keeps the order in which each code first appeared. Use sanitized error codes, not passwords, tokens, customer information, or private logs.

The program sends one report each time you run it. It does not schedule runs, monitor live errors, or retry automatically.

## Common questions

- **Do I enter my normal Gmail password?** No. Use the app password from step 2. A one-time verification code is not an app password either.
- **Authentication failed:** the sender address and app password must belong to the same account. If you changed your Google password, create a new app password; Google revokes existing ones after a password change.
- **App passwords is missing:** check the direct link and restrictions in step 2. Managed accounts may require help from an administrator.
- **The password prompt looks empty:** hidden entry is expected. Type or paste the app password and press Enter in a regular terminal.
- **Connection failed:** check your network and access to Gmail on port `587`.
- **No email arrived:** check spam and account sending limits. Check delivery before retrying to avoid duplicates.

## Optional: supply your account through environment variables

You can skip this section and use the prompts above. Environment variables are settings passed to the program by your terminal or service.

| Variable | What it contains | If not set |
| --- | --- | --- |
| `SMTP_SENDER` | Your Gmail address | Asked interactively |
| `SMTP_PASSWORD` | Your own Gmail app password | Asked at a hidden prompt |

`.env.example` lists the variable names with empty values. **The script does not load `.env` files automatically.** Use your terminal's environment or a protected secret store. The recipient is still requested each time, so this version is not fully unattended.

## Tests without sending email

```sh
python -m unittest discover -s tests -v
```

The tests simulate the mail server. They check the original sample counts, empty input, exact email report, user-supplied credentials, and invalid-recipient handling. No account or app password is needed, and no real email is sent.

## Files and privacy

- `error_email_sender.py` — the original reporting workflow with personal credentials removed.
- `tests/` — tests that send no email.
- `.env.example` — empty configuration reference.
- `.gitignore` — excludes local secrets, notebooks, logs, and generated files.

The author's email, password, private notebook, and saved outputs are not included. For public sharing, the script also gained hidden credential prompts, basic address checks, a connection timeout, verified TLS, automatic connection cleanup, and error messages that do not print credentials. Importing it does not send email.

Keep your own credentials outside source files. Review staged changes before sharing: `.gitignore` cannot protect secrets pasted into tracked code or a README.
