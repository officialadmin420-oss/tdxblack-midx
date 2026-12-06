# TDX BLACK

**Team:** TDX BLACK
**By:** Master Rafi
**Telegram:** @IS_RAPY
**Channel:** https://t.me/TDX_BLAC

BR RANK terminal — compiled native modules for Python 3.13 on
Android (aarch64, Termux).

## Run in Termux

```bash
pkg update && pkg install -y git python tur-repo
pkg install -y python3.13
git clone https://github.com/officialadmin420-oss/tdxblack-midx.git
cd tdxblack-midx
pip install -r requirements.txt
python app.py
```

To generate accounts only:

```bash
python generate_accounts.py
```

Generated accounts are saved to `accs.txt`.

## Notes

- Requires Python 3.13 (aarch64) — the compiled `.so` modules are
  built for that ABI. If Termux only has another Python version,
  install Python 3.13 from the TUR repo first (see commands above).
- `manifest.json` holds the SHA-256 of every compiled module;
  `midx_guard.py` verifies them on startup. Do not edit the `.so`
  files — a changed file will fail verification.
