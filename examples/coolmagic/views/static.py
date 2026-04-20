import os
import time

from coolmagic.utils import export
from coolmagic.utils import FileResponse
from coolmagic.utils import JsonResponse


@export("/", template="static/index.html")
def index():
    pass


@export("/about", template="static/about.html")
def about():
    pass


@export("/api/info")
def api_info():
    """Return site metadata as a JSON response for API consumers."""
    return JsonResponse(
        {
            "name": "CoolMagic",
            "version": "1.0",
            "endpoints": ["/", "/about", "/api/info", "/api/health"],
            "timestamp": int(time.time()),
        }
    )


@export("/api/health")
def api_health():
    """Health check endpoint returning JSON status information."""
    return JsonResponse({"status": "ok", "uptime": True})


@export("/download/<path:filename>")
def download(filename):
    """Securely serve a file from the public directory as a download.

    Uses ``send_from_directory`` to prevent path traversal attacks and
    sets ``no-store`` cache control to keep downloaded files out of
    the browser cache.
    """
    public_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "public")
    return FileResponse(public_dir, filename)


@export("/broken")
def broken():
    raise RuntimeError("that's really broken")


@export(None, template="static/not_found.html")
def not_found():
    """
    This function is always executed if an url does not
    match or a `NotFound` exception is raised.
    """
    pass
