import os
import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineProfile, QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView

APP_NAME = "MARATON KAFE"


def resource_path(name: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / name


class PopupPage(QWebEnginePage):
    def __init__(self, profile, owner):
        super().__init__(profile, owner)
        self.owner = owner

    def createWindow(self, _window_type):
        popup = QMainWindow()
        popup.setWindowTitle("MARATON KAFE - Oda Ekranı")
        popup.resize(1100, 760)
        view = QWebEngineView(popup)
        page = QWebEnginePage(self.profile(), view)
        view.setPage(page)
        popup.setCentralWidget(view)
        popup.show()
        self.owner.popup_windows.append(popup)
        return page


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1440, 900)
        self.setMinimumSize(900, 620)

        self.popup_windows = []
        self.browser = QWebEngineView(self)
        profile = QWebEngineProfile.defaultProfile()
        data_root = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "MARATON_KAFE"
        storage = data_root / "web_data"
        cache = data_root / "cache"
        storage.mkdir(parents=True, exist_ok=True)
        cache.mkdir(parents=True, exist_ok=True)
        profile.setPersistentStoragePath(str(storage))
        profile.setCachePath(str(cache))
        profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)

        self.browser.setPage(PopupPage(profile, self))
        settings = self.browser.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalStorageEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, True)

        self.setCentralWidget(self.browser)
        html_file = resource_path("index.html")
        if not html_file.exists():
            raise FileNotFoundError(f"Uygulama dosyası bulunamadı: {html_file}")
        self.browser.load(QUrl.fromLocalFile(str(html_file)))


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName("MARATON")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
