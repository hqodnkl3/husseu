import cv2,subprocess,os
c=cv2.VideoCapture('cur.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i cur.mp4 -map 0:v -map 1:a -c:a copy -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset slow -crf 19 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart asyad-05b.mp4'.split(),stdin=subprocess.PIPE)
i=k=0
while 1:
    ok,f=c.read()
    if not ok:break
    g=f'r/o/{i:05d}.jpg'
    if os.path.exists(g):f=cv2.imread(g);k+=1
    p.stdin.write(cv2.cvtColor(f,cv2.COLOR_BGR2RGB).tobytes());i+=1
p.stdin.close();p.wait();print(i,k)
