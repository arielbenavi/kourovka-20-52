out := OutputTextFile("q2test.txt", false); SetPrintFormattingStatus(out, false);
for n in [9,11..2999] do
  if SmallGroupsAvailable(n) and NumberSmallGroups(n) <= 300 then
    fs := Collected(FactorsInt(n));
    qs := List(Filtered(fs, x -> x[2] = 2), x -> x[1]);
    if Length(qs) > 0 and Length(fs) > 1 then
      for i in [1..NumberSmallGroups(n)] do
        G := SmallGroup(n, i);
        for q in qs do
          if IsNormal(G, SylowSubgroup(G, q)) then AppendTo(out, n, " ", NrConjugacyClasses(G), " ", q, "\n"); fi;
        od;
      od;
    fi;
  fi;
od; CloseStream(out); QUIT;
