import sounddevice as sd
import soundfile as sf

def record_audio(filename="answer.wav", duration=6, samplerate=16000):
    print("Recording...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    sf.write(filename, audio, samplerate)
    print("Recording complete")
    return filename
