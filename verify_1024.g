A := SmallGroup(81,7); B := SmallGroup(205,1); G := DirectProduct(A,B);
Print("A = ", StructureDescription(A), ", |A| = ", Size(A), ", k(A) = ", NrConjugacyClasses(A), "\n");
Print("B = ", StructureDescription(B), ", |B| = ", Size(B), ", k(B) = ", NrConjugacyClasses(B), "\n");
Print("|G| = ", Size(G), ", k(G) = ", NrConjugacyClasses(G), ", abelian: ", IsAbelian(G),
      ", |G| - k(G) = ", Size(G) - NrConjugacyClasses(G), " = 16 * ", (Size(G) - NrConjugacyClasses(G))/16, "\n");
QUIT;
