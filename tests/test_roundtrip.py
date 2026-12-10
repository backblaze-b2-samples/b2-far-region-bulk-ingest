"""Offline tests: `make test` runs these with no B2 variables set."""

import re

import pytest

from app.roundtrip import resolve_prefix, roundtrip_line

LINE = re.compile(r"^B2_ROUNDTRIP ok key=test-runs/[^ ]+ bytes=[0-9]+ sha256=[0-9a-f]{64}$")


def test_roundtrip_line_format():
    line = roundtrip_line("test-runs/demo/a.txt", b"abc")
    assert LINE.match(line)
    assert line.endswith("bytes=3 sha256=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")


def test_default_prefix_uses_a_fresh_nonce():
    first = resolve_prefix(None)
    second = resolve_prefix(None)
    pattern = r"b2-far-region-bulk-ingest/[0-9a-f]{16}/"
    assert re.fullmatch(pattern, first)
    assert re.fullmatch(pattern, second)
    assert first != second


@pytest.mark.parametrize("value", ["-Runs/site_1.v2", "-Runs/site_1.v2/", "-Runs/site_1.v2///"])
def test_custom_prefix_gets_one_trailing_slash(value):
    assert resolve_prefix(value) == "-Runs/site_1.v2/"


@pytest.mark.parametrize("value", [
    "", "/", "/run", "../x", "run/../x", "run/./x", "run/a..b", ".", "run//x",
    "run x", "run:x", r"run\x", "run/é", "run\n",
])
def test_invalid_prefix(value):
    with pytest.raises(ValueError, match="prefix"):
        resolve_prefix(value)
