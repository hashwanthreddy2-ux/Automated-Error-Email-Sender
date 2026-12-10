from contextlib import redirect_stdout
from email import message_from_string
import io
import os
import secrets
import unittest
from unittest.mock import patch

from error_email_sender import count_errors, logs, main


class ErrorReportTests(unittest.TestCase):
    def test_original_sample_counts(self):
        self.assertEqual(count_errors(logs), {'ERROR_404': 2, 'ERROR_500': 3, 'ERROR_403': 1, 'ERROR_501': 4})

    def test_empty_input(self):
        self.assertEqual(count_errors([]), {})

    def test_preserves_original_report_and_uses_own_credentials(self):
        password = secrets.token_urlsafe(24)
        with patch.dict(os.environ, {'SMTP_SENDER': '', 'SMTP_PASSWORD': ''}), \
             patch('builtins.input', side_effect=['sender@example.invalid', 'recipient@example.invalid']), \
             patch('error_email_sender.getpass.getpass', return_value=password), \
             patch('error_email_sender.smtplib.SMTP') as smtp, redirect_stdout(io.StringIO()) as output:
            server = smtp.return_value.__enter__.return_value
            server.sendmail.return_value = {}
            self.assertEqual(main(), 0)
            smtp.assert_called_once_with('smtp.gmail.com', 587, timeout=30)
            server.login.assert_called_once_with('sender@example.invalid', password)
            calls = [call[0] for call in server.method_calls]
            self.assertLess(calls.index('starttls'), calls.index('login'))
            sender, receiver, raw = server.sendmail.call_args.args
            self.assertEqual(sender, 'sender@example.invalid')
            self.assertEqual(receiver, 'recipient@example.invalid')
            message = message_from_string(raw)
            self.assertEqual(message['Subject'], 'Automated Error Report')
            self.assertEqual(message.get_payload(), 'Automated Error Report\n\nERROR_404: 2\nERROR_500: 3\nERROR_403: 1\nERROR_501: 4\n')
            self.assertNotIn(password, raw)
            self.assertNotIn(password, output.getvalue())

    def test_invalid_recipient_never_connects(self):
        with patch.dict(os.environ, {'SMTP_SENDER': 'sender@example.invalid'}), \
             patch('builtins.input', return_value='recipient@example.invalid\nInjected'), \
             patch('error_email_sender.smtplib.SMTP') as smtp, redirect_stdout(io.StringIO()):
            self.assertEqual(main(), 1)
            smtp.assert_not_called()
