for n in [22599,26973] do
  c:=0;
  for i in [1..NumberSmallGroups(n)] do
    G:=SmallGroup(n,i);
    if not IsAbelian(G) and NrConjugacyClasses(G)=n-16384 then c:=c+1; Print("HIT ",[n,i],"\n"); fi;
  od;
  Print(n," done hits=",c,"\n");
od;
QUIT;
