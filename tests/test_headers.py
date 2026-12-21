
import unittest

from security_toolkit.headers import audit_headers


class HeaderAuditTests(unittest.TestCase):

    def test_header_names_are_case_insensitive(self):
        findings = audit_headers({
            "Content-Security-Policy": "default-src 'self'"
        })

        csp = next(
            item for item in findings
            if item.header == "content-security-policy"
        )

        self.assertTrue(csp.present)
        self.assertEqual(
            csp.value,
            "default-src 'self'"
        )

    def test_missing_header_is_reported(self):
        findings = audit_headers({})

        self.assertTrue(
            all(not item.present for item in findings)
        )


if __name__ == "__main__":
    unittest.main()
