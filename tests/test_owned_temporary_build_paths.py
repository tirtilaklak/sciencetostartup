"""Exercise owned build directories beneath a temporary-directory alias."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import artifact_verification
import browser_qa_server
import build_public_snapshot
from presentation import _runtime_directory

TEMPORARY_DIRECTORY = tempfile.TemporaryDirectory


class OwnedTemporaryBuildPathTests(unittest.TestCase):
    def setUp(self):
        self.temporary = TEMPORARY_DIRECTORY(dir=Path(tempfile.gettempdir()).resolve(strict=True))
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve(strict=True)
        self.parent = self.root / "real"
        self.parent.mkdir()
        self.alias = self.root / "temporary-alias"
        self.alias.symlink_to(self.parent, target_is_directory=True)
        (self.root / "data").mkdir()
        (self.root / "data/canonical.json").write_text('{"fixture": true}')
        self.deployed = self.root / "deployed"
        self.deployed.mkdir()
        self.write_artifact(self.deployed)
        self.built = []

    def write_artifact(self, destination):
        content = b"Synthetic owned-directory fixture\n"
        (destination / "index.html").write_bytes(content)
        manifest = {"dataset_version": "fixture", "sha256": {
            "index.html": hashlib.sha256(content).hexdigest()}}
        (destination / "manifest.json").write_text(json.dumps(manifest))

    def owned_temporary(self, **kwargs):
        return TEMPORARY_DIRECTORY(dir=self.alias, **kwargs)

    def build(self, data, destination):
        # Use the real strict walker, without building the full public artifact.
        with _runtime_directory(destination):
            self.write_artifact(destination)
        self.built.append(destination)

    def assert_owned_build_was_cleaned(self):
        self.assertEqual(len(self.built), 1)
        destination = self.built[0]
        self.assertEqual(destination, destination.resolve())
        self.assertFalse(destination.exists())
        self.assertTrue(self.alias.is_symlink())

    def test_public_verify_accepts_an_owned_temporary_parent_alias(self):
        verify = build_public_snapshot.verify
        with patch.object(build_public_snapshot, "ROOT", self.root), \
                patch.object(build_public_snapshot, "build", self.build), \
                patch.object(build_public_snapshot, "verify", side_effect=lambda path: verify(path, self.deployed)), \
                patch.object(tempfile, "TemporaryDirectory", side_effect=self.owned_temporary), \
                patch.object(sys, "argv", ["build_public_snapshot.py", "--verify"]), \
                contextlib.redirect_stdout(io.StringIO()):
            build_public_snapshot.main()
        self.assert_owned_build_was_cleaned()

    def test_default_browser_server_accepts_an_owned_temporary_parent_alias(self):
        server = Mock()

        def serve(address, handler):
            self.assertEqual(Path(handler.keywords["directory"]), self.built[0])
            self.assertTrue((self.built[0] / "index.html").is_file())
            return server

        with patch.object(browser_qa_server, "build", self.build), \
                patch.object(browser_qa_server, "BrowserQAServer", side_effect=serve), \
                patch.object(tempfile, "TemporaryDirectory", side_effect=self.owned_temporary), \
                patch.dict(os.environ, {"QA_DIST": ""}), \
                patch.object(sys, "argv", ["browser_qa_server.py"]), \
                contextlib.redirect_stdout(io.StringIO()):
            browser_qa_server.main()
        server.serve_forever.assert_called_once_with()
        server.server_close.assert_called_once_with()
        self.assert_owned_build_was_cleaned()

    def test_artifact_verifier_accepts_an_owned_temporary_parent_alias(self):
        with patch.object(artifact_verification, "ROOT", self.root), \
                patch.object(artifact_verification, "build", self.build), \
                patch.object(tempfile, "TemporaryDirectory", side_effect=self.owned_temporary):
            artifact_verification.verify_artifact(self.deployed)
        self.assert_owned_build_was_cleaned()

    def test_strict_walker_still_rejects_an_untrusted_parent_alias(self):
        with self.assertRaisesRegex(ValueError, "Unsafe retained runtime directory"):
            with _runtime_directory(self.alias):
                self.fail("An untrusted alias must not reach the guarded body.")


if __name__ == "__main__":
    unittest.main()
