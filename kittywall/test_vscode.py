#!/opt/homebrew/bin/python3.12
# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖎𝖑𝖊 test_vscode.py ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
#  ⣾⠛⠛⠛⠃⠘⠛⠛⠛⣷  pluttan@kittywall
#  ⣿⠀⠀⠀⠀⠀⢶⡆⠀⣿
#  ⣉⠀⠀⡀⠀⢀⣄⠀⠀⣉  \file   test_vscode.py
#  ⣿⠀⣴⣿⣤⣾⣿⣦⠀⣿  \brief  Tests for the VS Code patch and window state
#  ⢿⣤⣤⣤⡄⢠⣤⣤⣤⡿  \date   19.12.2026, 19.12.2026

import base64
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import vscode

PAGE = """<!DOCTYPE html>
<html>
	<head>
		<link rel="stylesheet" href="../../../workbench/workbench.desktop.main.css">
	</head>

	<body aria-label="">
	</body>
</html>
"""


# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 digest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
#  \function   digest
#  \details    Same checksum format as product.json, written here again so the test does not trust the code
#              under test.

def digest(data):
    return base64.b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 digest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 fake_app ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
#  \function   fake_app
#  \details    Builds the two files of a VS Code install that the patch touches, with a valid checksum.

def fake_app(root):
    page = root / "out" / vscode.HTML_KEY
    page.parent.mkdir(parents=True)
    page.write_text(PAGE)
    product = {"nameShort": "Code", "checksums": {vscode.HTML_KEY: digest(PAGE.encode())}}
    (root / "product.json").write_text(json.dumps(product, indent="\t"))
    return page

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 fake_app ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖈𝖑𝖆𝖘𝖘 PatchTest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
#  \class      PatchTest
#  \details    The patch must keep VS Code free of the corrupt install warning and must undo to the exact bytes.

class PatchTest(unittest.TestCase):

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 setUp ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     setUp
    #  \details    Each test gets its own fake install, so one patch cannot leak into the next test.

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = Path(self.tmp.name)
        self.page = fake_app(self.app)
        self.url = "vscode-file://vscode-app/Users/x/Library/Application%20Support/bg.js"

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 setUp ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 tearDown ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     tearDown
    #  \details    Removes the fake install with its files.

    def tearDown(self):
        self.tmp.cleanup()

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 tearDown ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 stored ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     stored
    #  \details    Reads the checksum that VS Code compares at start.

    def stored(self):
        return json.loads((self.app / "product.json").read_text())["checksums"][vscode.HTML_KEY]

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 stored ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_patch_adds_script_and_checksum ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_patch_adds_script_and_checksum
    #  \details    The script must load before the workbench and the integrity check must still pass.

    def test_patch_adds_script_and_checksum(self):
        vscode.patch(self.app, self.url)
        html = self.page.read_text()
        self.assertIn(f'<script src="{self.url}"></script>', html)
        self.assertLess(html.index(self.url), html.index("</head>"))
        self.assertEqual(self.stored(), digest(self.page.read_bytes()))
        self.assertTrue(vscode.patched(self.app))

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_patch_adds_script_and_checksum ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_patch_twice_keeps_one_script ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_patch_twice_keeps_one_script
    #  \details    sync patches again after each update, so a second run must not add a second script.

    def test_patch_twice_keeps_one_script(self):
        vscode.patch(self.app, self.url)
        vscode.patch(self.app, self.url)
        self.assertEqual(self.page.read_text().count("<script"), 1)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_patch_twice_keeps_one_script ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_unpatch_restores_original ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_unpatch_restores_original
    #  \details    Removal must give back the bytes the installer wrote.

    def test_unpatch_restores_original(self):
        vscode.patch(self.app, self.url)
        vscode.unpatch(self.app)
        self.assertEqual(self.page.read_text(), PAGE)
        self.assertEqual(self.stored(), digest(PAGE.encode()))
        self.assertFalse(vscode.patched(self.app))

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_unpatch_restores_original ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖈𝖑𝖆𝖘𝖘 PatchTest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖈𝖑𝖆𝖘𝖘 StateTest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
#  \class      StateTest
#  \details    The window reads only state.json, so its fields decide what the user sees.

class StateTest(unittest.TestCase):

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 setUp ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     setUp
    #  \details    A picture name with a space checks the URL quoting.

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.image = self.dir / "current image.png"
        self.image.write_bytes(b"png")
        self.luma = self.dir / "luma"
        self.luma.write_text("0.400\n")
        self.target = self.dir / "vscode-target"

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 setUp ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 tearDown ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     tearDown
    #  \details    Removes the fake kittywall state.

    def tearDown(self):
        self.tmp.cleanup()

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 tearDown ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 state ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     state
    #  \details    Same call as sync makes.

    def state(self):
        return vscode.state(self.image, self.luma, self.target)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 state ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_opacity_keeps_average_brightness ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_opacity_keeps_average_brightness
    #  \details    Bright pictures get less weight, so every picture adds the same mean brightness to the
    #              window.

    def test_opacity_keeps_average_brightness(self):
        self.assertAlmostEqual(self.state()["opacity"], 0.1)
        self.target.write_text("0.020\n")
        self.assertAlmostEqual(self.state()["opacity"], 0.05)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_opacity_keeps_average_brightness ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_opacity_has_bounds ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_opacity_has_bounds
    #  \details    A black picture must not turn the layer opaque, a white one must not vanish.

    def test_opacity_has_bounds(self):
        self.luma.write_text("0.001\n")
        self.assertAlmostEqual(self.state()["opacity"], vscode.OPACITY_MAX)
        self.luma.write_text("1.0\n")
        self.target.write_text("0.005\n")
        self.assertAlmostEqual(self.state()["opacity"], vscode.OPACITY_MIN)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_opacity_has_bounds ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_shift_moves_target ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_shift_moves_target
    #  \details    brighter and darker start from the default and keep the result for the next picture.

    def test_shift_moves_target(self):
        vscode.shift(self.target, vscode.TARGET_STEP)
        self.assertAlmostEqual(float(self.target.read_text()), vscode.TARGET_DEFAULT + vscode.TARGET_STEP)
        for _ in range(20):
            vscode.shift(self.target, -vscode.TARGET_STEP)
        self.assertGreater(float(self.target.read_text()), 0)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_shift_moves_target ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_url_changes_with_image ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_url_changes_with_image
    #  \details    A new picture under the same file name needs a new URL, or the window keeps the cached one.

    def test_url_changes_with_image(self):
        first = self.state()["url"]
        self.assertTrue(first.startswith("vscode-file://vscode-app/"))
        self.assertIn("current%20image.png?v=", first)
        self.image.write_bytes(b"another png")
        self.assertNotEqual(self.state()["url"], first)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_url_changes_with_image ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖒𝖊𝖙𝖍𝖔𝖉 test_state_written_once ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
    #  \method     test_state_written_once
    #  \details    An unchanged state must not touch the file the window polls.

    def test_state_written_once(self):
        data = self.state()
        self.assertTrue(vscode.write_state(self.dir, data))
        self.assertFalse(vscode.write_state(self.dir, data))
        self.assertEqual(json.loads((self.dir / "state.json").read_text()), data)

    # ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖒𝖊𝖙𝖍𝖔𝖉 test_state_written_once ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖈𝖑𝖆𝖘𝖘 StateTest ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

if __name__ == "__main__":
    unittest.main()

# ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖎𝖑𝖊 test_vscode.py ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
