# faixa de texto em perspectiva <-> faixa reta (altura H, largura normalizada pela altura local)
import numpy as np
from scipy.ndimage import map_coordinates
class Band:
    def __init__(s, xa, xb, top, bot, H=30, m=5, hscale=True, p=1.0, href=None):
        s.xa,s.xb,s.top,s.bot,s.H,s.m=xa,xb,top,bot,H,m
        xs=np.arange(xa,xb+1,0.25); h=np.array([bot(x)-top(x) for x in xs])
        href_=href or H; du=(href_/h)**p*(H/href_) if hscale else np.ones_like(h)
        u=np.concatenate([[0],np.cumsum((du[1:]+du[:-1])/2*0.25)])
        s.xs,s.u=xs,u; s.W=int(np.ceil(u[-1]))
    def x_of_u(s,u): return np.interp(u,s.u,s.xs)
    def u_of_x(s,x): return np.interp(x,s.xs,s.u)
    def rect(s, arr):
        H,m=s.H,s.m; uu=np.arange(s.W)+0.5; X=s.x_of_u(uu)
        t=np.array([s.top(x) for x in X]); b=np.array([s.bot(x) for x in X]); sc=(b-t)/H
        v=np.arange(H+2*m)-m+0.5
        Y=t[None,:]+v[:,None]*sc[None,:]-0.5
        XX=np.broadcast_to(X[None,:]-0.5,Y.shape)
        if arr.ndim==2: return map_coordinates(arr,[Y,XX],order=1,mode='nearest')
        return np.stack([map_coordinates(arr[...,c],[Y,XX],order=1,mode='nearest') for c in range(arr.shape[2])],-1)
    def unrect(s, strip, shape):
        """strip (H+2m) x W(any >= ) -> mapa no painel; fora da faixa = 0"""
        H,m=s.H,s.m; hh,ww=shape[:2]
        out=np.zeros((hh,ww)+strip.shape[2:])
        Y,X=np.mgrid[0:hh,0:ww].astype(float); Xc=X+0.5; Yc=Y+0.5
        t=np.array([s.top(x) for x in Xc[0]]); b=np.array([s.bot(x) for x in Xc[0]]); sc=(b-t)/H
        V=(Yc-t[None,:])/sc[None,:]+m-0.5
        U=s.u_of_x(Xc)-0.5
        ok=(V>=-0.5)&(V<=H+2*m-0.5)&(Xc>=s.xa)&(Xc<=s.xb)
        def samp(a): return map_coordinates(a,[V,U],order=1,mode='constant',cval=0)
        if strip.ndim==2: r=samp(strip)
        else: r=np.stack([samp(strip[...,c]) for c in range(strip.shape[2])],-1)
        r[~ok]=0
        return r, ok
