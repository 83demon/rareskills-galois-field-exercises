from galois import GF, Poly


"""
A dev creates a circuit with the polynomial x² + 2x + 3 === 11 and proves that 2 is a solution. What is the other solution? Hint: write the circuit as x² + 2x - 8 === 0 then factor the polynomial by hand to find the roots. Finally, compute the congruent element of the roots in the finite field to find the other solution.
"""

p = 21888242871839275222246405745257275088548364400416034343698204186575808495617
gf = GF(p)
polynomial = Poly([1,2,-8], gf)

# After factoring out the poly, roots are 2 and -4. These corresponds to 2 and p-4 in finite field.

f = lambda x: gf(x)**2+2*gf(x)-gf(8)
assert(f(p-4)==0)
assert(f(2)==0)
print("Tests finished successfuly.")
