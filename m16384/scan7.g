D := 262144;
for n in [262605, 263055, 263289, 265515, 282747, 290163, 293907] do
  N := NumberSmallGroups(n); h := 0;
  for i in [1..N] do G := SmallGroup(n,i);
    if not IsAbelian(G) and NrConjugacyClasses(G) = n - D then h := h + 1; Print("HIT ", n, " ", i, "\n"); fi; od;
  Print("order ", n, " groups ", N, " hits ", h, "\n");
od; QUIT;
