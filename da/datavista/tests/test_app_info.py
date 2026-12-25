from pathlib import Path
from modules.app_info import (
    get_app_name,
    get_app_description,
    get_app_version,
    get_app_author,
    get_app_category,
    get_app_logo,
    get_app_icon,
    get_app_metadata,
)


def test_get_app_name():
    assert get_app_name() == "DATAVISTA"


def test_get_app_description():
    assert get_app_description() == "From Raw Data to Clear Insights."


def test_get_app_version():
    assert get_app_version() == "1.0.0"


def test_get_app_author():
    assert get_app_author() == "Aahish Aayan (Silver Bullet)"


def test_get_app_category():
    assert get_app_category() == "Data Analytics & Exploration Workbench"


def test_get_app_logo():
    logo_path = Path(get_app_logo())

    assert logo_path.name == "datavista_logo.png"
    assert logo_path.is_file()


def test_get_app_icon():
    icon_path = Path(get_app_icon())

    assert icon_path.name == "datavista_favicon.png"
    assert icon_path.is_file()


def test_get_app_metadata():
    metadata = get_app_metadata()

    assert isinstance(metadata, dict)

    assert metadata["name"] == get_app_name()
    assert metadata["description"] == get_app_description()
    assert metadata["version"] == get_app_version()
    assert metadata["author"] == get_app_author()
    assert metadata["category"] == get_app_category()
    assert metadata["logo"] == get_app_logo()
    assert metadata["icon"] == get_app_icon()
