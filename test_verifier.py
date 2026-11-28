"""Minimal pytest suite. Runs today; verifies structural path and failure probe."""
import subprocess
import sys

def test_dummy_passes_structural():
    subprocess.run([sys.executable, "make_dummy_certificate.py"], check=True)
    result = subprocess.run(
        [sys.executable, "verify_certificate.py",
         "dummy_certificate.json", "--structural", "--skip-hash"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr

def test_failure_probe_fails_full():
    subprocess.run([sys.executable, "make_dummy_certificate.py"], check=True)
    subprocess.run(
        [sys.executable, "failure_probe.py", "dummy_certificate.json"],
        check=True,
    )
    result = subprocess.run(
        [sys.executable, "verify_certificate.py",
         "corrupted.json", "--full", "--skip-hash"],
        capture_output=True, text=True,
    )
    # Should fail because inequalities are not yet transcribed
    assert result.returncode != 0
