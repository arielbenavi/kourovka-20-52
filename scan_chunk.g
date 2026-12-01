# usage: gap -q -c 'LO:=..;HI:=..;TAG:="..";D:=..;' scan_chunk.g
# single-group scan: non-abelian library groups of odd order n in LO..HI with n - k = D
out := OutputTextFile(Concatenation("scan_", String(D), "_", TAG, ".txt"), false); SetPrintFormattingStatus(out, false);
n := LO; if n mod 2 = 0 then n := n + 1; fi; na := 0; ns := 0; ng := 0;
while n <= HI do
  if SmallGroupsAvailable(n) then
    N := NumberSmallGroups(n);
    if N > 400 then AppendTo(out, "# skipped ", n, " ", N, "\n"); ns := ns + 1;
    else
      for i in [1..N] do
        G := SmallGroup(n,i); ng := ng + 1;
        if not IsAbelian(G) and NrConjugacyClasses(G) = n - D then AppendTo(out, "HIT ", n, " ", i, "\n"); fi;
      od;
    fi;
  else na := na + 1;
  fi;
  n := n + 2;
od;
AppendTo(out, "# done ", LO, " ", HI, " unavailable=", na, " skipped=", ns, " groups=", ng, "\n"); CloseStream(out); QUIT;
