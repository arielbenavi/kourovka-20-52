# usage: gap -q -c 'LO:=..;HI:=..;TAG:="..";' table_chunk.g   -- distinct (order,k) for library groups, odd orders LO..HI
out := OutputTextFile(Concatenation("nk_chunk_", TAG, ".txt"), false); SetPrintFormattingStatus(out, false);
n := LO; if n mod 2 = 0 then n := n + 1; fi;
while n <= HI do
  if SmallGroupsAvailable(n) then
    N := NumberSmallGroups(n);
    if N > 1500 then AppendTo(out, "# skipped ", n, " ", N, "\n");
    elif N > 1 then
      seen := [];
      for i in [1..N] do
        G := SmallGroup(n,i);
        if not IsAbelian(G) then
          k := NrConjugacyClasses(G);
          if not k in seen then AddSet(seen, k); AppendTo(out, n, " ", k, " ", i, "\n"); fi;
        fi;
      od;
    fi;
  else AppendTo(out, "# unavailable ", n, "\n");
  fi;
  n := n + 2;
od;
AppendTo(out, "# done ", LO, " ", HI, "\n"); CloseStream(out); QUIT;
