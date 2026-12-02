import make_bar_inp as mb

for L, tag in [(1.4, "1p4"), (1.5, "1p5"), (1.6, "1p6")]:
    mb.write_bar_inp("bar0K_L%snm_xn" % tag, L, law="xn", temp_K=0, h_fine=0.20, z_fine=1.0, riks_inc=300, arc_max=0.012)
for L, tag in [(2.6, "2p6"), (2.7, "2p7"), (2.8, "2p8")]:
    mb.write_bar_inp("bar0K_L%snm_bilin" % tag, L, law="bilin", temp_K=0, h_fine=0.20, z_fine=1.5, riks_inc=300, arc_max=0.012, frac_fillet=0.10)

for L in [5.0, 20.0]:
    jn = "bar0K_L%dnm_xn_nlgeom" % int(L)
    mb.write_bar_inp(jn, L, law="xn", temp_K=0, riks_inc=350, arc_max=0.015)
    f = open(jn + ".inp", "r"); txt = f.read(); f.close()
    f = open(jn + ".inp", "w"); f.write(txt.replace("NLGEOM=NO", "NLGEOM=YES")); f.close()
print("OK: 8 novos .inp gerados.")
