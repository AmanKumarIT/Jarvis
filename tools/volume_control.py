from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


def _set_scalar_volume(scalar):
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(
        IAudioEndpointVolume._iid_,
        CLSCTX_ALL,
        None
    )
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume.SetMasterVolumeLevelScalar(scalar, None)


def _get_scalar_volume():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(
        IAudioEndpointVolume._iid_,
        CLSCTX_ALL,
        None
    )
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    return volume.GetMasterVolumeLevelScalar()


def set_volume(percent):
    try:
        percent = max(0, min(percent, 100))
        scalar = percent / 100

        _set_scalar_volume(scalar)

        return f"Volume set to {percent} percent"

    except Exception as e:
        print("VOLUME ERROR:", e)
        return "Failed to set volume"


def change_volume(delta):
    try:
        current = _get_scalar_volume()
        new_volume = max(0.0, min(1.0, current + delta))

        _set_scalar_volume(new_volume)

        percent = int(new_volume * 100)
        return f"Volume set to {percent} percent"

    except Exception as e:
        print("VOLUME ERROR:", e)
        return "Failed to change volume"