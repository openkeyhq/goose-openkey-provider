"""Offline checks of openkey.json against the parts of goose's declarative-provider format it relies on."""

import json
import pathlib
import re
import unittest

CONFIG = json.loads((pathlib.Path(__file__).resolve().parent.parent / "openkey.json").read_text())


class OpenKeyJsonTest(unittest.TestCase):
    def test_openai_engine_and_key_variable(self):
        self.assertEqual(CONFIG["name"], "openkey")
        self.assertEqual(CONFIG["engine"], "openai")
        self.assertEqual(CONFIG["api_key_env"], "OPENKEY_API_KEY")

    def test_base_url_is_a_placeholder_with_the_v1_default(self):
        # goose expands ${NAME} from env_vars; an unexpanded placeholder would be sent as the host.
        names = re.findall(r"\$\{([A-Z0-9_]+)\}", CONFIG["base_url"])
        self.assertEqual(names, ["OPENKEY_GOOSE_BASE_URL"])
        var = next(v for v in CONFIG["env_vars"] if v["name"] == "OPENKEY_GOOSE_BASE_URL")
        self.assertEqual(var["default"], "https://api.openkey.ai/v1")
        self.assertFalse(var["required"])
        self.assertFalse(var["secret"])

    def test_never_reads_the_sdk_root_variable(self):
        # OPENKEY_BASE_URL is the API root without /v1 in OpenKey's SDKs.
        self.assertNotIn("OPENKEY_BASE_URL", json.dumps(CONFIG))

    def test_fallback_models_are_unique_slugs_with_a_context_limit(self):
        self.assertTrue(CONFIG["dynamic_models"])
        names = [m["name"] for m in CONFIG["models"]]
        self.assertTrue(names)
        self.assertEqual(len(names), len(set(names)))
        for model in CONFIG["models"]:
            self.assertRegex(model["name"], r"^[a-z0-9-]+/[A-Za-z0-9.:_-]+$")
            self.assertIsInstance(model["context_limit"], int)
            self.assertGreater(model["context_limit"], 0)


if __name__ == "__main__":
    unittest.main()
