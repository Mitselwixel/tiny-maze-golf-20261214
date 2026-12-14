import glob,re;f,=glob.glob('/input/*');h=open('/output/'+f[7:-2]+'out','w')
for g in re.findall(r'\n\D+',open(f).read()):
 W=g.find('\n',1);g+='#'*W;d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-W,x+W:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.find('E'),-1),file=h)