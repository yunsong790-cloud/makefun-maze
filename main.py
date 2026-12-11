import sys,glob,os
from collections import deque

def rd():
    fs=glob.glob('/input/*')
    return open(fs[0],encoding='utf-8').read() if fs else sys.stdin.read()

def wr(s):
    os.makedirs('/output',exist_ok=True)
    fs=glob.glob('/input/*')
    open('/output/'+(os.path.basename(fs[0])[:-3]+'.out' if fs else 'out'),'w').write(s)

def main():
    lines=rd().splitlines()
    t=int(lines[0]);p=1;out=[]
    for _ in range(t):
        while p<len(lines) and not lines[p].strip(): p+=1
        r,c=map(int,lines[p].split());p+=1
        g=lines[p:p+r];p+=r
        sr=sc=er=ec=-1
        for y in range(r):
            row=g[y]
            x=row.find('S')
            if x>=0: sr,sc=y,x
            x=row.find('E')
            if x>=0: er,ec=y,x
        dist=[[-1]*c for _ in range(r)]
        dq=deque([(sr,sc)]);dist[sr][sc]=0
        while dq:
            y,x=dq.popleft()
            if (y,x)==(er,ec): break
            dd=dist[y][x]
            for ny,nx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if 0<=ny<r and 0<=nx<c and dist[ny][nx]<0 and g[ny][nx]!='#':
                    dist[ny][nx]=dd+1;dq.append((ny,nx))
        out.append(str(dist[er][ec]))
    wr('\n'.join(out))

main()
