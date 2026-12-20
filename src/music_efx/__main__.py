import signal

from music_efx.data import MusicEFXData
from music_efx.ui import MusicEFX


def main():
    root_music_folder = MusicEFXData.get_default_root()
    app = MusicEFX(root_music_folder)

    def shutdown_on_sighup(_signum, _frame):
        app.exit()

    signal.signal(signal.SIGHUP, shutdown_on_sighup)
    app.run()


if __name__ == "__main__":
    main()
