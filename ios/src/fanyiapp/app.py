"""iPhone app: run the fanyi server inside the app and show it in a web view."""

import toga


class Fanyi(toga.App):
    def startup(self):
        from fanyi import mobile

        data = self.paths.data
        data.mkdir(parents=True, exist_ok=True)
        url = mobile.start(str(data), platform="ios")
        print("fanyi server started at", url)
        self.main_window = toga.MainWindow(title="fanyi")
        self.main_window.content = toga.WebView(url=url)
        self.main_window.show()


def main():
    return Fanyi("fanyi", "app.fanyi.fanyiapp")
