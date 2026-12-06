#!/usr/bin/env python3
"""Launch the account generator from the compiled BR module (TDX BLACK)."""
import os
os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
try:
    from tdxblack_banner import print_banner
    print_banner()
except Exception:
    pass
from midx_guard import verify
verify()
import google_dns
google_dns.install()
from br_engine import generate_accounts_interactive
made = generate_accounts_interactive()
print('\n  Done. Check the results above.')
