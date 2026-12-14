import sys, struct, olefile

path = sys.argv[1]
ole = olefile.OleFileIO(path)
wd = ole.openstream('WordDocument').read()
flags = struct.unpack_from('<H', wd, 0x000A)[0]
table_name = '1Table' if (flags & 0x0200) else '0Table'
tbl = ole.openstream(table_name).read()
fcClx, lcbClx = struct.unpack_from('<II', wd, 0x01A2)
clx = tbl[fcClx:fcClx+lcbClx]
i = 0
pcdt = None
while i < len(clx):
    t = clx[i]
    if t == 0x01:
        cb = struct.unpack_from('<H', clx, i+1)[0]
        i += 3 + cb
    elif t == 0x02:
        lcb = struct.unpack_from('<I', clx, i+1)[0]
        pcdt = clx[i+5:i+5+lcb]
        break
    else:
        print('unknown clx type', t, file=sys.stderr)
        break
n = (len(pcdt) - 4) // 12
cps = [struct.unpack_from('<I', pcdt, 4*k)[0] for k in range(n+1)]
pcds = []
base = 4*(n+1)
for k in range(n):
    off = base + 8*k
    fc = struct.unpack_from('<I', pcdt, off+2)[0]
    pcds.append(fc)
out = []
for k in range(n):
    cch = cps[k+1] - cps[k]
    fc = pcds[k]
    compressed = bool(fc & 0x40000000)
    fcv = fc & 0x3FFFFFFF
    if compressed:
        fcv = fcv // 2
        raw = wd[fcv:fcv+cch]
        s = raw.decode('gbk', errors='replace')
    else:
        raw = wd[fcv:fcv+cch*2]
        s = raw.decode('utf-16-le', errors='replace')
    out.append(s)
text = ''.join(out)
cleaned = []
for ch in text:
    o = ord(ch)
    if ch == '\r':
        cleaned.append('\n')
    elif ch == '\x07':
        cleaned.append(' | ')
    elif ch == '\x0c':
        cleaned.append('\n---PAGEBREAK---\n')
    elif o < 32 and ch not in '\t\n':
        cleaned.append(' ')
    else:
        cleaned.append(ch)
print(''.join(cleaned))
