# real pairs: Y normal in X with X/Y cyclic
out := OutputTextFile("pairtest.txt", false); SetPrintFormattingStatus(out, false);
for n in [9,11..1499] do
  if SmallGroupsAvailable(n) and NumberSmallGroups(n) <= 200 then
    for i in [1..NumberSmallGroups(n)] do
      G := SmallGroup(n, i); kG := NrConjugacyClasses(G);
      for N in NormalSubgroups(G) do
        if Size(N) < n and IsCyclic(G/N) then AppendTo(out, n, " ", kG, " ", Size(N), " ", NrConjugacyClasses(N), "\n"); fi;
      od;
    od;
  fi;
od; CloseStream(out); QUIT;
