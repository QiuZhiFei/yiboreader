# encoding: utf-8

import os

# Credentials are supplied at runtime and are never committed.
WB_ACCOUNT = os.environ.get("WB_ACCOUNT", "")
WB_PASSWD = os.environ.get("WB_PASSWD", "")

FM_CHL = "#fm-feedback"
DONGXI_CHL = "#dongxi"

DB_PATH = "db.json"

PRE_MID = "pre_mid"
