L := List(SplitString(StringFile("stage1.txt"), "\n"), Int);
out := OutputTextFile("avail.txt", false); SetPrintFormattingStatus(out, false);
for n in L do
  if SmallGroupsAvailable(n) then AppendTo(out, n, " ", NumberSmallGroups(n), "\n");
  else AppendTo(out, n, " -1\n"); fi;
od;
CloseStream(out); QUIT;
