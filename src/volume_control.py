import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

class VolumeControl:
    def __init__(self):
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))

        self.min_vol, self.max_vol = self.volume.GetVolumeRange()[:2]

    def set_volume(self, vol_percent):
        vol = np.interp(vol_percent, [0, 100], [self.min_vol, self.max_vol])
        self.volume.SetMasterVolumeLevel(vol, None)

    def get_volume(self):
        current_vol = self.volume.GetMasterVolumeLevel()
        vol_percent = np.interp(current_vol, [self.min_vol, self.max_vol], [0, 100])
        return vol_percent


    
    
    