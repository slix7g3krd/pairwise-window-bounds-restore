import pytest
import desktop.winbounds as mod

CASES = [
    ("wbd_visible_check", (1,)),
    ("wbd_scale_archive", (1,)),
    ("wbd_maximized_flag", (1,)),
    ("wbd_config_clamp", (1,)),
    ("wbd_normal_fallback", (1,)),
    ("wbd_monitor_enum", (1,)),
    ("load_winbounds", (1,)),
    ("build_winbounds", (1,)),
    ("render_winbounds", (1,)),
    ("validate_winbounds", (1,)),
    ("metrics_winbounds", (1,)),
    ("audit_winbounds", (1,)),
    ("fallback_winbounds", (1,)),
    ("determinism_winbounds", (1,)),
    ("replay_winbounds", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
