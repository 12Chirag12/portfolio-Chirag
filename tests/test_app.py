"""Regression tests for public files and the contact API."""

import unittest
from unittest.mock import patch

from portfolio import create_app
from portfolio.contact import reset_rate_limits


class PortfolioAppTests(unittest.TestCase):
    def setUp(self):
        reset_rate_limits()
        self.app = create_app(
            {
                "TESTING": True,
                "RESEND_API_KEY": "re_test_key",
                "RESEND_FROM_EMAIL": "Portfolio <onboarding@resend.dev>",
                "CONTACT_TO_EMAIL": "owner@example.com",
            }
        )
        self.client = self.app.test_client()

    def test_public_site_and_static_assets(self):
        for path in ("/", "/static/css/styles.css", "/static/js/script.js"):
            response = self.client.get(path)
            self.addCleanup(response.close)
            self.assertEqual(response.status_code, 200)

    def test_private_project_files_are_not_public(self):
        self.assertEqual(self.client.get("/.env").status_code, 404)
        self.assertEqual(self.client.get("/app.py").status_code, 404)

    def test_homepage_presents_resume_backed_credentials(self):
        response = self.client.get("/")
        self.addCleanup(response.close)
        html = response.get_data(as_text=True)

        self.assertIn('id="credentials"', html)
        self.assertIn('data-project-stack', html)
        self.assertIn('id="project-stack-current"', html)
        self.assertIn('RENUMED', html)
        self.assertIn('Pharmaceutical Lab', html)
        self.assertIn('Sep 2026 — Nov 2026', html)
        self.assertIn('47-model MySQL schema', html)
        self.assertEqual(html.count('data-credential-card'), 4)
        self.assertIn('Generative AI and Large Language Models', html)
        self.assertIn('Agentic AI', html)
        self.assertIn('.NET Development', html)
        self.assertIn('AR / VR', html)
        self.assertIn('documents/Chirag_Patil_CV.pdf', html)

    def test_project_stack_progressive_enhancement_assets_are_served(self):
        script_response = self.client.get("/static/js/script.js")
        styles_response = self.client.get("/static/css/styles.css")
        self.addCleanup(script_response.close)
        self.addCleanup(styles_response.close)
        script = script_response.get_data(as_text=True)
        styles = styles_response.get_data(as_text=True)

        self.assertIn("function initProjectStack()", script)
        self.assertIn("projects:filterchange", script)
        self.assertIn(".projects-list.is-stack-ready", styles)
        self.assertIn("@media (min-width: 901px)", styles)
        self.assertIn("position: sticky", styles)
        self.assertIn("@media (prefers-reduced-motion: reduce)", styles)

    def test_credentials_experience_is_integrated_with_controls(self):
        page_response = self.client.get("/")
        script_response = self.client.get("/static/js/script.js")
        styles_response = self.client.get("/static/css/styles.css")
        self.addCleanup(page_response.close)
        self.addCleanup(script_response.close)
        self.addCleanup(styles_response.close)
        page = page_response.get_data(as_text=True)
        script = script_response.get_data(as_text=True)
        styles = styles_response.get_data(as_text=True)

        for issuer, title in (
            ("NPTEL", "Generative AI and Large Language Models"),
            ("Oracle", "Agentic AI"),
            ("KantaScript", ".NET Development"),
            ("IOFT", "AR / VR"),
        ):
            self.assertIn(issuer, page)
            self.assertIn(title, page)

        self.assertIn('data-count-to="47"', page)
        self.assertIn("function initCredentialCounters()", script)
        self.assertIn('goToSection("credentials")', script)
        self.assertIn('href*="Chirag_Patil_CV"', script)
        self.assertIn(".experience-card", styles)
        self.assertIn(".credentials-grid", styles)

    def test_invalid_contact_submission(self):
        response = self.client.post("/api/contact", json={})
        self.assertEqual(response.status_code, 422)
        self.assertIn("email", response.get_json()["fields"])

    def test_missing_delivery_configuration(self):
        app = create_app({"TESTING": True, "RESEND_API_KEY": ""})
        client = app.test_client()
        response = client.post(
            "/api/contact",
            json={
                "name": "Test Visitor",
                "email": "visitor@example.com",
                "subject": "Project inquiry",
                "message": "A detailed portfolio project message.",
            },
        )
        self.addCleanup(response.close)
        self.assertEqual(response.status_code, 503)

    @patch("portfolio.contact.resend.Emails.send", return_value={"id": "email_test_123"})
    def test_contact_submission_escapes_content_and_sets_reply_to(self, resend_send):
        response = self.client.post(
            "/api/contact",
            json={
                "name": "<script>x</script>",
                "email": "visitor@example.com",
                "subject": "Project inquiry",
                "message": "A detailed portfolio project message.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["id"], "email_test_123")
        params = resend_send.call_args.args[0]
        self.assertEqual(params["reply_to"], "visitor@example.com")
        self.assertIn("&lt;script&gt;", params["html"])

    @patch("portfolio.contact.resend.Emails.send", return_value={"id": "email_short_message"})
    def test_short_non_empty_message_is_accepted(self, _resend_send):
        response = self.client.post(
            "/api/contact",
            json={
                "name": "Chirag Abhijit Patil",
                "email": "chirag2611patil@gmail.com",
                "subject": "nin",
                "message": "aq",
            },
        )
        self.addCleanup(response.close)
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
