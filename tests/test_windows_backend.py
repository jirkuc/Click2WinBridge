from clickbridge.keys import WindowsBackend


def test_windows_key_mapping():
    assert WindowsBackend.virtual_key("k") == ord("K")
    assert WindowsBackend.virtual_key("7") == ord("7")
    assert WindowsBackend.virtual_key("Left") == 0x25
    assert WindowsBackend.virtual_key("Enter") == 0x0D
    assert WindowsBackend.virtual_key("F5") == 0x74


def test_windows_unknown_key_rejected():
    import pytest
    with pytest.raises(ValueError):
        WindowsBackend.virtual_key("not-a-key")
