"""Test helper: append every diff that Ansible would print to the file in DIFF_LOG.

The diff goes to stdout only, so a verify playbook cannot see it otherwise.
"""
from __future__ import annotations

import json
import os

from ansible.plugins.callback import CallbackBase


class CallbackModule(CallbackBase):
    CALLBACK_VERSION = 2.0
    CALLBACK_TYPE = "notification"
    CALLBACK_NAME = "diff_to_file"
    CALLBACK_NEEDS_ENABLED = True

    def v2_playbook_on_start(self, playbook):
        # create the file, so that it exists even when there was no diff; never truncate, because the verify playbook
        # runs with the same callback after the converge run
        path = os.environ.get("DIFF_LOG")
        if path:
            open(path, "a", encoding="utf-8").close()

    def v2_on_file_diff(self, result):
        path = os.environ.get("DIFF_LOG")
        if path:
            with open(path, "a", encoding="utf-8") as handle:
                handle.write(json.dumps(result._result.get("diff")) + "\n")
