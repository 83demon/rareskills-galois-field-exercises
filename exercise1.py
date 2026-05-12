from galois import GF


"""
A dev creates an arithmetic circuit x * y * z === 0 and x + y + z === 0 with the intent of constraining all the signals to be zero. Find a counter example to this where the constraints are satisfied, but not all of x, y, and z are 0.
"""

p = 21888242871839275222246405745257275088548364400416034343698204186575808495617
gf = GF(p)

# We can see that (y+z)*y*z = 0 is an equivalent constraint.
# Let y be non-zero element.
y = gf(17)
#Then, z is the additive inverse of y.
z = -y
#Finally, x = -y -z, which happens to be zero.
x = -y -z

assert(x*y*z==0)
assert(x+y+z==0)
print("Tests finished successfully.")
