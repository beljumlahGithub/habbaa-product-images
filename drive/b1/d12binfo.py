import sys,os
src=open('info.py').read().split("if __name__ == '__main__':")[0]
exec(src)
exec(open('d12bcontent.py').read().split("BAN = [")[0])
for k,v in D.items():
    P[k]=v; PACK[k]=v['pack']; SHORT[k]=v['short']
for k in D:
    m=f'{B}/ai/{k}_1.jpg'
    if not os.path.exists(m): print('no main',k); continue
    features(k,m,f'{B}/ai/{k}_7.jpg'); pack(k,m,f'{B}/ai/{k}_8.jpg')
print('done')
