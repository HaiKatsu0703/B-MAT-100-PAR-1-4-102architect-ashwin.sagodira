#!/usr/bin/env python3
import math
import sys

def vector(x, y):
    return(x, y)

def translation(a, v):
    res = (a[0] + v[0], a[1] + v[1])
    return res

def scaling(a, v):
    res = (a[0] * v[0], a[1] * v[1])
    return res

def rotation(a, r):
    res = (round(a[0] * math.cos(r) + a[1] * -math.sin((r))), round(a[0] * math.sin(r) + a[1] * math.cos(r)))
    return res

def reflection(a, r):
    res = (a[0] * math.cos(2 * r) + a[1] * math.sin(2 * r), a[0] * math.cos(2 * r) + a[1] * math.sin(2 * r))
    return res

def matrix(a, x, y, v):
    first = (a[0] * x[0] + a[1] * x[1] + a[2] * x[2])
    second = (a[0] * y[0] + a[1] * y[1] + a[2] * y[2])
    third = (a[0] * v[0] + a[1] * v[1] + a[2] * v[2])
    res = (first, second, third)
    return res

def mult_2_matrix(a, x, y, v):
    first = (a[0] * y[0] + a[1] * y[1] + a[2] * y[2])
    second = (a[0] * v[0] + a[1] * v[1] + a[2] * v[2])
    mat1 = (x[0] * y[0] + x[1] * y[1] + x[2] * y[2])
    mat2 = (x[0] * v[0] + x[1] * v[1] + x[2] * v[2])
    res1 = (first, second)
    res2 = (mat1, mat2)
    return res1, res2


def Trans(ax, ay, t, vx, vy):
    a = vector(ax, ay)
    v = vector(vx, vy)
    res = (translation(a, v))
    print("1.00    0.00    " + "%.2f" % vx)
    print("0.00    1.00    " + "%.2f" % vy)
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Scal(ax, ay, t, vx, vy):
    a = vector(ax, ay)
    v = vector(vx, vy)
    res = (scaling(a, v))
    print("%.2f" % vx + "    0.00    0.00")
    print("0.00    " + "%.2f" % vy + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Rot(ax, ay, t, r):
    a = vector(ax, ay)
    res = (rotation(a, r))
    print("%.2f" % round(math.cos(r)) + "    %.2f" % round(-math.sin(r)) + "    0.00")
    print("%.2f" % round(math.sin(r)) + "    %.2f" % round(math.cos(r)) + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def Ref(ax, ay, t, r):
    a = vector(ax, ay)
    res = (reflection(a, r))
    print("%.2f" % math.degrees(math.cos(2 * r)) + "    %.2f" % math.degrees(math.sin(2*r)) + "    0.00")
    print("%.2f" % math.degrees(math.sin(2*r)) + "    %.2f" % math.degrees(-math.cos(2*r)) + "    0.00")
    print("0.00    0.00    1.00")
    print("(%.2f, %.2f)" % a + " => " + "(%.2f, %.2f)" % res)

def main(argv):
    if argv[3] == "-t":
        print("Translation along vector (" + argv[4] + ", " + argv[5] + ")")
        Trans(int(argv[1]), int(argv[2]), argv[3], int(argv[4]), int(argv[5]))
    if argv[3] == "-z":
        print("Scaling by factors " + argv[4] +  " and " + argv[5])
        Scal(int(argv[1]), int(argv[2]), argv[3], int(argv[4]), int(argv[5]))
    if argv[3] == "-r":
        print("Rotation by a " + argv[4] + " degree angle")
        Rot(int(argv[1]), int(argv[2]), argv[3], int(argv[4]))
    if argv[3] == "-s":
        print("Reflection over an axis with an inclination angle of " + argv[4] + " degrees")
        Ref(int(argv[1]), int(argv[2]), argv[3], int(argv[4]))
    return 0

if (__name__ == "__main__"):
    main(sys.argv)
    sys.exit(84)
