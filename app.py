#!/usr/bin/env python3
"""Launch the compiled MIDx terminal."""
import asyncio
import os
import sys


class _DisplayBrandFilter:
    """Display-only rebrand of the printed menu.

    Replaces the old team's names with Master Rafi's branding as text
    is printed; everything else passes through byte-for-byte. The
    compiled modules are untouched -- only what shows on screen changes.

    Replacements (all the same length, so the box layout never moves):
      'MIDxCYBERZONE'      -> 'TDX BLACK    ' (13 chars)
      'YT:- @MIDxCYBER2.0' -> 'Tg:- @TDX_BLAC    ' (18 chars)
      'Developers: @def_rusherexe, @LONECODEX_OFFICIAL, @Mid2n'
                           -> 'Developers: @IS_RAPY' + 35 spaces (55 chars)
    """

    _SUBSTITUTIONS = (
        ('MIDxCYBERZONE', 'TDX BLACK    '),
        ('YT:- @MIDxCYBER2.0', 'Tg:- @TDX_BLAC    '),
    )
    _DEVELOPERS_OLD = 'Developers: @def_rusherexe, @LONECODEX_OFFICIAL, @Mid2n'
    _DEVELOPERS_NEW = 'Developers: @IS_RAPY' + (' ' * 35)

    def __init__(self, stream):
        self._stream = stream
        self._buf = ''

    def __getattr__(self, name):
        return getattr(self._stream, name)

    @property
    def encoding(self):
        return getattr(self._stream, 'encoding', None)

    @property
    def errors(self):
        return getattr(self._stream, 'errors', None)

    def isatty(self):
        return self._stream.isatty()

    def fileno(self):
        return self._stream.fileno()

    def write(self, text):
        if not isinstance(text, str):
            text = str(text)
        self._buf += text
        chunks = []
        while True:
            nl = self._buf.find('\n')
            if nl < 0:
                break
            line, self._buf = self._buf[:nl + 1], self._buf[nl + 1:]
            chunks.append(self._filter_line(line))
        if chunks:
            self._stream.write(''.join(chunks))
        return len(text)

    def writelines(self, lines):
        for line in lines:
            self.write(line)

    def flush(self):
        if self._buf:
            self._stream.write(self._filter_line(self._buf))
            self._buf = ''
        self._stream.flush()

    @classmethod
    def _filter_line(cls, line):
        for old, new in cls._SUBSTITUTIONS:
            if old in line:
                line = line.replace(old, new)
        if cls._DEVELOPERS_OLD in line:
            line = line.replace(cls._DEVELOPERS_OLD, cls._DEVELOPERS_NEW)
        return line


sys.stdout = _DisplayBrandFilter(sys.stdout)

os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
try:
    from midx_guard import verify, ensure_requirements
    verify()
    import google_dns
    google_dns.install()
    ensure_requirements()
    google_dns.install()
    import midx_app
    asyncio.run(midx_app.main())
except KeyboardInterrupt:
    print('\n  Stopped.')
except Exception as exc:
    print('  Startup error: ' + str(exc), file=sys.stderr)
    raise SystemExit(1)
