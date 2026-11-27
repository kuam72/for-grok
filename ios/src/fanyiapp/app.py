"""iPhone app: run the fanyi server inside the app and show it in a web view."""

import os

import toga
from toga.style import Pack


class Fanyi(toga.App):
    def startup(self):
        from fanyi import mobile

        data = self.paths.data
        data.mkdir(parents=True, exist_ok=True)
        mobile.share_hook = self.share_file
        url = mobile.start(str(data), platform="ios")
        print("fanyi: server started at", url)
        self.main_window = toga.MainWindow(title="fanyi")
        try:
            self.main_window.content = self.configured_web_view(url)
            print("fanyi: using the configured web view")
        except Exception as e:  # never leave the user with a blank screen
            print("fanyi: falling back to the default web view:", repr(e))
            self.main_window.content = toga.WebView(url=url)
        self.main_window.show()
        if os.environ.get("FANYI_SELFTEST") == "share":  # used by the automated simulator test
            self.loop.call_later(25, self.selftest_share)
            for delay in (6, 14, 22, 45):
                self.loop.call_later(delay, self.selftest_page)

    def selftest_page(self):
        """Report what the web view has loaded, for the automated simulator test."""
        try:
            w = self._web
            print("fanyi: page state title=%r loading=%s progress=%.2f" % (str(w.title), bool(w.isLoading()), float(w.estimatedProgress)))
        except Exception as e:
            print("fanyi: page state unavailable:", repr(e))

    def configured_web_view(self, url):
        """A WKWebView that plays video inside the page, which the camera preview needs.

        The option can only be set when the view is created, so the view is
        built directly instead of through toga.WebView.
        """
        from rubicon.objc import ObjCClass
        from rubicon.objc.runtime import load_library

        load_library("WebKit")
        config = ObjCClass("WKWebViewConfiguration").alloc().init()
        config.allowsInlineMediaPlayback = True
        config.mediaTypesRequiringUserActionForPlayback = 0  # none: let the page start audio and video
        box = toga.Box(style=Pack(flex=1))
        host = box._impl.native
        web = ObjCClass("WKWebView").alloc().initWithFrame(host.bounds, configuration=config)
        web.autoresizingMask = 2 | 16  # follow the host view's width and height
        host.addSubview(web)
        request = ObjCClass("NSURLRequest").requestWithURL(ObjCClass("NSURL").URLWithString(url))
        web.loadRequest(request)
        self._web = web  # keep a reference so it is not released
        return box

    def share_file(self, path):
        """Called from the server thread; the share sheet must be shown on the main thread."""
        self.loop.call_soon_threadsafe(self.present_share, path)

    def present_share(self, path):
        from rubicon.objc import ObjCClass

        try:
            file_url = ObjCClass("NSURL").fileURLWithPath(path)
            sheet = ObjCClass("UIActivityViewController").alloc().initWithActivityItems(
                [file_url], applicationActivities=None
            )
            root = self.main_window._impl.native.rootViewController
            popover = sheet.popoverPresentationController  # required on iPad
            if popover is not None:
                popover.sourceView = root.view
            root.presentViewController(sheet, animated=True, completion=None)
            print("fanyi: share sheet presented for", os.path.basename(path))
        except Exception as e:
            print("fanyi: share sheet failed:", repr(e))

    def selftest_share(self):
        path = self.paths.data / "fanyi-selftest.txt"
        path.write_text("fanyi share test", encoding="utf-8")
        self.present_share(str(path))


def main():
    return Fanyi("fanyi", "app.fanyi.fanyiapp")
