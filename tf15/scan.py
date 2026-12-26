from tf15 import *
print(err);M={}
for s in SH:
    if s[2]!='C':continue
    k=s[3];a,b=s[4],s[4]+(s[1]-s[0])*s[5]
    if k not in M:M[k]=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','quiet','-i',FT+k+'.mp4','-vf','scale=48:27','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,27,48).astype(int)
    v=M[k][int(a*30):int(b*30)];m=v.mean((1,2))
    if m.min()<16 or m.min()<.45*np.median(m):print('DARK',k,round(s[0],1),m[::9].round().astype(int).tolist())
    d=np.abs(np.diff(v,axis=0)).mean((1,2));j=[(round((i+1)/30,2),round(x)) for i,x in enumerate(d) if x>14 and x>4*(np.median(d[max(0,i-4):i+5])+1)]
    if j:print('CUT',k,round(s[0],1),round(b-a,1),j)
    if len(d) and np.median(d)<.03:print('STILL',k,round(s[0],1))
