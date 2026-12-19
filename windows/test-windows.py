"""Smoke-test the public ReadyClip installer on a disposable Windows runner."""
import hashlib,json,os,subprocess,sys
from pathlib import Path

setup=Path('ReadyClip-3.0.0-Windows-x64-Setup.exe')
with setup.open('wb') as target:
    for part in ('aa','ab','ac'):
        target.write(Path('windows/installer.'+part).read_bytes())
digest=hashlib.sha256(setup.read_bytes()).hexdigest()
assert digest=='ca86a8bb7fc93e5dd02895e8c3f38d3144f479c5ddab638eee9e605f827e1891'
print('Verified installer',digest,flush=True)
subprocess.run([str(setup.resolve()),'/S'],check=True,timeout=90)
app=Path(os.environ['LOCALAPPDATA']) / 'Programs' / 'ReadyClip'
assert (app/'ReadyClip.exe').is_file() and (app/'Uninstall.exe').is_file()
engine=app/'Engine'
ff=engine/'_internal'/'ffmpeg.exe'
probe=engine/'_internal'/'ffprobe.exe'
temp=Path(os.environ['RUNNER_TEMP'])
clip=temp/'rc-test.mp4'
subprocess.run([ff,'-v','error','-y','-f','lavfi','-i','testsrc2=s=320x180:r=15:d=69','-f','lavfi','-i','aevalsrc=sin(880*PI*t)*if(lt(mod(t\\,10)\\,1)\\,0.90\\,0.012):s=48000:d=69','-c:v','libx264','-preset','ultrafast','-c:a','aac','-ac','2',clip],check=True)
with subprocess.Popen([str(engine/'ReadyClip.Media.exe')],cwd=engine,stdin=subprocess.PIPE,stdout=subprocess.PIPE,encoding='utf-8',env=dict(os.environ,PYTHONIOENCODING='utf-8')) as p:
    def call(seq,method,*args):
        print('Testing',method,flush=True)
        print(json.dumps(dict(id=seq,method=method,args=args)),file=p.stdin,flush=True)
        events={}
        for line in p.stdout:
            data=json.loads(line)
            if 'event' in data:
                events[data['event']]=data['value']
            elif data.get('id')==seq:
                assert 'error' not in data,data
                return events
        raise RuntimeError('Worker exited early')
    try:
        call(1,'add',[str(clip)])
        found=call(2,'analyze',3,3,5)['analysis'][0]['cuts']
        assert found
        print('Highlights',len(found),flush=True)
        cuts=[dict(path=str(clip),start=s,end=s+n) for s,n in [(20,8),(0,9),(47,8),(9,9),(58,9),(28,8),(38,9)]]
        result=call(3,'exportNamedReels',json.dumps([cuts]),'Cinematic',30,'high-hevc','ReadyClip-test',str(temp))
        reel,=map(Path,result['outputs'])
        assert reel.is_file() and reel.is_relative_to(temp),reel
        streams=json.loads(subprocess.check_output([probe,'-v','error','-show_streams','-of','json',reel]))['streams']
        for codec in ('hevc','aac'):
            track=next(t for t in streams if t['codec_name']==codec)
            assert abs(float(track['duration'])-60)<0.15,track
        subprocess.run([ff,'-v','error','-xerror','-i',reel,'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
        assert any(subprocess.check_output([ff,'-v','error','-xerror','-i',reel,'-map','0:a','-f','s16le','-']))
        print('Decoded 60s HEVC and AAC through EOF')
        social=call(4,'exportNamedReels',json.dumps([cuts]),'Cinematic',30,'social-instagram-fit','ReadyClip-social',str(temp))
        out,=map(Path,social['outputs'])
        assert out.is_file() and out.is_relative_to(temp)
        stream=json.loads(subprocess.check_output([probe,'-v','error','-select_streams','v:0','-show_streams','-of','json',out]))['streams'][0]
        assert stream['codec_name']=='h264' and (stream['width'],stream['height'])==(1080,1920) and abs(float(stream['duration'])-60)<0.15
        subprocess.run([ff,'-v','error','-xerror','-i',out,'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
        assert any(subprocess.check_output([ff,'-v','error','-xerror','-i',out,'-map','0:a','-f','s16le','-']))
        print('Decoded 60s social video and audio through EOF')
    finally:
        p.stdin.close()
        p.wait(timeout=30)
