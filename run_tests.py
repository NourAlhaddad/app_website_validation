import pytest

if __name__ == "__main__":
    pytest.main([
        "-m", "sanity",
        "--html=reports/report.html",
        "--self-contained-html"
    ])
