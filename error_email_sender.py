"""Count the original sample errors and email the report using your own account."""
import getpass
import os
import smtplib
import ssl
from email.mime.text import MIMEText


def count_errors(logs):
    error_counts = {}
    for error in logs:
        error_counts[error] = error_counts.get(error, 0) + 1
    return error_counts


# Original demonstration input and insertion order are preserved.
logs = ["ERROR_404", "ERROR_500", "ERROR_404", "ERROR_403", "ERROR_500", "ERROR_500", "ERROR_501", "ERROR_501", "ERROR_501", "ERROR_501"]


def main():
    result = count_errors(logs)
    print(result)

    message = "Automated Error Report\n\n"
    for error, count in result.items():
        message += f"{error}: {count}\n"
    print(message)

    # No personal email or credential is stored in the public source.
    sender_email = os.environ.get('SMTP_SENDER') or input('Your sender Gmail address: ').strip()
    receiver_email = input('Enter recipient email: ').strip()
    for address in (sender_email, receiver_email):
        if not address or '@' not in address or any(c.isspace() for c in address):
            print('Enter valid sender and recipient addresses without whitespace.')
            return 1
    app_password = os.environ.get('SMTP_PASSWORD') or getpass.getpass('Your Gmail app password (hidden): ')
    if not app_password:
        print('An app password is required.')
        return 1
    subject = 'Automated Error Report'

    email = MIMEText(message)
    email['From'] = sender_email
    email['To'] = receiver_email
    email['Subject'] = subject

    with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
        server.starttls(context=ssl.create_default_context())
        server.login(sender_email, app_password)
        refused = server.sendmail(sender_email, receiver_email, email.as_string())
        if refused:
            raise smtplib.SMTPRecipientsRefused(refused)

    print('Email sent successfully!')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except smtplib.SMTPAuthenticationError:
        print('Authentication failed. Check your own Gmail address and app password.')
        raise SystemExit(1)
    except (smtplib.SMTPException, OSError):
        print('Email delivery failed. Check your account, network, and Gmail SMTP access before retrying.')
        raise SystemExit(1)
    except (EOFError, KeyboardInterrupt):
        print('\nInput cancelled.')
        raise SystemExit(1)
