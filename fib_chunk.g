# Data for fibre products over C3. For each library group G of odd order n (3 | n, LO <= n <= HI)
# and each normal subgroup G0 of index 3, print  n c0 cn c1 id  where
#   c0 = number of G-classes inside G0, cn = those with centralizer inside G0, c1 = classes in one other coset.
# For A, B with such data: k(A x_C3 B) = c0 c0' + 2 cn cn' + 2 c1 c1',  |A x_C3 B| = |A||B|/3.
out := OutputTextFile(Concatenation("fib_", TAG, ".txt"), false); SetPrintFormattingStatus(out, false);
n := LO; while n mod 6 <> 3 do n := n + 1; od;
while n <= HI do
  if SmallGroupsAvailable(n) and NumberSmallGroups(n) <= 600 then
    seen := [];
    for i in [1..NumberSmallGroups(n)] do
      G := SmallGroup(n,i);
      if not IsAbelian(G) then
        hom := MaximalAbelianQuotient(G); Q := Image(hom);
        if Size(Q) mod 3 = 0 then
          cl := ConjugacyClasses(G);
          for M in Filtered(MaximalSubgroupClassReps(Q), M -> Index(Q,M) = 3) do
            G0 := PreImage(hom, M); c0 := 0; cn := 0;
            for c in cl do
              r := Representative(c);
              if r in G0 then c0 := c0 + 1;
                if IsSubgroup(G0, Centralizer(c)) then cn := cn + 1; fi;
              fi;
            od;
            t := [c0, cn, (Length(cl) - c0)/2];
            if not t in seen then AddSet(seen, t); AppendTo(out, n, " ", t[1], " ", t[2], " ", t[3], " ", i, "\n"); fi;
          od;
        fi;
      fi;
    od;
  fi;
  n := n + 6;
od;
AppendTo(out, "# done ", LO, " ", HI, "\n"); CloseStream(out); QUIT;
