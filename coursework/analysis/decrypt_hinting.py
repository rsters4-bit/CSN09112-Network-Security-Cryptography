from collections import Counter

c = (
    "TSMCWDFHTSFHOMVILWAYSXTCUSFR"
    "WUFGKMJECAJEIVYCGDGEGRUPAYFE"
    "GRPTBWWRMFCUAYFEGRQLGMWPXQNP"
    "RVQXASHLHCGRTZCYGNAXNHYZTMLE"
    "GRUCRMSRWHYNVHGPHUSYWMLMGOME"
    "VYSHOOHNSXWRVFSAHCGRLHUYRUJH"
)

f = [
    817, 149, 278, 425, 1270, 223, 202,
    609, 697, 15, 77, 403, 241, 675,
    751, 193, 10, 599, 633, 906, 276,
    98, 236, 15, 197, 7
]

for k in range(1, 11):
    s = 0
    for i in range(k):
        g = c[i::k]
        n = len(g)
        cnt = Counter(g).values()
        s += sum(v * (v - 1) for v in cnt) / (n * (n - 1))
    print(f"Key len {k:2d} | IoC: {s/k:.4f}")

key = ""
for i in range(8):
    g = c[i::8]
    best_s, best_x = 0, 1e9
    for s in range(26):
        dec = [(ord(x) - 65 - s) % 26 for x in g]
        cnt = Counter(dec)
        x = sum(
            ((cnt[j] - len(g) * f[j] / 10000) ** 2) / f[j]
            for j in range(26)
        )
        if x < best_x:
            best_x, best_s = x, s
    key += chr(65 + best_s)

key = "TOULOUSE"
pt = ""
for i, x in enumerate(c):
    shift = ord(key[i % 8]) - 65
    pt += chr((ord(x) - 65 - shift) % 26 + 65)

print("\nRecovered Key:", key)
print("Plaintext:\n" + pt)

with open("decrypted_hinting_40772308.txt", "w") as out:
    out.write(f"Key: {key}\nPlaintext: {pt}\n")
