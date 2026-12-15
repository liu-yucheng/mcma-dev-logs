"""Render an HTML page to a PNG with headless Chrome."""
import pathlib
import subprocess
import sys

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def main() -> None:
    """Screenshot one page at a fixed viewport."""
    page = pathlib.Path(sys.argv[1]).resolve()
    out = pathlib.Path(sys.argv[2]).resolve()
    width = sys.argv[3] if len(sys.argv) > 3 else "1000"
    height = sys.argv[4] if len(sys.argv) > 4 else "1200"
    command = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
               "--force-device-scale-factor=1", "--window-size=%s,%s" % (width, height),
               "--screenshot=%s" % out, page.as_uri()]
    subprocess.run(command, check=True, capture_output=True)
    print("shot", out, out.stat().st_size)


if __name__ == "__main__":
    main()
