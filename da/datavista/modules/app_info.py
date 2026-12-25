
"""
DATAVISTA - Application Information Module

Centralises application metadata, branding information,
and basic configuration for the DATAVISTA application.
"""

from pathlib import Path

# ============================================================
# 1. APPLICATION IDENTITY
# ============================================================

def get_app_name():
    """Return the application name."""
    return "DATAVISTA"


def get_app_description():
    """Return the application tagline."""
    return "From Raw Data to Clear Insights."


def get_app_version():
    """Return the current application version."""
    return "1.0.0"


def get_app_author():
    """Return the application author."""
    return "Aahish Aayan (Silver Bullet)"


def get_app_category():
    """Return the application category."""
    return "Data Analytics & Exploration Workbench"

# ============================================================
# 2. APPLICATION ASSETS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

def get_app_logo():
    """Return the absolute application logo path."""
    return str(ASSETS_DIR / "datavista_logo.png")


def get_app_icon():
    """Return the absolute application favicon path."""
    return str(ASSETS_DIR / "datavista_favicon.png")

# ============================================================
# 3. APPLICATION METADATA
# ============================================================

def get_app_metadata():
    """Return consolidated application metadata."""
    return {
        "name": get_app_name(),
        "description": get_app_description(),
        "version": get_app_version(),
        "author": get_app_author(),
        "category": get_app_category(),
        "logo": get_app_logo(),
        "icon": get_app_icon(),
    }
