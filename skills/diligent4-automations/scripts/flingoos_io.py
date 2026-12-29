"""Run a Diligent4 (Flingoos) automation script on your own machine.

A script asks for its files by name:

    from flingoos_io import input_path, output_path
    src = input_path("bank_report")      # in/bank_report.xlsx
    dst = output_path("summary")         # out/summary

In Diligent4 the platform decides where those files are. This module answers
for a script that runs elsewhere: inputs come from ``in/`` and outputs go to
``out/``, both beside the script. An input is matched by its file name without
the extension.

Standard library only, Python 3.9+.
"""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Any

__all__ = [
    "MissingInput",
    "UnknownOutput",
    "extra_output_path",
    "filename_matches",
    "input_path",
    "inputs",
    "is_sandbox",
    "output_path",
    "outputs",
]


class MissingInput(FileNotFoundError):
    """The script asked for an input that is not in ``in/``."""


class UnknownOutput(KeyError):
    """Raised by the platform for an undeclared output; never raised here."""


_MONTH = r"(?:0[1-9]|1[0-2])"
_DAY = r"(?:0[1-9]|[12][0-9]|3[01])"
_DATES = {
    "YYYYMMDD": r"[0-9]{4}" + _MONTH + _DAY,
    "YYMMDD": r"[0-9]{2}" + _MONTH + _DAY,
    "YYYYMM": r"[0-9]{4}" + _MONTH,
    "YYYY": r"[0-9]{4}",
    "YY": r"[0-9]{2}",
    "MM": _MONTH,
    "DD": _DAY,
}
_DATE_RE = re.compile(r"(?<![A-Za-z])(" + "|".join(_DATES) + r")(?![A-Za-z])")


def _script_dir() -> pathlib.Path:
    main = sys.modules.get("__main__")
    path = getattr(main, "__file__", None) or (sys.argv[0] if sys.argv and sys.argv[0] else "")
    return pathlib.Path(path).resolve().parent if path else pathlib.Path.cwd()


def _input_files() -> list[pathlib.Path]:
    folder = _script_dir() / "in"
    return [p for p in sorted(folder.iterdir()) if p.is_file()] if folder.is_dir() else []


def _output_file(filename: str) -> pathlib.Path:
    base = pathlib.PurePosixPath(str(filename).replace("\\", "/")).name
    if not base or base in (".", "..", "_flingoos"):
        raise ValueError(f"Not a usable output file name: {filename!r}")
    folder = _script_dir() / "out"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / base


def filename_matches(declared: str, actual: str) -> bool:
    """Whether ``actual`` is ``declared`` with its date placeholders (YYYY, MM, ...) filled in."""
    if actual == declared:
        return True
    pattern, last = "", 0
    for m in _DATE_RE.finditer(declared):
        pattern += re.escape(declared[last : m.start()]) + _DATES[m.group(1)]
        last = m.end()
    if not pattern:
        return False
    return bool(re.fullmatch(pattern + re.escape(declared[last:]), actual))


def inputs() -> dict[str, dict[str, Any]]:
    """Every file in ``in/``, by its name without the extension."""
    found: dict[str, dict[str, Any]] = {}
    for p in _input_files():
        if not p.name.startswith("."):
            found.setdefault(p.stem, {"path": str(p), "filename": p.name, "source": "local"})
    return found


def outputs() -> dict[str, dict[str, Any]]:
    """The declared outputs, which are known only on the platform."""
    return {}


def is_sandbox() -> bool:
    return False


def input_path(name: str) -> pathlib.Path:
    """The file in ``in/`` for the input called ``name``."""
    files = _input_files()
    for p in files:
        if name in (p.stem, p.name):
            return p
    for p in files:
        if p.stem.casefold() == name.casefold():
            return p
    raise MissingInput(f'No input file "{name}" in {_script_dir() / "in"}')


def output_path(name: str, filename: str | None = None) -> pathlib.Path:
    """Where to write the output called ``name``: ``out/<filename>``, or ``out/<name>`` without one."""
    return _output_file(filename or name)


def extra_output_path(filename: str) -> pathlib.Path:
    """Where to write a file the script did not declare."""
    return _output_file(filename)
