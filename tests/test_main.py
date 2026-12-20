import signal
from unittest.mock import patch

from music_efx.__main__ import main


def test_sighup_requests_app_exit():
    with (
        patch("music_efx.__main__.MusicEFXData.get_default_root"),
        patch("music_efx.__main__.MusicEFX") as app_class,
        patch("music_efx.__main__.signal.signal") as set_signal_handler,
    ):
        main()

    app = app_class.return_value
    set_signal_handler.assert_called_once()
    assert set_signal_handler.call_args.args[0] == signal.SIGHUP

    shutdown_handler = set_signal_handler.call_args.args[1]
    shutdown_handler(signal.SIGHUP, None)
    app.exit.assert_called_once_with()
    app.run.assert_called_once_with()
