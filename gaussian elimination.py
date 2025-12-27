a, b, c, A = map(float, input().split())
d, e, f, B = map(float, input().split())
g, h, i, C = map(float, input().split())


v = d / a
d, e, f, B = 0, e - b*v, f - c*v, B - A*v

v = g / a
g, h, i, C = 0, h - b*v, i - c*v, C - A*v


v = h / e
g, h, i, C = 0, 0, i - f*v, C - B*v

print(f"{a} {b} {c}|{A}")
print(f"{d} {e} {f}|{B}")
print(f"{g} {h} {i}|{C}")

z = C / i
y = (B - f*z) / e
x = (A - b*y - c*z) / a


print(x,y,z)