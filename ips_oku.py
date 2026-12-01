import sys,json
t=open(sys.argv[1]).read().split("\n",1)
d=json.loads(t[1])
print("EXC",d.get("exception"),d.get("termination"))
lb=d.get("lastExceptionBacktrace")
if lb:
    print("LASTEXC",[(x.get("symbol"),x.get("imageIndex")) for x in lb[:25]])
print("ASI",d.get("asi"))
im=d.get("usedImages",[])
ft=d.get("faultingThread",0)
for fr in d["threads"][ft]["frames"][:30]:
    i=fr.get("imageIndex")
    print(" ",(im[i].get("name") if i is not None and i<len(im) else "?"),fr.get("symbol"),fr.get("sourceFile"),fr.get("sourceLine"))
