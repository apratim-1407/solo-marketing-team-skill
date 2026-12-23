#!/bin/sh
# Rebuild the upload-ready zip after changing the skill
set -e
cd "$(dirname "$0")"
rm -f solo-marketing-team.zip
(cd skills && zip -qrX ../solo-marketing-team.zip solo-marketing-team -x '*__pycache__*')
