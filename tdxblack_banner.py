"""TDX BLACK startup banner.

Printed FIRST by the interactive entry points (app.py,
generate_accounts.py) so the first thing seen in Termux is
Master Rafi's branding.
"""

BANNER = r"""
 _____   ____   __  __     ____    _          _       ____   _  __
|_   _| |  _ \  \ \/ /    | __ )  | |        / \     / ___| | |/ /
  | |   | | | |  \  /     |  _ \  | |       / _ \   | |     | ' /
  | |   | |_| |  /  \     | |_) | | |___   / ___ \  | |___  | . \
  |_|   |____/  /_/\_\    |____/  |_____| /_/   \_\  \____| |_|\_\
==================================================================
  Team      : TDX BLACK
  By        : Master Rafi
  Telegram  : @IS_RAPY
  Channel   : https://t.me/TDX_BLAC
==================================================================
"""


def print_banner():
    print(BANNER)
