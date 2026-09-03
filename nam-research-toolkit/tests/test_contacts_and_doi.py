import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from click.testing import CliRunner

from nam_toolkit.cli import main
from nam_toolkit.core.pdf_manager import PDFManager
from nam_toolkit.core.pipeline import NAMPipeline


class ContactValidationTests(unittest.TestCase):
    def test_pipeline_rejects_placeholder_email(self):
        with self.assertRaises(ValueError):
            NAMPipeline(email="your_email@example.com")

    def test_pdf_manager_rejects_placeholder_email(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                PDFManager(Path(tmp), email="research@example.com")

    def test_cli_help_and_version_are_available(self):
        runner = CliRunner()
        help_result = runner.invoke(main, ["--help"])
        self.assertEqual(help_result.exit_code, 0)
        self.assertIn("search", help_result.output)

        version_result = runner.invoke(main, ["--version"])
        self.assertEqual(version_result.exit_code, 0)
        self.assertIn("1.0.0", version_result.output)


class DOIResolutionTests(unittest.TestCase):
    def test_unpaywall_receives_normalized_doi_and_contact(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = PDFManager(Path(tmp), email="researcher@university.edu")
            response = Mock(status_code=404)
            manager.session.get = Mock(return_value=response)

            ok = manager._try_doi(
                "123",
                {"DOI": "https://doi.org/10.1000/example [doi]"},
                Path(tmp) / "paper.pdf",
            )

            self.assertFalse(ok)
            called_url = manager.session.get.call_args.args[0]
            self.assertIn("10.1000/example", called_url)
            self.assertIn("researcher%40university.edu", called_url)

    def test_non_doi_identifier_is_not_requested(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = PDFManager(Path(tmp), email="researcher@university.edu")
            manager.session.get = Mock()

            ok = manager._try_doi(
                "123",
                {"DOI": "S1234-5678(24)00001-0 [pii]"},
                Path(tmp) / "paper.pdf",
            )

            self.assertFalse(ok)
            manager.session.get.assert_not_called()


if __name__ == "__main__":
    unittest.main()
