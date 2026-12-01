# For target d: find all nonabelian groups G of odd order n with n - k(G) = d.
# Bound: k(G)/|G| <= 11/27 for nonabelian odd order, so d < n <= 27 d / 16.
Scan := function(d, cap)
  local n, N, i, G, hits, skipped, unavailable, k;
  hits := []; skipped := []; unavailable := [];
  n := d + 1; if n mod 2 = 0 then n := n + 1; fi;
  while n <= QuoInt(27*d, 16) do
    if not SmallGroupsAvailable(n) then Add(unavailable, n);
    else
      N := NumberSmallGroups(n);
      if N > cap then Add(skipped, [n, N]);
      else
        k := n - d;
        for i in [1..N] do
          G := SmallGroup(n, i);
          if not IsAbelian(G) and NrConjugacyClasses(G) = k then
            Add(hits, [n, i, StructureDescription(G)]);
            Print("HIT d=", d, " ", [n, i, StructureDescription(G)], "\n");
          fi;
        od;
      fi;
    fi;
    n := n + 2;
  od;
  Print("d=", d, " hits=", Length(hits), " orders_unavailable=", Length(unavailable),
        " orders_skipped(too many groups)=", skipped, "\n");
  Print("unavailable orders: ", unavailable, "\n");
end;
