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
        mobile.open_hook = self.open_link
        mobile.awake_hook = self.keep_awake
        mobile.screens_hook = self.screens
        url = mobile.start(str(data), platform="ios")
        print("fanyi: server started at", url)
        self.main_window = toga.MainWindow(title="fanyi")
        self.main_window.content = toga.Box(style=Pack(flex=1))
        self.main_window.show()
        try:
            self.full_screen_web_view(url)
            print("fanyi: using the full-screen web view")
        except Exception as e:
            print("fanyi: full-screen web view failed:", repr(e))
            try:
                self.main_window.content = self.configured_web_view(url)
                print("fanyi: using the configured web view")
            except Exception as e2:  # never leave the user with a blank screen
                print("fanyi: falling back to the default web view:", repr(e2))
                self.main_window.content = toga.WebView(url=url)
        test = os.environ.get("FANYI_SELFTEST")  # used by the automated simulator test
        if test == "share":
            self.loop.call_later(25, self.selftest_share)
            for delay in (6, 14, 22, 45):
                self.loop.call_later(delay, self.selftest_page)
        elif test == "tour":
            for delay, page in ((30, "home"), (50, "learn"), (70, "lab"), (90, "settings")):
                self.loop.call_later(delay, self.selftest_tour, page)

    def selftest_page(self):
        """Report what the web view has loaded, for the automated simulator test."""
        try:
            w = self._web
            print("fanyi: page state title=%r loading=%s progress=%.2f" % (str(w.title), bool(w.isLoading()), float(w.estimatedProgress)))
        except Exception as e:
            print("fanyi: page state unavailable:", repr(e))

    def selftest_tour(self, page):
        """Show one page of the app so the automated test can take a picture of it."""
        try:
            self._web.evaluateJavaScript("go(%r)" % page, completionHandler=None)
            print("fanyi: tour", page, flush=True)
        except Exception as e:
            print("fanyi: tour failed:", page, repr(e))

    def new_web_view(self, frame):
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
        web = ObjCClass("WKWebView").alloc().initWithFrame(frame, configuration=config)
        web.autoresizingMask = 2 | 16  # follow the host view's width and height
        return web

    def load(self, web, url):
        from rubicon.objc import ObjCClass

        web.loadRequest(ObjCClass("NSURLRequest").requestWithURL(ObjCClass("NSURL").URLWithString(url)))
        self._web = web  # keep a reference so it is not released

    def full_screen_web_view(self, url):
        """The page fills the whole screen, under the status bar and down to the bottom edge.

        The native title bar is hidden; the page itself keeps clear of the
        Dynamic Island and the home indicator with the safe-area insets.
        """
        nav = self.main_window._impl.native.rootViewController
        nav.setNavigationBarHidden(True, animated=False)
        host = nav.view
        web = self.new_web_view(host.bounds)
        web.scrollView.contentInsetAdjustmentBehavior = 2  # never: the page handles the insets
        web.scrollView.bounces = False
        host.addSubview(web)
        host.bringSubviewToFront(web)
        self.load(web, url)

    def configured_web_view(self, url):
        """The same web view inside the window's content area, below the native title bar."""
        box = toga.Box(style=Pack(flex=1))
        host = box._impl.native
        web = self.new_web_view(host.bounds)
        host.addSubview(web)
        self.load(web, url)
        return box

    def open_link(self, link):
        """Called from the server thread; Safari must be opened from the main thread."""
        self.loop.call_soon_threadsafe(self.present_link, link)

    def present_link(self, link):
        from rubicon.objc import ObjCClass

        try:
            url = ObjCClass("NSURL").URLWithString(link)
            ObjCClass("UIApplication").sharedApplication.openURL(url, options={}, completionHandler=None)
            print("fanyi: opened in the browser:", link.split("?")[0])
        except Exception as e:
            print("fanyi: could not open the link:", repr(e))

    def screens(self):
        """Called from the server thread for the glasses check: the screens the phone drives, read on the main thread."""
        import concurrent.futures

        got = concurrent.futures.Future()

        def read():
            try:
                from rubicon.objc import ObjCClass

                out = []
                for i, s in enumerate(ObjCClass("UIScreen").screens):
                    size, scale = s.bounds.size, float(s.nativeScale)
                    out.append({"w": int(size.width * scale), "h": int(size.height * scale), "hz": int(s.maximumFramesPerSecond), "main": i == 0, "name": ""})
                got.set_result(out)
            except Exception as e:
                got.set_exception(e)

        self.loop.call_soon_threadsafe(read)
        return got.result(timeout=3)

    def keep_awake(self, on):
        """Called from the server thread; the idle timer belongs to the main thread."""
        self.loop.call_soon_threadsafe(self.set_awake, on)

    def set_awake(self, on):
        from rubicon.objc import ObjCClass

        try:
            ObjCClass("UIApplication").sharedApplication.setIdleTimerDisabled_(bool(on))
            print("fanyi: screen stays on" if on else "fanyi: screen may sleep again")
        except Exception as e:
            print("fanyi: could not change the screen timeout:", repr(e))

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
