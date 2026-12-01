# (order, k) for every non-abelian group of odd order <= 1316, written as lines "n k id".
out := OutputTextFile("nk_table.txt", false);
for n in [21,23..1315] do
  for i in [1..NumberSmallGroups(n)] do
    G := SmallGroup(n,i);
    if not IsAbelian(G) then AppendTo(out, n, " ", NrConjugacyClasses(G), " ", i, "\n"); fi;
  od;
od;
CloseStream(out); QUIT;
