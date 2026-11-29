__version__ = "0.7.0"

# GitHub "owner/name" that the downloads are published to; the update check reads from here.
RELEASE_REPO = "kuam72/for-grok"

# Filled in by the build of each download: which package this is and its build number.
try:
    from ._build import BUILD, CHANNEL
except ImportError:          # run from source or installed with pip
    BUILD, CHANNEL = 0, ""
