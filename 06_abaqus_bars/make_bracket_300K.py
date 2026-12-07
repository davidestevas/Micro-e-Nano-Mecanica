import make_bar_inp as mb

for L, tag in [(2.1, "2p1"), (2.2, "2p2"), (2.3, "2p3")]:
    mb.write_bar_inp("bar300K_L%snm_xn" % tag, L, law="xn", temp_K=30010, h_fine=0.20, z_fine=1.2, riks_inc=300, arc_max=0.012)
for L, tag in [(3.7, "3p7"), (3.8, "3p8"), (3.9, "3p9")]:
    mb.write_bar_inp("bar300K_L%snm_bilin" % tag, L, law="bilin", temp_K=30010, h_fine=0.20, z_fine=2.0, riks_inc=300, arc_max=0.012, frac_fillet=0.15)
print("OK: 6 novos .inp 300 K gerados.")
