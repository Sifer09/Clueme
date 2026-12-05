from clueme.config import Config

def test_config_dataclass_fields():
    config = Config(
        api_key="test", base_url="https://example.com/v1/",
        model="vision-model", capture_hotkey="alt+enter",
        quit_hotkey="ctrl+alt+q", reset_hotkey="ctrl+alt+r"
    )
    assert config.model == "vision-model"
    assert config.capture_hotkey == "alt+enter"
