import ctypes, numpy as np, espeakng_loader as E
lib=ctypes.CDLL(E.get_library_path())
CB=ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.c_void_p)
buf=[]
@CB
def cb(wav,n,ev):
    if n>0: buf.append(np.ctypeslib.as_array(wav,shape=(n,)).copy())
    return 0
lib.espeak_Initialize.restype=ctypes.c_int
SR=lib.espeak_Initialize(1,0,E.get_data_path().encode(),0)
lib.espeak_SetSynthCallback(cb)
def say(text,voice='en-us+f4',rate=170,pitch=90,rng=80):
    buf.clear()
    lib.espeak_SetVoiceByName(voice.encode())
    lib.espeak_SetParameter(1,rate,0); lib.espeak_SetParameter(3,pitch,0); lib.espeak_SetParameter(4,rng,0)
    b=text.encode()+b'\0'
    lib.espeak_Synth(b,len(b),0,1,0,0,None,None); lib.espeak_Synchronize()
    return np.concatenate(buf).astype(np.float32)/32768 if buf else np.zeros(1,np.float32)
