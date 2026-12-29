# Малый голос RU | Python 3.9+ | inspired by rockyfellr/small-tts
# New weights learned from synthetic speech, not the English weights.
# Voice: CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/
# Teacher: https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/ruslan/medium
# RUSLAN: L. Gabdrakhmanov, R. Garaev, E. Razinkov https://ruslan-corpus.github.io/
import sys,re,random,wave,base64,zlib,array
from math import tanh,sin,pi,log2
V='aoeuiyAE'
P=' '+V+'pbtdkgfvszxmnrljSZXCh'+'PBTDKGFVWYHMNRL'
soft=dict(zip('pbtdkgfvszxmnrl','PBTDKGFVWYHMNRL'))
N=len(P)
letters='аоуыэяёюие'
cons=dict(zip('пбтдкгфвсзхмнрлйшжщчц','pbtdkgfvszxmnrljSZXCh'))
vow=dict(zip(letters,'aouyEaouie'))
accent={}
for w in zlib.decompress(base64.b85decode(b'c-lo)Ns^;F6ugS=e+o8=V8w=|Bg!BnBclOHv<vE+uz#kYx))?VH0zCOt@-Xm3)BT)qKi&?^AWwY9k3mA)}-Y}-@+;UHaOAiTMM{Xc_-DbU<St06YRb<57EDDC6rus3{I%aWZ$d#Wz1AM`Zkdh<^p|H5Hr;nHrs$cT)~unPODGiY;RoUjTR~l7!yVnyPrzu^x@C$Ff`1uNuU^di8Vu-qD<QFm=mSb9*2n<jOj_MhIkvwkCom-50G3dR1T46!adOWN+DO`*4UtyLa94QAB3wGW@j8i%7#K1&}}<~nE?mFeNNs_VLOGdgRUHaEviB(C>-Dxq9l~b$B0};#A;YD1VR|`yVxt19i$5D)PZdWlNHJbZF}K2FlrUV(DX6fPS&8~52t+qVF7@i8ZoH)UKCsec+jA_;k(N<1RbwW5RW)$PSNp>cAcU5A@s2+cmdvrE6_D;cjaOOEOaBs_6CCvk+&M+GVWJFyTGed<%Rx{;x7G<@tuITX=}vYs3v=y8A2<@%71bYBh*joaHviD2GUezBF#v;KtE&WYuDu+*BQH2Ix#9a4qR(gdW0Js<PL5R3Uf73^02|E!e4?$N42c{rS_mxjE#+g4~;{tRLW|3Afov5SJuwTf>$xZm&NG2DY%OmgKD!dFlzyv)eI61LyfP+2Zfta84vP-9&6Hk$sL1XstyZHRm{}W)cDod4pDYU>}obm$C!)_ef7via56`6MA%f8oPw9%z*zNmCwINAPribat5=;S^Y|yzY5x7VA_re7?7)x#G!Y6Ze2k@_4}KNChzSZ}=uNRpwK|0|J-(0;riEu)W(JOx*?&I5)+;C2uiikbAS`9|&^REIlGUjyz=qTUvgB-?Ygdp%GQ!C&$OQJ?!!16AIqKcpFX1YSv@xOilyL1+!ug#XAbR~*3J}r<@!^^~^Qddb7ZhH|9JC1JoiD;wIAg78yl}p`ak)_ALo)&&LFW+afHWZ{3Q6H!8=}frYljf<63VtXi15YVfK)C?7i0$V-3Z48s**B`fZO?QHd_r!wz?1c=t?<Uf4ES$8h<2Ih#nE*buS52=s{2Nne9D8)$2zLiTd^0>f6K?yN_4l&EZ$xtYsYN1`0Pcg_Su!^#6SlBMQ+EZ6d8ADfnH4q4ouQNj7YNodAspcQYI(40P`j0b%lz&=hbYa4<q8uw`au49N#ocFYQK6*BU|u}Cf%g2W7gSZB(dD_aujT)7WaIm<{jlc3<41%;grvIBk_|A9@gjc0|Ok+}vW(ZUTVH4`xF*thW}W|L?I(C*M{wpPsH3p<7$(?AM=Q3y#NJWTd$)hyGHQT|FBHcVFvNUWtHJPO|{yF60HAwo$}zswCW1m+}h$46%8#0_nW%AB~qUDji$3paLqR^l1y0FbO4=<YKEJeQ-TTq%yu4cE=Vap6@TWHNPtijI-7E;)LR`Zv<&XnI~V8d~EZ<VcwEue`h|J6T3;JP3)a1vC1vNnb|e6!k%{BA6TV4l(@j0H3@MIw8=b?Cj31W77v{s1OoX;g^VQI+7W3U6bhohw%PoHjFs)Y8YKR|KP94PDoX0>QMJ^yNVzI8}*0>fU#970$ndI9I#+Ol6(if9wOD$X==uSVVxT5bxCZe#1W8Q8zMb*C>KfTj6IV=4A3W%3X)J0z6e*5&gx&7s~&YfF^~ZmpdV|MKyK$x)U4Fx!61whYEB0Ftj7vY*qw46VG-PPtn5L!A)R7*{~$9a+iu*1zQIgzI!Pg%%WK3u5w1dN3zo{7LT};`(5HwX!pkPXTT?(a=4yB>Kz9k&^~LUK)(D(**v3LRx$@uCN3K|INT>*i1SG@a+^5K;a~JCgWS%%*4!kU~pCv{nj+A3nUV`b3fXs5{>o`kvGx!eyhRO1Y{MLzFKiOYD*?CEy6-_iqrY$m+o~iV#oe!Bm$RaxkeoKvJ{q(^$Hyl12*GAxm6fCew1Gp97IU*mDIhy0~l_QH{CM<Y?*J2sESX6Tg9|%VA#k8X~Eq5uF(NmX8@~s8V@(Ika=Cbld{-<-b#k4;N3%o%7Kz!m+h1ZdI;#spDh^rQc*A_N~!&V*CfU>ki6xwH4TLD)ysDNwB2T@Q==4*#y0%(*dg<;ir^~wp1<cu77#_*;~P?Pr5WU(y{#`=tx3GjkH5as`LX*)L')).decode('cp1251').split():
 accent[w.lower()]=next(i for i,c in enumerate(w) if c.isupper())

def word(w):
 mark=w.find('́')-1;w=w.replace('́','')
 if mark<0:
  src=w
  w={'сегодня':'севодня','что':'што','чтобы':'штобы','счёт':'щёт','его':'ево','него':'нево','чего':'чево','ничего':'ничево','солнце':'сонце','сердце':'серце','здравствуйте':'здраствуйте','конечно':'конешно','мягкий':'мяхкий','лёгкий':'лёхкий','лестница':'лесница','счастье':'щастье','праздник':'празник','здравствуй':'здраствуй'}.get(w,w)
  if len(w)>=4 and w.endswith(('ого','его')) and w not in ('много','строго','дорого','итого','убого'):w=w[:-2]+'во'
  if w.endswith(('ться','тся')):w=w[:w.rfind('т')]+'ца'
  vs=[i for i,c in enumerate(w) if c in letters]
  if 'ё' in w:mark=w.index('ё')
  elif vs:
   pos=accent.get(src,accent.get(w))
   mark=pos if pos in vs else vs[-2 if len(vs)>1 else -1]
 out='';st=[];prev=' '
 for i,c in enumerate(w):
  if c in 'ьъ':
   if out and c=='ь':out=out[:-1]+soft.get(out[-1],out[-1])
  elif c in letters:
   if c in 'яёюеи':
    if prev in letters+'ьъ ':
     if c!='и' or prev=='ь':out+='j';st.append(0)
    elif out:out=out[:-1]+soft.get(out[-1],out[-1])
   a=vow[c];strong=i==mark
   if not strong:
    if c in 'ао':a='A'
    if c in 'яеэ':a='i' if i<len(w)-1 or c!='я' else 'A'
   if prev in 'жшц' and a=='i':a='y'
   if a=='e' and prev in 'жшц':a='E'
   out+=a;st.append(int(strong))
  elif c in cons:
   a=cons[c]
   if out[-1:]!=a:out+=a;st.append(0)
  prev=c
 pairs=dict(zip('bdgvzZBDGVY','ptkfsSPTKFW'))
 s=list(out)
 for i in reversed(range(len(s))):
  if i+1==len(s) or s[i+1] in 'ptkfsSxPTKFWXCh':s[i]=pairs.get(s[i],s[i])
 return ''.join(s),st

def parse(text):
 c=' ';s=[0];join=False;num='ноль один два три четыре пять шесть семь восемь девять'.split()
 for w in re.findall('[а-яё][а-яё́]*|[0-9]|[.!?,;:…—\\n]+',re.sub('\\+([аоуыэяёюие])',r'\1́',text.lower()))+['.']:
  if w[0].isdigit():w=num[int(w)]
  if w[0] in letters+'ьъ' or w[0] in cons:
   a,b=word(w)
   if not a:continue
   if len(c)>1:
    if c[-1] in 'vzdb' and a[0] in 'ptkfsSxPTKFWXCh':c=c[:-1]+dict(zip('vzdb','fstp'))[c[-1]]
    if not join:c+=' ';s.append(0)
   join=w in ('в','с','к','у','из','на','за','по','о','от','под','над','без','не','и')
   if w in ('в','из','без','под','над','от','с','к'):a=''.join(cons[k] if k in cons else v for k,v in zip(w,a))
   if join:b=[0]*len(b);a=a.replace('a','A').replace('o','A').replace('e','i')
   c+=a;s+=b
  elif len(c)>1:
   yield c+' ',s+[0],w[0];c=' ';s=[0]
mean = [-4.69, -3.58, -3.4, -4.14, -5.23, -6.04, -6.47, -6.8, -7.08, -7.12, -7.01, -6.98, -7.03, -7.13, -7.31, -7.4, -7.17, -6.92, -6.89, -7.13, -7.54, -7.96, -8.25, -8.22, -7.84, -7.43, -7.18, -7.09, -7.3, -8.01, -8.89, -8.94, -8.91, -8.69, -9.07, -9.73, -10.61, -11.8, -12.24]
raw=iter(array.array("b",zlib.decompress(base64.b85decode(b'c-p<YNsnYno*!nr*;{>yEi-HFo^CFXh6D+M1O@1*8*lms`he0|Cw&3|0|6XL0DF46tFkIHB7A+D?WW&z@4?*2+eD!v!`<Iv_FsOBJ@Y7O%4Sg_cv(vJ4@7uIE<8)6n;1zVVyOfno~9DjUY2@soDnAeYWxs26VJRX#B;StmzNkwAhG|Is+1oC&t$tKcFCNK%g30ek_5y5N+r4HjOMzcL2TTz<c4HkKK{BG$wM*UnAU7*vebGnM=I$iW)h39%WQb|7$70Mn!{!AK?tg+MaFPlj2D$0<>Dzle>GZ{<d>uxk>^Qk(xy^6rrC#}j~(H|S^StBQPeYUv@B0~p^oS>>HJ#%rdZ`T$??b-C7KjcIvj~B#3`#nNQ!)-G6iGgvW*zdFG;5IkP_itvk`$vA80hB@JQlDk>qR%WEM}2D`pXXQ=}v`*3)U>gnuf@(9nb`3zdY(ta!q7j;uIdXkvfDBn!zhmhT;rmeBU|z#4CTB&<|9Ka!anZ(X!c3gh)3eJP)K%a(#`3Dyw3Aw{z*70e3JR5HEdMog$ccxKK~NiOAmA86`wK-gkGa!x6g_F{>x%91yH_EDx6Op4A~R-%l=SS~230;`g6L6xZ<ddCJYmSAld$*)^QTjnKmT-m5;$%%^?lw@9%_<qf<P@)hH+SG0cnM=kF(h=kQ()mPP;+h4@h2w%3#=Y{AWIt6U#`H?+Oa!}7n+=n3vXfWJ(3%G_QBGtgB-%7~ONq;zE9Y2#=84ovkcCMT7Q%)?gX8>4mRZqYr|Ky%o->(_m=^ADuC#WH$SS9iP>Q>28MpSA`13HkK*pqSp98u^vJaJ0rjmt7>C>h0btE(OB%_m5q_l7^#G;E@DwRVu6CxZrZ4GDK7!+vDxJ)9)fW{Lu0xSv-ELI_0TI0}hCla|w9TGy1ip1QJXdWtk{=ibD60xQ*Ek)1c)o4^qvzvK!O+kfyrHdYQeLxq`o_Im0T5wvLS?mbLA1<_&&pC_+9YpH~SF)Q!88qFbZrSp&LbhJFo3@#0?~GQ;k{F#7sg6vRDRiTrMU&pCMk$rhq>#T1X_~8Y(JnGHJiU6~%<9(^&Tq98bKjDglyIGde&?g!qVqos#W9TspR3#|TAZ|Kco&!_^6aTU8Cso1Tg&9qY{|z$V$jk1P^hj`^ElKZP@$b+krKIxtef3qKbRFLoH`aA!_1$*HkUl*MhZ)fZ)j&o1}gaL$*Hoiisps5e9e!tq(I2`(us4*i6v9#oH{i`I>?IrwvL?{*}zoUTp41CSTVW0TH*|_OO(eD3b%ox5$QMf8#G2zWm^*K$Yi;vI&+;E4Ue^XO-r+MxtmHxnM}LfvP~(K*=+pg;Y5J~ALm~ua}jZV)fZjoBI4U-BSWS!wS;72nuR&Gv_Zvf3pAcKy+qjkH`=9mRkJ=l{xpgQAJV%pC6#%DUZnCG{FN^iZLXDC>X`Y&<-nqfbquLlD!-KajP5%VH`JlY$_Zy?-d~9FaY7-8nj}_&_+{otON-rzn6_xMi;};FttM;<E!mvS<j*RW>dBX*RkfQBL<k~y@5T^-EGaP?&0Ld_sC2EHl0(w0WT2`n4$0)6%~YbY+&J1|Ha=6Dl&l>o6@Wg<%|fFLjrJ4>A=&wgu1p>%C=#`_Q>;}(YE1%uwRtjR&Png9SaGnEsB31JFme`Omsv)yI+qfC+$6f8iYB6GBt84016rnRXgB?d6$WJXG{>t3Q+=_CW@2^(LH|(l^_V>iO!QM*@~NR$?N70;nsPRTrTU35-xtp^@J?t8Z1$0nstQyseaw{P?0FI`BTMmlGYYCu<#L5sw2bAMyUZDyU6HmpAqf|Ag<%siDDOz5CHg2h4^j}0`emfBoE7CoaHND&wt%@Xb8V%LB?LN05sDQ-^Rys_lo98ZZY?X6Hid~{l7SI|at&#`<b4(?O=?~o>RHR0Q-`qt-@yCz1_;HAE)AKgX>6)%1imjJr|lfP0Ul@02U1SbY5%P-LdE_0z|1V`P*gpVf8w8Qu{NXVXFcRRr;@j4*XL;tlQ@8)3q*=5VpqtHGF=CWkobP)#Wzv$QzlgVv4D|^U`HjcV2}nS-TIm%Rn@G^hwMB=70D#obGiDU$U=(&1@gY3#PO*RW_d+r<j^w`dZJ_bAUdWTT8jvz>q1&OC6WY1aa(4HzL2O8Q%-2kuA!>1(?FD|ZQHfp<pn5idTD{sjAO`hww0u&7?5t}g0+;Dk?(m<5mzuJBBM+|yD$#a>j7Z8%{fONby-l0Nlh$C&^{)faBW~);b=J)dD3WB!6$SfU@gzYYeJn^3Ky6^sY>xBO^G>(!41?5H;Zg2cnvK@4S1O3FBcB(T3RY<F&D29PS&B<?5ax+B(EwdB`sSXQK-r>4$YxOHX+6<7$(yI!dA($$-fs>1XN;Sy=Gi_l%?k+K>&Ec+(wH-tWJ}n6fCPaE+8rQK-9NViV&>gV765YVX$?fLO>MqDsI4y{;C%$a#>0ytcsvC$}QRnQr1DQOt=6#hNMPk1<k94b(O4Y(0mn<JGIt8is&X1y9g~YQ*<Im7P64*{U}L2SzFbYUM4;Jlvw~f0~{HjgG9CgOOU#ZK!YMRAQyqg)<Sg*Tv+o$svHwAtyrVQ=vl)MIKd{QRvp2@q46=L=4^y3N(+2SNlZCrz*)(qs*;Qy&6-uU<69snWIrUEYFiA?LY8v>M0pFz)g=v?9ITG9L*7i9n9MfT4Tq2=Ry)Nd>HsiMFDXE8%aAB~1tPgs{QHq{Q4hd<1|jHp%uV6hB7~6yh4`siHjy0!rL|ltpve-7pZ!ZQgm#JU5CVV&K-?6G(nI}Qfe^M*br@8li=B9E5HsjiNPZ0%bP&NoDWAb_f(l!J^j^d~7Yf=flyd_S<(AA_KqO(A8BmB2rE(C%(1?_TTsYoG10g4ENW8-b0!=|mN_7b<2Z6Y7vLg-r5SLlHjD|*bKvdBr5=uaeqiMBqHp?4MyCJQu4|N}^1@*uL1dZl#fz~R?u7R_F7nb#AS~(yJp)v;V7luMX#v$<>YKa+?zL!agikFG8wL-JVH8oukK@tLG;+$HPqYIA$f;C3PN=)Ebi899f5>APO)pE2YBkw3UVF6`ovKpQ%Ywcu*sDVs!C@_kW&xn@i3sIGvX2mu{0RL$&-i2t~l5Q%8an!D2oC>r)$IT$_DA$gHf0RJHU<2Xp3|k^F6g7y-;4(T91mr)G17BLCq6>zW+ElYHA7z3Vz7i<C)Qx2N@P>YgEg2zspwcVPohN9L+4n2}Z3)r`ik}Nv#}a`mEq<|-^O!Yyjn|xkwQ~*sp<qy_p~Mz7HT%^q$pR%0T1<c!;{#fRc$aF4TEJK{r&<6=tJ)j1blszlb3#s_T|}Co(*j(_#3G<W`PKibR7~(d-HcX@oG+ZgVT02p;yT0pS<r1w{J^<xFyq3jg|GT}08@AfVi+FD<I2bpGCH9GF#!!H1(n2cK3qr!m{XqS4D*O6uRaoGh55sTE|?`L5-d{I)40}cXb&EUJNt8Xbix#Ut(TsZC>0K%Fdzh4a0+d_sOv@|Vc8+D5V^P^1dM9wipjMT1wh2;q~N2WF5osp4;o0L?}|tGAXFQ)TTc?yu?z%utImQ)hctsvlJ^5746GWI6nqCa0SExq0Pv77=UeWpwT+9eB)o_4V{8xXA*NlXJJ>BMcQurBosk$0c*786>{GskhR38bSmdf@cnF*z-f(__g1xg(ZMF*|wO#s}Q7<IRC<Cj6axI|fL`~b1k!@^6H5{h9l3yVWf*1SI+6F8Ws559rT_CM#ssmGDnc@m;W=nVz+8IO?Km)0=VwnXAY=V9!1rxK>WfE=*Osy7*ugaCfIKve(=r-VnFL2|U+k}Eg*XxS13UUvH44<1;sirbzD`#Lnu$vI(Rieq@b6|T!#0Yp2?|^v;i%kKiHh_2V2ZJo&vQ7}D5CQA80yFS%%qo{~2T(T~p$1n#0h9sWFwH38!j2GyMAYCciK>Cof=XtI#tOYyvn;P%$i<)?|EYCdK%dMYQ^=o4D})t^h)h&b0-$)Lh9;>1z92X&VcO|L>&##nT4jJX=PQ&y^gb_0$4te#-W4fABs`E3O@~iwl9z?by;2cA+MUJn*xFLKnIOR>K&!+366`w%#?K&bKlr38A)y_em>)!**^Xow*b2;|<k}olVZ>ws-r;sa9l`256#f_mR8HYKn-Mx6<}FkW^>vxXb*YD|lN7A3s!;|*H}%oJM{!KOpU5<ekc{AroD;2xd4QZzvg`iWX#!EyLZri||HuE5)tB!M`hmGll#}S@tC{kvpsqeRKGy}Xx(KKnN$cgoHZ^9c;@=O|*O9;dZ)g8u^H6aug>jE&Jo-~{(=tfMR-Jl{9a`64K;V(Ez1dNInm(80uC`afRZt<#cCqs9HH(QYe(P%nD|j879`T59^J67S=uQ29_IeK2_&+7lh;J(-r%u%Hvt5R4uFTJHr;s?2RV7dH3=SGmjoH|OAdKWX5%<5x$yW_3pRBqay2A$8e^JLu4S8Gb;eCLM0qxaAorAMP&hL5IK%?p%G&`)9d=4O=`I?j8vhwt|u5CcorvB&5EE^zZ?QHi4^(Bzue^{ROB-2^{vCtQ<vak)ENId$%L=f=>nrG!jp%zH29N>o?dky|_IXyByt=(S{DyrT&dC4|+L<+Z+AX|SBRVZMNja$UC7Yp4bncM?}@pXzDzKLfc^r0DN@del%a?{LuwfT##Y=kAyJ3;qxgk2z&hz|;4o{=80Pk=S6`B{x~O|PtmSFj?xT(S4PS~+>*=x!_ROO;cyg)TmaI_2;+H#_5xH5>WxAQGvJ2YlvT8FUBk124TRfd;G<l;Xr(ENQNz+RRJ8;rwXcCV3)_27$0T>4C8$KLo(MAWvJ#lp#vmI21A*CX>2wl3t!+^{G8UFpO4g(PF+6b(jV<CaCYEq~PfRy8K9h%FVFU1ioqG$N&LzUe4ki?YL`ESRN*$$|$T=M9;Y*4z*S?I%8c<Xc`^;3`EXSCR{QA+Es7BHPEY}NBZ{ud+kz7hUn@9Kz_zy#w^>*G6SQj6*d#7UP#RkMArZE(?0z!z5O%#U$~TqrG&b9kAMD+-0xXK)AvpKn=xKR^{@VZ6I$qzk4k7g&|h-@iSuXXbZqU)PB3W7$<sso)XL;XFw)PTYr0n-?PFB6zihQSTd;5t?GmoKP9K@35W;;Ww+RZ_Ldt9nl%o`~I*t`>-_VN9AgP#trm$CHf{T<-N7se0BlSflYonQl!|)@hT((`c{KO^cq;AWlgbfnvA14hXm4oOu=g53~5#8kzr`LD0_%kHw@}4(VrXy=+!?XtG4Gp8Ir>SMpb}VtVl`S0`n5q{NWT-zA`{%75eIT829Ky&yX?v(#<U<5?St8iA<Ycbb*t66ew))w)`PXil-1WCri6a+Rf8Ch)pkX<Dm=a_HghhhLnrr_y9*J%ETT)e3PsZENssgZ^Q;v-wkQix<&@2PBN3mViWC^4p|L+bV-Cxf(yr1FPUi82CGYIaJ{w;BJcY&+EY}3ycH2E*SzCZoCd-~|&{CT$;Ey%+?u*X{3)9^wb4?DhXOD~3pk4&akerto2ITv?$0=?8wqkk-pT+>fgv!B1}_h$Bf-fTa;KRDLDO?oIF1|YJ7p@yRGkSZ~3p7kZZtsdp@cot@pV(r|h-`|D$=JRHmYv}M`AD2|JZq&*4QFp&SRM)Z-KK}Ie*=)~Gr@5AVG{z0?Z}YyghwmSrGC*(<`{N<D(+mIZOP>JJ|NQx?jQGN4j&@_o)dAqyc#)G@QcIyWoDZH4YUZp7{>q%#LD_2-WP&~w5(*JI;snW(WOV|RI+#Euyn<DtCPkJ>O(1Zr+DPbR1{DfMFhcIo4=?YZ|4J|K4P=x5${No8^qtw(zf_sPSpUtXvR(7?+R#VlCpm5#Go{b5kxOA;j%6NU%*tXT{J!#VFa1*JShK+^VxGYas!!EW(@@hFgixOnpWKSk9uB|*da4>wT0=w7TD&p7=)x8nKrL`g;JYB8Hp#p$`4b5}<T`CwSQkx1>LezVJgbLx#N4X57FJ{|t!HzG(ZdYEV@8|_`_BthdO`QKQLZa+)cAz*G8tAOD!5A=?_tz*20KVxs0<;>NOfMDY;h@6)4HrZWw$O}z;i^gunvC45htkEiV5EQDC37eUw+_k=*{usIn$T$cOM)1{dp7Yo*xchS>$vxY<%0Cb}(O6J^Rn`pIX<g3ohdYK6-c?7S<v_Lm5_^=Q=|iQ(Du=V9#?ap{r!+bw=eFGhMw@7cr*wISKo*Cek^-^W$NDIf%e&?$y?`gH#`fG&V3wJ))za7DG(T`E_|ohE}U<7_%e4OnHV&hu7PPlA<(2)vb>U+6b>C<I))m&!<r=5Dj|bjmcw#&3@OoEulptN!4lvo!;t{HG%L5imk=t5`$($jh(9np!%I?aa}0%LWhF!6ar%b4*_`(4Gw!&yoX=qOXGQi5i<A<z~s=uHMmx|u>!q83H43E$S9nKsGH92n5T3Sv`URm@ZFLL0m~(<oKq@HEUqP|Xmzz&mptLXqRUMF9tMi$VGAL>NTS(=i-Ojl=W>QzqCw;2$6V1k&k9|TRtMA+VLH|plqs4j6tnlK;t;DoMk%Qth^D5>g2pdu?)TIx3-3_b2`cP29(b1>$7~l(JN?E(gbQ6(FHe@dVm?(NXtplE!NS3X>WT<C2L`r+U6(-`IHn%{3ifO=6xyvMubK!mzW{V#-{(Ow*y=#nHEg0`m|}_RLj9DRBn<*JnGE7gbK-^!9F7PQNEsL^UkII~>>Pw#a=<@{>Z=flXyH4n#DQ{wU|Il2nSl@Maw%giBreTh-fX+J+9-`<)<-cwmEx@99n9dD0{aEV5d}Uw2jGkg3+h540(wKQdEW8gF9B}mB4Q6`0N<eiT|wwY8P-$_29($5VzXP3AkDJU*$vEH^b376Kr`=^3|$RRT-*T1<_e;TGLMnIL47J3XvtnFc$}TB-(?LM%4-i+RDn24)t;(oVNHF`)t<t^GvWuP)9!(IR&{HcmkJE}vOYym3(POncFt-O1H5t-BNvmgOl7@HaO0PtV>1nT2@UbfXrc^`Gd@cA)&!uW+@xiF_?{Ii!YzfUCS753*`DBR#u$kXd<n<tR8~ZYxegSw5ebOxYsn;BbI@{zdoC~;HZ9Ulgjx@Esp@(INf{N95jYCeE;(ib^$R&!OYb$Zve8F{;;JfWUhZnXFwMREs9+#KCTngIUDt#-iN2})|M53kC;lO#P=LHoBc;1_tyR5kp{l<P18c@@N0yX{t<6WTAmmVy<od@mGc|JS$+~haKGm#`6(sHixiv$<m2C*{V62u!cxZ{1OGDu*=mc{jSR6uLZM@YGG2WR(47IZ!Gv*C0q~HJ^G+m~W&PJgUX=QUjxklC)Mvqy^YJGBEsFxf`_))-}o^5pNx}NbD>e88UiQE8?mddB#mAx&O@CIOZM#ma$9H~gn>AFTrP?$#PxzIh&YJC_r$s&J2lm*(o)TE2666G!;U5JGe4H_@`u9Uq(TT%G*HV=@`l3XZ!w+8=&p=#9bDz(eg>0H5FLRjR0RInvP&rKUj1t|ijFZdZ*^p9eF%uIGDU7@SAmKFCJ!GXUgS`5Tjt_gfy*yy`2ovPn|wnA+?rhsvoQ@C`DQ?UXSb%~GTLd4nVotv{+V&NACQ0}0t^>h?yToh2R(Y29teI*lBWcvHsyY<O4f7L5-IW3XJ5Uv|$K0om05(v=qY3Hg0samb;fT{{T)NON?YI>E+LLABIB8m?6^eqtNE89U2ePz7$70r4IqOQ;BF#1o44UU8EQl6u`NU(@o)~7B&1-{JVrU*)tuGfXpc!Bp6FhWC&iWggCUgmWfh_8d@@S4WY34Na#8WtvGT}4W0<;ATlDUdYTY@nwr^gZd<b5IF~-h-opiwJOFLtdY3R>?VQIRWU9j`H5*q+6xyIf%J*Rk-q%3<-?8XH2geJakZC<yuVPsx-vTR%$=`C4Wr$3SH)5HXZlbm*smC2r6JhI*815xxSiGwj&V$!9Vd?b-c~=@mbe{N#y}0$Yc$co*VQ?;K{?QCt29KBn&Br8A@s~_D!D0aiP7BQ<jUZ#sV`)0gjp%2N*y%(aIB#x~_yCG39n`J)kBx9umc^k%!j-1d&KUbb)zr8-;X&*&q@A7Dms>b<2-)DSEjG;tLQnd3YO4Ka?O!ftLiNc|B8b3w7~S6y?IY7`5;tiHqPnabhNmtkWtFfcootGwS)3GMhx;Xi!mss=oXo^H%f<Xkf3dJyQ*$Gvf4f(AG5MVubyt)^$9G+O3od1X!OyMD6JM^vuHF?{yoPUN{u4NY%LbF*Al7stU5WkWY518fx5?T3r|D9U}!vQ@IFu&ddVMkh-$B89r>0-5cl%l1y{5u1l<obETA;EeWj;X+i0=$2BPIWu5u~{?rtkYQb>2%#ezNLlBYmX@*QRc#o)Nvo4E{4wVK8lzCEaUy(EhsQ(N)kd%(&rlua=Q?u0Px%@UXZ*$1qD9@K#0D{=D2@pkf=8THJZJPl-r^#vlrE1IPx_<Wx`tHPj=<EIx{@k<ZQ~$#!Ud+XOBieZ%zUIGMPU>*20B-h=C)3(x(ew2Iz$a2_(@~K_P!@RbR~=vIa6U&+Ho;VcvH)*A*8Su?P&eu(pThf<K0NOK=Fd1OzK!~?9e2SUq<6&r^%1&HPuo^*KmDn@j$6V;()4P6tjjBfiV}Qp@<mYnge<;x)?A(b=D=m&DR&Lm|Ju-Z1nY6@%ka-AL{9bib;`b#K&+99Ev#4QviZ1-@omr$2tukaawfpk$67}Tt5-c_UQOP9bG?wqM3xpxGMz`L<WJMLpWF5X+*y85-hLa{9FB0PRo{RX0QHq7=R!h?P>pjVz$Gx6YEtDv(i)uBT)G+-qKG-1)3w@G>&7$BXA+vNV6Lh_pZ((s&cD2fk&Dfj4{Ep+d;ai$zb`Xahw#k@_Uyk5XEqa<co)=%?i^b&2u^!DRJ*!~v=4azkcK35aIS*|0sdKGtS+D>Q?>JktWt1h8M>Zs=m?z_gO7d|oWD`(M2@@JG(PG)@lCTn8aFsRTrr_6P^R8Zq4ox*KQ+>h?U3lEyJQ~uDBvULG_IR5xP-(dynIdGj5}aDFV|nmQBPBP8mO9whO0#e!)%!@>8#VD9|1tskm~qzVaYtydUCdbqv~b-V$Wgezfz|2yQ{iT5v_lN%D<KeIM&bg!|-YvXx!RcCjCHZ9Tx<kTlyAUNL(#ih~;`3cAgX?$!X$-lc7w`eUaN3%yKnW9aWxNwmv!9uPgZB0y$J2FKGUCm3glxh8oc&T9eQ7rnSN~n(ObJ-#(n(RNjcGD2tn)en%g7mpVeIq|=$nm$91+3i;wYr=F@~xsHOiXK1F4(EE-A6N%_B(W;(wAz9_b=(UPlvy8HNdGHV;Eqir-4sVBcO10|#zfD6PAqHh`e=$N%nczOdMyq=6bf|<gOn>1#G=*1INBv=ahJBcxhhlXC!;Dh6!+FDNZr4S~Hk`l6Ybnozn%YTj9v;eRbkn5?7MA~YCMBLAA>e00WzfpQV1G{Cu(`%bRFv3|A0XGFs7W8qg_f;fw&sH1Tq_-&CgGy^ES}*;v&>VFkQ37&#tHxgI|6sPYCnU_WXR@5DrS5+vS!^H(7?}{q7tpMPdX81K*p|qG!kOX#2O`L9rOEl!NT$CFpI8*Zy^k~(G*oIGcbz63?(}o10~V*m7?V3f*M{Om0((glsFyutW(QNe0jHV-J=@Hd;VR&EH?aI4Q8wxNt8>fsahiyq$Cn|d6L(68k#-ySbWabZQbFu=A;jnecY%P-SfE_52__cr^s_&w>-mS>Wh%^_GGp!seZ6#rCv#@nX?cVN0TJ{yzYxmVgb{HW-)0@pfG3WQ?MJd%HqV<MIbOtz3%ClJE(RrG(jr|NoNDo;5(tCfe+wPZDzBOhFu%RC=8>_xe*5`3$=?P@j5BrEq1K0P^%r?h7BowMW12G>OnygkWH+k(hz1ABzdhCHb$v;Ed6N*N^*)bq1?pu`;iR4f@)mtrdDenvRXHT5pG#Cs~u;MRyBP;_Y0&Rit8b9W+^x$Qpqf+Pr`-SqS~zgP?FfBGbGd*VsYILB>SB<F~L7ojL?P2{l#v8yRssa7K!*;ml-A@xFydP0WEzklLYGKB?myvY7JfESl4MPJ3=}M;U)9x=@A=0Lvcy+;=AV6N3PNq=2Z<ORe9;lHNVG&!MK)OAzQ?CQ0vd@{=KL=BAO*nennO~cYCn;s8JGE5gXXUAwQEb^r99I2q3HHkzM(NdcRiUonTN`ZM3zjvn+j7iCyRBBHJRJpkTJ2T07Td8s#zldN{0mo6bMRv|E0-GV=h(B*TY3K-yOIal0MH7Lxls2kM&wAd8bF#feaxWhUuT_yA4V@J9*>gRD5R&rH|Mx$<7Z>FJX`wFRBm6)lI6tC`J4dvAy{*N&}E>*AJ`4es)smA}*tf&p>ZhB_r@T--qD@>Pqle33Bab$%bvt<#31cz5ivK$Pn`H>C<&UAp+R+1a2F`$=6DKM0<$3K1jw<MmJ5{ulL2w@5SO{H1=R0#us3PH`btdh6Tv5!57ip;<S7w0>wX%q;p8yByUpHS2bI_BzI6%F!On+qRoyZ@6dL0ccvmMthCbQ;|$}(;?{QE3K|lP7;Nb>7@llROfAmO(Aqdk-}?@>#nc^JE!+r>F@0JgZcQCv<FcxiM0GgBxb`r-#I9+mb6axfwm*>-sW6fNt;a5e4$SXR->Pn!k%caYnwt}M<I_-WW?=XwI03x*i1v4ZCi^~*LAuQ(`MoI6HK{lo5ewmU6>axmJB_Y*t?+>+2&j+Q-sYmj|HwqICQkhb%eBS+kw^Bc->e!kFiXF@)o+JgG9^B@&XHF+m>eWF7wCj7g^e=_tL<$)k|$*D;nD9N0@_oc0JV6xNbk!+mf}<Y0k4sMw*(=^HW+Tzw|RM*I1&Iv^=IxGB~4|Z%$2`VAh}OQ7A2{TnqR|(Y!%Rqo>LMa^c-ZbZsv?)lhpLT2Hf87iJ`*Ao2*&9Mxr+A)(XN;y%NpgYjWi@(g~u;Dwl}=yGWqXsZ&GSctw-CXxa*!kw`~xPzM(70fD^fY-DrkzwddT9`9sRHCpbnhhq+YJg{=7OZQa3}tMTq}{^|6(AKAaK490PDRgRf+$gP@{fw0<>m4GK&h<lh|3j-*y7Xqq|e+(T9u~jom=<FO*{*(fVz$1XWnQK0unQ;m>j&xy3-)z0RJIAC|*H4qO=X(3w-I&d=B;j#vrGqRxl#eJeyH$#XJ%wF}o8}j<FACr!8wqS@!}SvIO0m*1+I`P(eqzX8O3Ue3n71ZgJgz1)6fv@ES!gVFi=)EUsT0+0ykJEu4`Tw~3!NPZ(R2eD<VygvRD#adkn3!o-YVK2{>%r*{;HdtUnd)NgW@Q9(F^gBK^6n0-S?&n2gmU*RsZF22XgxtF=i4^2}F4+clkErgv~kB4h-VP)v#q!+9}BfO`^&mWhbY_wQMtEC;#SY(n!<^`UsCNwEKVPYT|P2Y*i%Zux2Q^jK50|4|?9-_RI%=H9`-bCd(e}oZJGm-Sn0ojkPW2W_4A7a+|ly}jbAcWM|)6^wx8~-Ypk|Pmh5P+9G1e@xXTpicVaF?<r=0IZNQ^#|Y;feegLnXWiV^?L9*<n1Q8&Y=!yU8=%DgMS#DI*xI3i{OfFEu3fSQtC&CFyP05?-Cs_K?b`Pi)%+$dFRTMiVor;}*w5t(*%ZgSJU-fg()2=iPhI7k%P=GhTA!Ko&@&qd3FoNtHD8f0#jNY!@n|??Cs5@HnfB?DVh%K*7ANXmt?tV|*hjm@kqb;MA3^MWw|9-=E_TkzG{7=YRsH({4knqezeOfT&il6`7+E*6(JtXgJB;7=BkW_>WlhxaQOTiB@OM9>O_r+Z-CQq)IOHeqtj{7rC+Vw<HWomY5f_9{-WHSFZMc4B55Et}M~8dET#Iq9|9<rTk5CqvV7oh;=zWeaqm!tBqTt3*D)O23fa(?k{xYY-BYl8$088u6^t)J$?AZwiBsa=h95NQxldT<02o<Wa4b16)oyAjY=uAq`uM1#|OHZ*A0zJnM8LoZi1m&n&(rV7+h2hxI9mTs)d+yU$gl`4}wTic^ohMi?M^1Vm8mmFhaCI{ifEsQ8fe#c~iUL<CfM#P-v-i6`QfP7jN_=cJC<qH1oB53!P*ICmJ5w>GbiDRU;w=Rd~Y4T7OBk9!2{$U1)-M7a8tgk^*+wJ$3Wx(_WbQ+DM<>JC5(+uo`)h`gJ^!GHJM4I@GhIS_b#jxXY(TiTTuVU+g>G&iyjbR-J`-olb=;6{K~3Yi3Dm?%adOmro2OaO{}R%Mr)7*M&9a%*2~JLRvNz_4%`bA~kGTddtq=#Jbo^gSTgN#nPN2sm(R2LwpO|nFhf16I&!@WS*L%eE%*q#Elj6WjeFn(jG{zBm!_qZ$KE;l#o9I#F-=0RKM!i?{ZDUVo<^Zu5a6S1^F`1IR4#hC)ym#*Tr!d@@cFO`s;V3;%PCs{^eYDwmUT0klC4ohc8{$dLsw;5jluyY_9C}JE{RUM)-WbgzdaJ_PL64RHx~%RJPef!Y@Eu6Xi6uZhZTO8pRf+Lq1<G-TXN2N|#(=<MlWzx8EeDt}tK%@fqtl96vy3@CBw6rt+;>p3{bG)~C7gdRmNs>53#rU!1SQa#1v&pUJK;Clt6i4vpUvj#*DjB-gWR?Z-Bo@b2Q^)i55olBehL2)iH@nwI)5_Bqmr>$(bZKDl=O)a1&)hj;<1T#vj~rw{pwaIlCGZbil}c=|9Oaw+G7?UxTVIQtOeCCk(0!dr8G$xwC#)Uj^z>wG);vI}Ry$mM<B`bU#$0tI^}e7K%@U0q+;BbQVFoLx@s(kwCT*rlUlJ}$ekF}Z{JpeL5?^^%w#KJX_2;ZT%H$v1Nyirty>HgS7cy3lL7H<a_Ca5tYLQPVg4QLbOIs8vY5Ub-xO-@mn<hvQ<PZ|MgP99*WYi|?uQ{s;ad`%>0z4)6uBV{J73FV#XK@|!kPe2gw@J3goMmh#sBj=q>}VPV}CL95i!UE-UcyYHj+yS*+$HI{Yh{0Dw?btGTAlI$~SRC?#ez9c`T4DClKA>{wMZGMFL0!!fs5Qm@dh!;PSLP#_P2Whe_x1;TT-2?!%_JtJuS?Ibt2}N+bh@xfv4kB^>uhxUj`ox$R(%v>n+-_FN$8u5s<Lyy-z5cFAbZPzc8rGK=@{Rbz`p5cxAwpn)eY!2cuAAb>EBPjzZ=Z_$dp#^1E<D`sek42gWxa{JotuaWZvDfx>+gwldOf$~bwXr|%rxu!;}5ry6Wi_9Pu;icr?RNBevy%g+iy#jdsxC>Vx?%e-j_bDFAe=Y+pd2s8_XYL{w=4s$<q7u3E$n$I<F(%l34xQ+l(IWQz+{Z7~~K4`DU`eW#Re$(w5sD&BJ|0LeksI+ov9f-L8~w|2RnGWxZ=y6GH^;(k-Fn<NE7L9@pLIgq$DO-x~J*c3+b3=jQeCK3R9B+-_9p?Nh<YKSm$ZpKfpBzgx2E5BFi%)dK%Fe=zF7tp7kTr`x%1bANxI;y(tqCbcx{&34OrPeE$hukU}2>$JOaDF1H#RMqRJ4T+G%Yawm#8KlE4S@Cv3h?a1x9BuBO%Gj>wj$hVuJLsj`Fy>oKdZNT>o#x|dz0vOrm$%v|w<~wVTyJ5y^!HdihuiZ9zxm63({{bGxW#!OkAC-$=OUKrmQbSZan|ZKDt5R}KkC~se(mnX-?7_`yuVL@l-n@$_xB={>Q-;p=AMN>ZrK?h?^hQ2HW#~oiguLjR`$0E;b5a~x%-K(uMG*!>ut1u*&qX-yO!ee6&Wh)mpgA=_Wk$w{MPh#qy4=jNS3!jZlCTYy2#sT<MVwOPyDj}@$|!e%;1?@mEDsLJ8>Hiy#+AfVz*D*PxqIb`)Km*O-9PSHst*ZB(mF$bo&omsBhiP(>*EqUaG<0M`hw|wCUwO1<yYG_aE}ed@p`-A0zG8>RNXi+%7fT8w9O$10Q?7&&c1Ku)V$9k^i7>y|UacffC@iiNEG@ODMqpcB9|?Lw;|6{9*l$IUL2LzuvAX?(>DKyWJ?>%O}#?)ZBDOS}K;?eA8dX>~9JEbgO}P*v&7ui|jFuVu}s*I;ncQPQa0kzZdX_`;2_JRqT)MUWAYN7KeNNC=%!`v(M*sO03l425s-RQT6n2N2>UE58<M3Wq*3Ox3jy2f%L<zP?46$8(cT{;D~!t{PsQ!Rn|ySxq>Ls^d;R+erwm)8uxu$Uw-*~13<iUi_)dJWBYt>H~v^|p=0x3-=^@Fef<N!9oFAYnSpAzpvmc88$sT|r}~F7yCr(w-*GahTQoAer@Je+(7`?2Gw5$DX866@sknpc?tbO#y`p4&pI~73gx2>_sc`%BPF{()d!7Gx_Lsf<rBvgMt=?X4F)E7PX4Kz<K)%VhVX$(~LN9MG>A%0%#`%s^FaK%%{htZlw`*<8FNLm;jSup4JL{)=TUqkI+|K>4>+k=W%x^bN`SY#j{|(W1u>IqIylaNvH~;$f$G^Pi_Y3{|8)Dq<{s+Q-WaR$`7gvQ_'))))
def matrix(n,m,s):return [[next(raw)*s for _ in range(m)] for _ in range(n)]
A=matrix(189,56,.047);B=matrix(48,56,.048);C=matrix(40,48,.024)
D=matrix(142,15,.021);Z=matrix(2,15,.036)

def dot(x,y):return sum(map(float.__mul__,x,y))
def lin(m,h):return [dot(r,h) for r in m]
def first(w,p,l,r,f,t=None,d=None):
 if t is None:
  a=[w[p],w[l+N],w[r+2*N]]+w[3*N:];x=[1.,.52,.52]+[i*j for i,j in zip(f,[1.,.4,.4,.5,.5,.6,.35])]
 else:
  a=[w[p],w[p+N],w[l+2*N],w[r+3*N]]+w[4*N:]
  x=[1.,t,.35*(1-t)**1.5,.35*(1+t)**1.5]+[i*j for i,j in zip(f,[.6,.23,.23,.4,.4,.15,.3])]+[.55*(t*t-.33),.45*log2(d/13)]
 return [tanh(dot(col,x)) for col in zip(*a)]
def plan(c,st):
 l=len(c);s=st+[0];idx=[P.index(a) for a in c]+[0];out=[]
 for i,a in enumerate(c):
  f=[s[i],s[i-1],s[i+1],max(0,1-i/4),max(0,1-(l-1-i)/5),i/l-.5,1]
  ctx=(idx[i],idx[i-1],idx[i+1],f)
  d,h=lin(Z,first(D,*ctx));d=max(5,min(38,13*2**d))
  out.append((ctx,d,h))
 return out

def frames(text,speed,pitch):
 for c,s,punc in parse(text):
  spans=plan(c,s);t=0;total=sum(d for _,d,_ in spans);h0=0
  for i,(ctx,d,h) in enumerate(spans):
   a=c[i];n=max(3,round(d/speed));next_h=spans[min(i+1,len(c)-1)][2]
   for j in range(n):
    x=(j+.5)/n;z=2*x-1;u=first(A,*ctx,z,d)
    y=lin(C,[tanh(k) for k in lin(B,u)])
    v=min(1,max(0,.5+y[-1]/5))
    sp=[b+2*k for b,k in zip(mean,y)]
    h1=h+.5*abs(z)*((h0 if z<0 else next_h)-h)
    pos=(t+x*d)/total
    hz=119+23*h1+4*sin(t*.04)+7*(.5-pos)+max(0,1-(total-t-x*d)/68)*(43 if punc=='?' else 15 if punc==',' else -7)
    yield pitch*max(85,min(170,hz)),sp,v,a,z,s[i]
   h0=h;t+=d
  for _ in range(31 if punc in ',;:—' else 58):yield 110,None,0,' ',0,0

# 256-point complex transform, two excitation channels packed together
R=range(256);rev=[int(f'{i:08b}'[::-1],2) for i in R]
roots=[[1j**(-2*k/m) for k in range(m)] for m in [1,2,4,8,16,32,64,128]]
win=[sin(pi*i/256) for i in R]
def fft(x):
 y=[x[k] for k in rev]
 for w in roots:
  m=len(w)
  for i in range(0,256,2*m):
   for k,r in enumerate(w,i):
    b=r*y[k+m];y[k+m]=y[k]-b;y[k]+=b
 return y
freq=[*range(0,3501,125),3750,4000,4300,4600,4900,5250,5650,6100,6600,7200,7850,8000]
bins=[]
for j in range(1,129):
 f=j*62.5;i=next(k for k in range(40) if freq[k+1]>=f)
 bins.append((i,(f-freq[i])/(freq[i+1]-freq[i]),1-.70*min(1,(f/5500)**2)))

def shape(sp,v,a,z,s):
 v=min(1,max(0,(v-.21)*1.75))
 if a in 'ptkfsSxPTKFWXCh':v*=.16
 if a in V+'mMnNlLjrR':v=max(.96,v)
 gain=.55 if a in 'ptkbdgPTKBDG' else .24 if a in 'sfSFXWhCx' else -.13 if a==' ' else 0
 pad=[sp[0]]*4+sp+[sp[-1]]*4
 sp=[b+gain+.32*(b-sum(pad[i:i+9])/9)+.36*(i>16) for i,b in enumerate(sp)]
 return [sp[0]-3]+sp+[sp[-1]-2],v

def speak(text,speed=1,pitch=1):
 if not (.4<=speed<=2 and .7<=pitch<=1.6):raise ValueError('speed: 0.4..2, pitch: 0.7..1.6')
 rand=random.Random(44).random;phase=0.;buf=[0j]*256;mix=[0.]*256;out=array.array('h',[0]*1200)
 for hz,sp,v,a,z,s in frames(text,speed,pitch):
  buf=buf[80:]
  for _ in range(80):
   buf.append((rand()-.5)*3.464j);phase+=hz/16000
   if phase>=1:
    phase-=1;dt=phase*16000/hz;b=(16000/hz)**.5*(.92+.16*rand());buf[-1]+=b*(1-dt);buf[-2]+=b*dt
  if sp:
   env,v=shape(sp,v,a,z,s)
   mag=[env[0]]+[env[i]+f*(env[i+1]-env[i]) for i,f,q in bins]
   ce=fft(mag+mag[-2:0:-1]);ce[0]*=.5;ce[128]*=.5
   filt=fft([u.real/128 for u in ce[:129]]+[0]*127)
   e=fft([u*b for u,b in zip(buf,win)]);spec=[0]
   for k,(_,_,q) in enumerate(bins,1):
    p=e[k];r=e[-k].conjugate();q*=v
    spec.append(((p+r)*q**.5-1j*(p-r)*(1-q)**.5)*2**filt[k])
   sig=fft(spec+[u.conjugate() for u in spec[-2:0:-1]])
   for i,w in enumerate(win):mix[i]+=sig[-i].real*w*(80/65536)
  for x in mix[:80]:out.append(round(31500*tanh(1.95*x)))
  mix=mix[80:]+[0.]*80
 if len(out)==1200:raise ValueError('Нужен текст на русском языке')
 if sys.byteorder=='big':out.byteswap()
 return out.tobytes()

def save(text,path='voice.wav',speed=1,pitch=1):
 pcm=speak(text,speed,pitch)
 with wave.open(str(path),'wb') as f:
  f.setparams((1,2,16000,0,'NONE',''));f.writeframes(pcm)

if __name__=='__main__':
 text=sys.argv[1] if len(sys.argv)>1 else input('Текст: ') if sys.stdin.isatty() else sys.stdin.read()
 path=sys.argv[2] if len(sys.argv)>2 else 'voice.wav'
 save(text,path);print(path)
