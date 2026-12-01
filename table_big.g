# Distinct (order, k) pairs for non-abelian odd-order groups, all library orders 1317..21065.
# Lines "n k id". Orders with more than 6000 groups are listed in skipped_big.txt.
out := OutputTextFile("nk_big.txt", false); SetPrintFormattingStatus(out, false);
sk := OutputTextFile("skipped_big.txt", false);
for n in [1317,1319..21065] do
  if not SmallGroupsAvailable(n) then AppendTo(sk, n, " unavailable\n");
  else
    N := NumberSmallGroups(n);
    if N > 6000 then AppendTo(sk, n, " toomany ", N, "\n");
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
  fi;
od;
CloseStream(out); CloseStream(sk); QUIT;
