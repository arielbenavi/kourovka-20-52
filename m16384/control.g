R := 4096;
CycQuo := function(H, ds)   # normal subgroups K of H with H/K cyclic of order in ds
  return Filtered(NormalSubgroups(H), K -> Index(H,K) in ds and IsCyclic(H/K));
end;
# one normal Sylow subgroup of prime order p
OneMod := function(n, p, ds)
  local h, k, N, i, H, kH, K, hits, cnt;
  h := n/p; k := n - R; N := NumberSmallGroups(h); hits := 0; cnt := 0;
  for i in [1..N] do H := SmallGroup(h,i); kH := NrConjugacyClasses(H);
    for K in CycQuo(H, ds) do cnt := cnt + 1;
      if kH + (p-1)*NrConjugacyClasses(K)/Index(H,K) = k then hits := hits + 1; Print("HIT ", n, " ", i, "\n"); fi;
    od; od;
  Print("order ", n, ": C_", p, " x| H, |H|=", h, ", groups H: ", N, ", (H,K) pairs: ", cnt, ", hits: ", hits, "\n");
end;
# two modules of prime-power sizes v, w with free cyclic actions (formula 6); also covers v*w = q^2
TwoMod := function(n, v, w, ds, es)
  local h, k, N, i, H, kH, Ks, Ls, K, L, T, hits, cnt, val;
  h := n/(v*w); k := n - R; N := NumberSmallGroups(h); hits := 0; cnt := 0;
  for i in [1..N] do H := SmallGroup(h,i); kH := NrConjugacyClasses(H);
    Ks := CycQuo(H, ds); Ls := CycQuo(H, es);
    for K in Ks do for L in Ls do cnt := cnt + 1; T := Intersection(K, L);
      val := kH + (v-1)*NrConjugacyClasses(K)/Index(H,K) + (w-1)*NrConjugacyClasses(L)/Index(H,L)
             + (v-1)*(w-1)*NrConjugacyClasses(T)/Index(H,T);
      if val = k then hits := hits + 1; Print("HIT ", n, " ", i, "\n"); fi;
    od; od; od;
  Print("order ", n, ": two modules ", v, ",", w, ", |H|=", h, ", groups H: ", N, ", (K,L) pairs: ", cnt, ", hits: ", hits, "\n");
end;
# positive control: |G| - k(G) = 4096 is attained at order 4617 = 3^5 * 19 and 4221 = 3^2 * 7 * 67
OneMod(4617, 19, [3,9]);
TwoMod(4221, 7, 67, [3], [3]);
QUIT;
