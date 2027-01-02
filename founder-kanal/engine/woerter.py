"""Wortzeiten aus stimme.mp3 -> woerter.json.  Aufruf: python3 engine/woerter.py videos/NN-name"""
import sys,os,json,wave,subprocess,numpy as np
from faster_whisper import WhisperModel
os.chdir(sys.argv[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','stimme.mp3','-ac','1','-ar','16000','_16.wav'],check=True)
a=np.frombuffer(wave.open('_16.wav').readframes(10**9),np.int16).astype('float32')/32768
s,_=WhisperModel('small',compute_type='int8').transcribe(a,language='en',word_timestamps=True)
w=[(round(float(x.start),2),round(float(x.end),2),x.word.strip()) for q in s for x in q.words]
json.dump(w,open('woerter.json','w'));os.remove('_16.wav')
print(' '.join(f'{x[0]}|{x[2]}' for x in w))
