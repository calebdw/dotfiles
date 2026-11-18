import shutil

from gi import require_version

require_version("Nautilus", "4.1")

from gi.repository import GObject, Gio, Nautilus


class OpenTerminalAction(GObject.GObject, Nautilus.MenuProvider):
    def _local_dir(self, file):
        location = file.get_location()
        if not location:
            return None
        return location.get_path()

    def _default_terminal_id(self, launcher):
        try:
            process = Gio.Subprocess.new(
                [launcher, "--print-id"],
                Gio.SubprocessFlags.STDOUT_PIPE | Gio.SubprocessFlags.STDERR_SILENCE,
            )
            _ok, stdout, _stderr = process.communicate_utf8(None, None)
            return (stdout or "").strip()
        except Exception:
            return ""

    def _command(self, path):
        launcher = shutil.which("xdg-terminal-exec")
        if not launcher:
            return None

        ghostty = shutil.which("ghostty")
        if ghostty and "ghostty" in self._default_terminal_id(launcher):
            return [
                ghostty,
                "--gtk-single-instance=false",
                f"--working-directory={path}",
            ]

        return [launcher, f"--dir={path}"]

    def _launch(self, path):
        command = self._command(path)
        if not command:
            return
        launcher = Gio.SubprocessLauncher.new(
            Gio.SubprocessFlags.STDOUT_SILENCE | Gio.SubprocessFlags.STDERR_SILENCE
        )
        launcher.set_cwd(path)
        launcher.spawnv(command)

    def _make_item(self, name, label, path):
        item = Nautilus.MenuItem(
            name=f"OpenTerminal::{name}",
            label=label,
            icon="utilities-terminal",
        )
        item.connect("activate", lambda _menu: self._launch(path))
        return item

    def get_background_items(self, *args):
        folder = args[-1]
        path = self._local_dir(folder)
        if not path:
            return []
        return [self._make_item("background", "Open in Terminal", path)]

    def get_file_items(self, *args):
        files = args[-1]
        if len(files) != 1 or not files[0].is_directory():
            return []
        path = self._local_dir(files[0])
        if not path:
            return []
        return [self._make_item("selection", "Open in Terminal", path)]
