import pytest
from manim import tempconfig


@pytest.fixture(autouse=True)
def manim_test_config(tmp_path):
    with tempconfig(
        {
            #"media_dir": str(tmp_path / "media"),  # keep output out of your project
            #"media_dir": "media",                  # keep output in 'media'
            "quality": "low_quality",              # fast rendering
            "preview": False,                      # never open a video player
            "progress_bar": "none",
            "verbosity": "WARNING",
            "disable_caching": True,               # no stale partial-movie cache
            #"write_to_movie": False,               # skip video output if you only need the scene to run
            #"save_last_frame": False,
        }
    ):
        yield